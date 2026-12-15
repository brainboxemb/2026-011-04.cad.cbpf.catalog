"""Explicit append-only publication of an EXP release to its isolated Git ref."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile

from .release import assemble_release, GitSnapshot, ReleaseError, _git


RELEASE_BRANCH = "release-exp"
SOURCE_BRANCH = "exp"
BUILD_BRANCH = "build"


def _remote_tips(repo: Path) -> dict[str, str]:
    refs = [f"refs/heads/{name}" for name in (SOURCE_BRANCH, BUILD_BRANCH, RELEASE_BRANCH)]
    result = {}
    for line in _git(repo, "ls-remote", "--heads", "origin", *refs).decode().splitlines():
        sha, ref = line.split("\t")
        if ref not in refs or not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ReleaseError("invalid remote ref response")
        result[ref.removeprefix("refs/heads/")] = sha
    return result


def _check_remote(repo: Path) -> None:
    fetch_urls = _git(repo, "remote", "get-url", "--all", "origin").splitlines()
    push_urls = _git(repo, "remote", "get-url", "--push", "--all", "origin").splitlines()
    if len(fetch_urls) != 1 or push_urls != fetch_urls:
        raise ReleaseError("origin must use one matching fetch and push URL")
    mirror = subprocess.run(
        ["git", "-C", str(repo), "config", "--bool", "--get", "remote.origin.mirror"],
        capture_output=True,
    )
    if mirror.returncode not in (0, 1) or mirror.stdout.strip() == b"true":
        raise ReleaseError("a mirrored origin is not a release destination")


def _ensure_commit(repo: Path, sha: str) -> None:
    try:
        kind = _git(repo, "cat-file", "-t", sha).strip()
    except subprocess.CalledProcessError:
        _git(repo, "fetch", "--no-tags", "--no-recurse-submodules", "origin", sha)
        kind = _git(repo, "cat-file", "-t", sha).strip()
    if kind != b"commit":
        raise ReleaseError("remote ref does not identify a commit")


def _require_ancestor(repo: Path, sha: str, tip: str, branch: str) -> None:
    _ensure_commit(repo, tip)
    result = subprocess.run(
        ["git", "-C", str(repo), "merge-base", "--is-ancestor", sha, tip],
        capture_output=True,
    )
    if result.returncode:
        raise ReleaseError(f"cannot prove {sha} is in origin/{branch} history")


def _require_provenance(repo: Path, tips: dict[str, str], source_sha: str, build_sha: str) -> None:
    for sha, branch in ((source_sha, SOURCE_BRANCH), (build_sha, BUILD_BRANCH)):
        if branch not in tips:
            raise ReleaseError(f"missing origin/{branch}")
        _require_ancestor(repo, sha, tips[branch], branch)


def _package_entries(repo: Path, staging: Path, package: Path) -> dict:
    entries = {}
    for file in sorted(package.rglob("*")):
        if not file.is_file():
            continue
        path = file.relative_to(staging).as_posix()
        oid = _git(repo, "hash-object", "-w", "--no-filters", str(file)).decode().strip()
        mode = "100755" if file.stat().st_mode & 0o111 else "100644"
        entries[path] = (mode, "blob", oid)
    return entries


def _release_entries(repo: Path, tip: str | None) -> dict:
    if tip is None:
        return {}
    _ensure_commit(repo, tip)
    entries = GitSnapshot(repo, tip).entries
    packages = set()
    for path, (mode, kind, _) in entries.items():
        parts = path.split("/")
        if (len(parts) < 4 or parts[0] != "models"
                or not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", parts[1])
                or not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)-exp\.[1-9][0-9]*", parts[2])
                or kind != "blob" or mode not in ("100644", "100755")):
            raise ReleaseError("existing release-exp ref is not a dedicated release tree")
        packages.add("/".join(parts[:3]))
    if any(f"{prefix}/manifest.json" not in entries for prefix in packages):
        raise ReleaseError("existing release tree has an incomplete package")
    return entries


def _index_git(repo: Path, index: Path, *args: str) -> bytes:
    env = {**os.environ, "GIT_INDEX_FILE": str(index)}
    return subprocess.run(
        ["git", "-C", str(repo), *args], env=env, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout


def _new_commit(repo: Path, index: Path, parent: str | None, entries: dict,
                owner: str, version: str) -> str:
    if parent is None:
        _index_git(repo, index, "read-tree", "--empty")
    else:
        _index_git(repo, index, "read-tree", parent)
    for path, (mode, _, oid) in sorted(entries.items()):
        _index_git(repo, index, "update-index", "--add", "--cacheinfo", f"{mode},{oid},{path}")
    tree = _index_git(repo, index, "write-tree").decode().strip()
    parents = ("-p", parent) if parent else ()
    return _git(repo, "commit-tree", tree, *parents, "-m",
                f"Release {owner} {version} (EXP)").decode().strip()


def publish_experiment(*, repo: Path, source_sha: str, build_sha: str,
                       owner_id: str, version: str, request_sha: str | None = None) -> str:
    """Publish only to origin/release-exp, using a non-forced explicit refspec.

    The caller must be an authorized maintainer on a trusted checkout. The
    source and build commits may be historical, but must be in the accepted
    remote branch histories. No ordinary CI build calls this command.
    """
    repo = repo.resolve()
    for sha in (source_sha, build_sha):
        if not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ReleaseError("an exact commit SHA is required")
    _check_remote(repo)
    tips = _remote_tips(repo)
    _require_provenance(repo, tips, source_sha, build_sha)
    if request_sha is not None and tips.get(SOURCE_BRANCH) != request_sha:
        raise ReleaseError("accepted EXP release request moved")
    parent = tips.get(RELEASE_BRANCH)
    with tempfile.TemporaryDirectory(prefix="cad-release-publish-") as tmp:
        work = Path(tmp).resolve()
        staging = work / "staging"
        package = assemble_release(repo=repo, source_sha=source_sha, build_sha=build_sha,
                                   owner_id=owner_id, version=version, output=staging)
        expected = _package_entries(repo, staging, package)
        existing = _release_entries(repo, parent)
        prefix = package.relative_to(staging).as_posix() + "/"
        previous = {path: entry for path, entry in existing.items() if path.startswith(prefix)}
        if previous:
            if previous != expected:
                raise ReleaseError("release version already exists with different content")
            # An identical request does not create another Git commit.
            return parent
        commit = _new_commit(repo, work / "index", parent, expected, owner_id, version)
        # Recheck the release tip before pushing. Git's normal fast-forward
        # protection is the final guard against a concurrent publisher.
        latest = _remote_tips(repo)
        if latest.get(RELEASE_BRANCH) != parent:
            raise ReleaseError("release-exp changed during assembly; retry from its new tip")
        _require_provenance(repo, latest, source_sha, build_sha)
        if request_sha is not None and latest.get(SOURCE_BRANCH) != request_sha:
            raise ReleaseError("accepted EXP release request moved during assembly")
        _git(repo, "push", "--porcelain", "--no-follow-tags", "origin",
             f"{commit}:refs/heads/{RELEASE_BRANCH}")
        after = _remote_tips(repo)
        if RELEASE_BRANCH not in after:
            raise ReleaseError("publication did not advertise release-exp")
        _require_ancestor(repo, commit, after[RELEASE_BRANCH], RELEASE_BRANCH)
        return commit


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--build-sha", required=True)
    parser.add_argument("--owner", required=True)
    parser.add_argument("--version", required=True)
    args = parser.parse_args(argv)
    print(publish_experiment(repo=args.repo, source_sha=args.source_sha, build_sha=args.build_sha,
                             owner_id=args.owner, version=args.version))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
