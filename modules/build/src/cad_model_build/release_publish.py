"""Append a verified stable package to a dedicated generated Git branch.

This library has no CLI or workflow trigger. The caller must enforce release
authorization and validate source and build evidence before calling it.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

from .release import (GitSnapshot, ReleaseError, _git, file_inventory, require_version,
                      validate_release_selection)


RELEASE_BRANCH = "release"
RELEASE_REF = f"refs/heads/{RELEASE_BRANCH}"


def _check_remote(repo: Path) -> None:
    fetch = _git(repo, "remote", "get-url", "--all", "origin").splitlines()
    push = _git(repo, "remote", "get-url", "--push", "--all", "origin").splitlines()
    if len(fetch) != 1 or fetch != push:
        raise ReleaseError("origin requires one matching fetch and push URL")
    mirror = subprocess.run(
        ["git", "-C", str(repo), "config", "--bool", "--get", "remote.origin.mirror"],
        capture_output=True,
    )
    if mirror.returncode not in (0, 1) or mirror.stdout.strip() == b"true":
        raise ReleaseError("a mirrored origin is not a release destination")


def _remote_tip(repo: Path) -> str | None:
    lines = _git(repo, "ls-remote", "--heads", "origin", RELEASE_REF).decode().splitlines()
    if not lines:
        return None
    if len(lines) != 1:
        raise ReleaseError("unexpected release ref response")
    sha, ref = lines[0].split("\t")
    if ref != RELEASE_REF or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ReleaseError("invalid release ref response")
    return sha


def _ensure_commit(repo: Path, sha: str) -> None:
    try:
        kind = _git(repo, "cat-file", "-t", sha).strip()
    except subprocess.CalledProcessError:
        _git(repo, "fetch", "--no-tags", "--no-write-fetch-head", "--refmap=",
             "--no-recurse-submodules", "origin", sha)
        kind = _git(repo, "cat-file", "-t", sha).strip()
    if kind != b"commit":
        raise ReleaseError("release ref is not a commit")


def _package_identity(manifest: dict) -> tuple[str, str]:
    if not isinstance(manifest, dict) or manifest.get("schema") != 1 or manifest.get("channel") != "stable":
        raise ReleaseError("stable release manifest required")
    owner, version = manifest.get("owner"), manifest.get("version")
    if not isinstance(owner, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", owner):
        raise ReleaseError("invalid release owner")
    if not isinstance(version, str):
        raise ReleaseError("invalid stable release version")
    require_version(version, "stable")
    validate_release_selection(manifest)
    return owner, version


def _package_entries(repo: Path, package: Path) -> tuple[str, dict]:
    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
    owner, version = _package_identity(manifest)
    actual = file_inventory(package, include_manifest=False)
    if manifest.get("files") != actual:
        raise ReleaseError("release manifest differs from package inventory")
    prefix = f"models/{owner}/{version}/"
    entries = {}
    for relative, metadata in file_inventory(package).items():
        oid = _git(repo, "hash-object", "-w", "--no-filters", str(package / relative)).decode().strip()
        mode = "100755" if metadata["executable"] else "100644"
        entries[prefix + relative] = (mode, "blob", oid)
    return prefix, entries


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
                or kind != "blob" or mode not in ("100644", "100755")):
            raise ReleaseError("existing release ref is not a dedicated release tree")
        require_version(parts[2], "stable")
        packages.add("/".join(parts[:3]))
    if not packages:
        raise ReleaseError("existing release ref has no packages")
    digests = {}
    for prefix in sorted(packages):
        path = f"{prefix}/manifest.json"
        if path not in entries:
            raise ReleaseError("existing release tree has an incomplete package")
        manifest = json.loads(_git(repo, "cat-file", "blob", entries[path][2]))
        owner, version = _package_identity(manifest)
        files = manifest.get("files")
        observed = {path.removeprefix(prefix + "/") for path in entries if path.startswith(prefix + "/")}
        if (prefix != f"models/{owner}/{version}" or not isinstance(files, dict)
                or observed != {"manifest.json", *files}):
            raise ReleaseError("existing release manifest differs from its tree")
        # A manual edit to an archived file must not be accepted as part of
        # the next release. Reuse blob digests across identical components.
        for relative, metadata in files.items():
            mode, _, oid = entries[f"{prefix}/{relative}"]
            if oid not in digests:
                data = _git(repo, "cat-file", "blob", oid)
                digests[oid] = (hashlib.sha256(data).hexdigest(), len(data))
            digest, size = digests[oid]
            if metadata != {"sha256": digest, "bytes": size,
                            "executable": mode == "100755"}:
                raise ReleaseError("existing release file differs from its manifest")
    return entries


def _index_git(repo: Path, index: Path, *args: str) -> bytes:
    env = {**os.environ, "GIT_INDEX_FILE": str(index)}
    return subprocess.run(
        ["git", "-C", str(repo), *args], env=env, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout


def _new_commit(repo: Path, index: Path, parent: str | None,
                entries: dict, prefix: str) -> str:
    _index_git(repo, index, "read-tree", parent or "--empty")
    for path, (mode, _, oid) in sorted(entries.items()):
        _index_git(repo, index, "update-index", "--add", "--cacheinfo", f"{mode},{oid},{path}")
    tree = _index_git(repo, index, "write-tree").decode().strip()
    parents = ("-p", parent) if parent else ()
    return _git(repo, "commit-tree", tree, *parents, "-m",
                f"Release {prefix.removeprefix('models/').rstrip('/')}").decode().strip()


def append_release(*, repo: Path, package: Path, require_fresh) -> str:
    """Append one package without force-pushing or modifying any sibling ref."""
    repo = repo.resolve()
    _check_remote(repo)
    require_fresh()
    parent = _remote_tip(repo)
    prefix, expected = _package_entries(repo, package)
    existing = _release_entries(repo, parent)
    previous = {path: entry for path, entry in existing.items() if path.startswith(prefix)}
    if previous:
        if previous != expected:
            raise ReleaseError("release version already exists with different content")
        require_fresh()
        if _remote_tip(repo) != parent:
            raise ReleaseError("release branch changed during assembly")
        return parent
    with tempfile.TemporaryDirectory(prefix="cad-release-publish-") as tmp:
        commit = _new_commit(repo, Path(tmp) / "index", parent, expected, prefix)
    # Check the whole proposed tree, including every previous release.
    if GitSnapshot(repo, commit).entries != {**existing, **expected}:
        raise ReleaseError("new release tree would modify existing content")
    require_fresh()
    if _remote_tip(repo) != parent:
        raise ReleaseError("release branch changed during assembly")
    _git(repo, "push", "--porcelain", "--no-follow-tags", "origin",
         f"{commit}:{RELEASE_REF}")
    after = _remote_tip(repo)
    if after is None:
        raise ReleaseError("publication did not advertise release ref")
    _ensure_commit(repo, after)
    result = subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", commit, after],
                            capture_output=True)
    if result.returncode:
        raise ReleaseError("published release is absent from remote history")
    return commit
