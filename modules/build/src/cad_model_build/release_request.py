"""Authorize the one-shot EXP release request on its exact accepted commit."""
from __future__ import annotations

import argparse
from pathlib import Path
import re

import yaml

from .release import ReleaseError, _git
from .release_publish import SOURCE_BRANCH, _remote_tips, publish_experiment


REQUEST = "release-request.yml"


def request_changed(repo: Path, expected_sha: str) -> bool:
    """Only an added or changed tracked request at the exact head is new."""
    if (not re.fullmatch(r"[0-9a-f]{40}", expected_sha)
            or _git(repo, "rev-parse", "HEAD").decode().strip() != expected_sha):
        raise ReleaseError("release request requires the exact checked-out commit")
    changes = _git(repo, "diff-tree", "--root", "--no-commit-id", "--no-renames",
                   "--name-status", "-r", expected_sha, "--", REQUEST).decode().splitlines()
    return any(line in (f"A\t{REQUEST}", f"M\t{REQUEST}", f"T\t{REQUEST}")
               for line in changes)


def read_request(repo: Path, expected_sha: str) -> dict | None:
    if not request_changed(repo, expected_sha):
        return None
    entry = _git(repo, "ls-tree", expected_sha, "--", REQUEST).decode().strip()
    if not entry.startswith(("100644 blob ", "100755 blob ")):
        raise ReleaseError("release request must be a regular tracked file")
    data = yaml.safe_load(_git(repo, "show", f"{expected_sha}:{REQUEST}"))
    fields = {"schema", "owner", "version", "source_sha", "build_sha"}
    if (not isinstance(data, dict) or set(data) != fields
            or type(data["schema"]) is not int or data["schema"] != 1
            or any(not isinstance(data[key], str) for key in fields - {"schema"})):
        raise ReleaseError("invalid explicit EXP release request")
    return data


def publish_request(repo: Path, expected_sha: str) -> str:
    """An explicit accepted EXP request is the only CI publication authority."""
    request = read_request(repo, expected_sha)
    if request is None:
        raise ReleaseError("no new release request in this commit")
    if _remote_tips(repo).get(SOURCE_BRANCH) != expected_sha:
        raise ReleaseError("EXP request has not been accepted at the current remote head")
    return publish_experiment(
        repo=repo, source_sha=request["source_sha"], build_sha=request["build_sha"],
        owner_id=request["owner"], version=request["version"], request_sha=expected_sha,
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--expected-sha", required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--detect", action="store_true")
    mode.add_argument("--publish", action="store_true")
    args = parser.parse_args(argv)
    if args.detect:
        print("requested=" + str(request_changed(args.repo, args.expected_sha)).lower())
    else:
        # Git identity belongs to the explicit release entry point, not CI YAML.
        _git(args.repo, "config", "user.name", "github-actions[bot]")
        _git(args.repo, "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
        print(publish_request(args.repo, args.expected_sha))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
