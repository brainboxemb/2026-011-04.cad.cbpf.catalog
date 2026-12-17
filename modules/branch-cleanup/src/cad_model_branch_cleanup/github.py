"""GitHub inventory and lease-protected deletion for branch cleanup."""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
from urllib import error, parse, request


class GitHubError(RuntimeError):
    """GitHub inventory or branch deletion failed."""


def delete_with_lease(repo: Path, branch: str, expected_sha: str) -> None:
    """Delete only the exact inspected branch head, never a moved ref."""
    ref = f"refs/heads/{branch}"
    if (not re.fullmatch(r"[0-9a-f]{40}", expected_sha)
            or subprocess.run(["git", "check-ref-format", ref], cwd=repo,
                              capture_output=True).returncode):
        raise GitHubError("invalid branch deletion identity")
    result = subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "push", "--porcelain",
         f"--force-with-lease={ref}:{expected_sha}", "origin", f":{ref}"],
        cwd=repo, capture_output=True, text=True)
    if result.returncode:
        raise GitHubError(f"branch deletion refused for {branch}: "
                          f"{result.stderr.strip()} {result.stdout.strip()}")


class GitHubClient:
    def __init__(self, repository: str, token: str, root: Path | None = None):
        self.repository = repository
        self.token = token
        self.root = root or Path.cwd()

    def _request(self, path: str, *, missing_ok=False):
        req = request.Request(
            f"https://api.github.com/repos/{self.repository}/{path}",
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        try:
            with request.urlopen(req) as response:
                return json.load(response)
        except error.HTTPError as exc:
            if missing_ok and exc.code == 404:
                return None
            detail = exc.read().decode("utf-8", errors="replace")
            raise GitHubError(f"GitHub API {exc.code}: {detail}") from exc

    def _pages(self, path: str):
        separator = "&" if "?" in path else "?"
        page = 1
        while True:
            rows = self._request(f"{path}{separator}per_page=100&page={page}")
            if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
                raise GitHubError("invalid paginated inventory")
            yield from rows
            if len(rows) < 100:
                return
            page += 1

    def branch_heads(self) -> dict[str, str]:
        result = {}
        for row in self._pages("branches"):
            name, sha = row.get("name"), (row.get("commit") or {}).get("sha")
            if (not isinstance(name, str) or not name or name in result
                    or not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha)):
                raise GitHubError("invalid or duplicate branch inventory")
            result[name] = sha
        return result

    def branch_head(self, branch: str) -> str | None:
        encoded = parse.quote(branch, safe="")
        row = self._request(f"git/ref/heads/{encoded}", missing_ok=True)
        if row is None:
            return None
        sha = (row.get("object") or {}).get("sha")
        if (row.get("ref") != f"refs/heads/{branch}" or not isinstance(sha, str)
                or not re.fullmatch(r"[0-9a-f]{40}", sha)):
            raise GitHubError("invalid branch ref identity")
        return sha

    def pull_requests(self, branch: str) -> list[dict]:
        owner = self.repository.split("/", 1)[0]
        head = parse.quote(f"{owner}:{branch}", safe="")
        rows = list(self._pages(f"pulls?state=all&head={head}"))
        seen = set()
        for row in rows:
            number = row.get("number")
            ref = row.get("head") or {}
            base = row.get("base") or {}
            if (type(number) is not int or number < 1 or number in seen
                    or row.get("state") not in {"open", "closed"}
                    or ref.get("ref") != branch
                    or (base.get("repo") or {}).get("full_name") != self.repository):
                raise GitHubError("invalid or duplicate pull request inventory")
            # A historical PR may no longer have a source repository. It
            # cannot provide deletion evidence for the current branch.
            seen.add(number)
        return rows

    def delete_branch(self, branch: str, expected_sha: str) -> None:
        origin = subprocess.check_output(
            ["git", "remote", "get-url", "origin"], cwd=self.root, text=True).strip()
        if origin.removesuffix(".git") != f"https://github.com/{self.repository}":
            raise GitHubError("cleanup checkout has unexpected origin")
        delete_with_lease(self.root, branch, expected_sha)
