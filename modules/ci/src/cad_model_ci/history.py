"""Find a safe incremental baseline and changed Git paths."""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
from time import perf_counter
from urllib import parse, request

import yaml

from cad_model_build.input_changes import InputChange, regular_ancestor_changes


class HistoryError(RuntimeError):
    """GitHub or Git history cannot provide a safe incremental baseline."""


def require_exact_history(repo, *commits: str) -> None:
    """Restore only the requested commit ancestries, not all remote refs."""
    started = perf_counter()

    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True,
            stderr=subprocess.PIPE).strip()

    if not commits or any(not re.fullmatch(r"[0-9a-f]{40}", sha) for sha in commits):
        raise HistoryError("history requires exact commit SHAs")
    head = git("rev-parse", "HEAD")
    commits = tuple(dict.fromkeys((head, *commits)))
    shallow = git("rev-parse", "--is-shallow-repository")
    if shallow not in ("true", "false"):
        raise HistoryError("cannot determine shallow repository state")
    try:
        if shallow == "true":
            missing = commits
        else:
            missing = tuple(sha for sha in commits if subprocess.run(
                ["git", "-C", str(repo), "cat-file", "-e", sha + "^{commit}"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode)
        if missing:
            options = ["--unshallow"] if shallow == "true" else []
            git("fetch", *options, "--no-tags", "--no-recurse-submodules",
                "--no-write-fetch-head", "--refmap=", "origin", *missing)
        if git("rev-parse", "--is-shallow-repository") != "false":
            raise HistoryError("required commit history remains shallow")
        if any(git("cat-file", "-t", sha) != "commit" for sha in commits):
            raise HistoryError("requested history does not identify commits")
        if git("rev-parse", "HEAD") != head:
            raise HistoryError("source checkout moved during history retrieval")
    except subprocess.CalledProcessError as exc:
        raise HistoryError("cannot retrieve exact commit history") from exc
    print(f"Exact source history: {len(commits)} commits requested; "
          f"{perf_counter()-started:.2f} s", file=sys.stderr, flush=True)


def exact_pr_changes(repo: Path, *, branch: str, base: str, repository: str,
                     event_path: str) -> tuple[InputChange, ...] | None:
    """Prove the exact same-repository PR's regular-file changes.

    A moved/non-ancestor base or missing history cannot authorize less testing.
    Reuse the existing history and raw Git change inspection.
    """
    if not repository or not event_path:
        return None
    try:
        event = json.loads(Path(event_path).read_text(encoding="utf-8"))
        pr = event["pull_request"]
        head, target = pr["head"], pr["base"]
        if (head["ref"] != branch or target["ref"] != base
                or head["repo"]["full_name"] != repository
                or target["repo"]["full_name"] != repository):
            return None
        head_sha, base_sha = head["sha"], target["sha"]
        if not all(isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{40}", sha)
                   for sha in (head_sha, base_sha)):
            return None
        if subprocess.check_output(
                ["git", "-C", str(repo), "rev-parse", "HEAD"],
                text=True).strip() != head_sha:
            return None
        if subprocess.check_output(
                ["git", "-C", str(repo), "status", "--porcelain",
                 "--untracked-files=all"]):
            return None
        require_exact_history(repo, head_sha, base_sha)
        return regular_ancestor_changes(repo, base_sha, head_sha)
    except (OSError, ValueError, TypeError, KeyError, HistoryError,
            subprocess.SubprocessError):
        return None


def _json(url: str, token: str):
    req = request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with request.urlopen(req) as response:
        return json.load(response)


def last_successful_dev_sha(
    *,
    repository: str,
    branch: str,
    token: str,
    current_run_id: int,
    target_sha: str,
    workflow_file: str = "ci.yml",
) -> str | None:
    branch_value = parse.quote(branch, safe="")
    workflow_value = parse.quote(workflow_file, safe="")
    url = (
        f"https://api.github.com/repos/{repository}/actions/workflows/"
        f"{workflow_value}/runs?branch={branch_value}&status=success&per_page=100"
    )
    runs = _json(url, token).get("workflow_runs", [])
    for run in runs:
        if str(run.get("display_title", "")).startswith(
                ("Catalog qualification ", "Publish TEST ")):
            continue
        if run.get("id") == current_run_id:
            continue
        if run.get("event") not in {"push", "workflow_dispatch"}:
            continue
        if run.get("status") != "completed" or run.get("conclusion") != "success":
            continue
        sha = run.get("head_sha")
        if isinstance(sha, str) and sha and sha != target_sha:
            return sha
    return None


def changed_paths(repo, baseline: str, target: str) -> tuple[str, ...] | None:
    try:
        ancestor = subprocess.run(
            ["git", "-C", str(repo), "merge-base", "--is-ancestor", baseline, target],
            check=False,
        )
        if ancestor.returncode != 0:
            return None

        # A rename can move a model or test into docs. Include both paths so
        # that a dependency pin update cannot hide the removed model file.
        result = subprocess.run(
            ["git", "-C", str(repo), "diff", "--no-renames", "--name-only",
             baseline, target, "--"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return tuple(
        line.strip()
        for line in result.stdout.splitlines()
        if line.strip()
    )


def toolchain_pin_update(repo, baseline: str, target: str, paths: tuple[str, ...]) -> bool:
    """Recognize a dependency version update with unchanged model/test sources.

    Other project settings (including permissions, paths and execution policy)
    must remain unchanged. If history cannot be read, use full verification.
    """
    if ("ci.yml" not in paths or any(
            path not in ("ci.yml", "build.yml") and not path.startswith("docs/")
            for path in paths)):
        return False

    def read(revision):
        text = subprocess.check_output(
            ["git", "-C", str(repo), "show", f"{revision}:ci.yml"], text=True)
        config = yaml.safe_load(text)
        pins = {}
        for dependency, keys in (("forge", ("version", "snapshot")),
                                 ("solidcraft", ("image", "version"))):
            values = config["dependencies"][dependency]
            for key in keys:
                pins[(dependency, key)] = values.pop(key)
        return config, pins

    try:
        before, old_pins = read(baseline)
        after, new_pins = read(target)
    except (OSError, subprocess.SubprocessError, yaml.YAMLError,
            TypeError, KeyError, AttributeError):
        return False
    return before == after and old_pins != new_pins


def successful_qualification_shas(
    *, repository: str, branch: str, token: str, current_run_id: int,
    workflow_file: str = "ci.yml",
) -> tuple[str, ...]:
    """Read immutable qualified sources, not the moving dispatch ref's SHA."""
    url = (
        f"https://api.github.com/repos/{repository}/actions/workflows/"
        f"{parse.quote(workflow_file, safe='')}/runs?"
        f"branch={parse.quote(branch, safe='')}&status=success&per_page=100"
    )
    result = []
    for run in _json(url, token).get("workflow_runs", []):
        if (run.get("id") == current_run_id
                or run.get("event") != "workflow_dispatch"
                or run.get("status") != "completed"
                or run.get("conclusion") != "success"):
            continue
        match = re.fullmatch(r"Catalog qualification ([0-9a-f]{40})",
                             str(run.get("display_title", "")))
        if match and match[1] not in result:
            result.append(match[1])
    return tuple(result)


def reviewed_merge_head(repo, baseline, target, *, repository, branch, token, request_branch):
    """Prove one exact accepted squash merge; never trust a moving branch."""
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (baseline, target)):
        return None

    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True, stderr=subprocess.PIPE).strip()

    try:
        if git("rev-parse", "HEAD") != target:
            return None
        if git("rev-list", "--parents", "-n", "1", target).split() != [target, baseline]:
            return None
        api = f"https://api.github.com/repos/{repository}"
        associated = _json(f"{api}/commits/{target}/pulls?per_page=100", token)
        if len(associated) != 1:
            return None
        number = associated[0]["number"]
        pr = _json(f"{api}/pulls/{number}", token)
        head, base = pr["head"], pr["base"]
        merged_at = pr.get("merged_at")
        if (pr.get("merged") is not True or not merged_at
                or pr.get("merge_commit_sha") != target
                or base["ref"] != branch or head["ref"] != request_branch
                or head["repo"]["full_name"] != repository
                or base["repo"]["full_name"] != repository
                or (pr.get("merged_by") or {}).get("login") != "github-actions[bot]"):
            return None
        head_sha = head["sha"]
        if not re.fullmatch(r"[0-9a-f]{40}", head_sha):
            return None
        commit = _json(f"{api}/git/commits/{head_sha}", token)
        if commit["sha"] != head_sha or commit["tree"]["sha"] != git("rev-parse", "HEAD^{tree}"):
            return None
        owner = repository.split("/", 1)[0].casefold()
        comments = _json(f"{api}/issues/{number}/comments?per_page=100", token)
        if not any(
            str((comment.get("user") or {}).get("login", "")).casefold() == owner
            and comment.get("body") == "/merge"
            and isinstance(comment.get("created_at"), str)
            and comment["created_at"] <= merged_at
            for comment in comments
        ):
            return None
        runs = _json(
            f"{api}/actions/workflows/ci.yml/runs?head_sha={head_sha}"
            "&event=pull_request&per_page=100", token)["workflow_runs"]
        matching = [run for run in runs
                    if run.get("head_sha") == head_sha
                    and run.get("head_branch") == request_branch
                    and run.get("path") == ".github/workflows/ci.yml"
                    and run.get("event") == "pull_request"
                    and run.get("display_title") == f"CI {number}/merge"
                    and (run.get("head_repository") or {}).get("full_name") == repository
                    and (run.get("repository") or {}).get("full_name") == repository
                    and run.get("created_at", "~") <= merged_at]
        if not matching:
            return None
        latest = max(matching, key=lambda run: run["run_number"])
        if (latest.get("status") != "completed" or latest.get("conclusion") != "success"
                or latest.get("updated_at", "~") > merged_at):
            return None
        return head_sha, number
    except (OSError, ValueError, TypeError, KeyError, AttributeError,
            subprocess.SubprocessError):
        return None
