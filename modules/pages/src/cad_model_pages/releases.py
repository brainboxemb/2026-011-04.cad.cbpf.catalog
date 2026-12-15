"""Read the stable release index without copying any CAD artifacts."""
from __future__ import annotations

import json
from pathlib import Path, PurePosixPath
import re
import subprocess

from .verify import PagesVerificationError


_SHA = re.compile(r"[0-9a-f]{40}")
_OWNER = re.compile(r"[a-z0-9][a-z0-9._-]*")
_VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")


def _git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if result.returncode:
        raise PagesVerificationError(f"release index git {args[0]} failed: {result.stderr.decode(errors='replace').strip()}")
    return result.stdout


def _safe_path(value):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        return False
    path = PurePosixPath(value)
    return (not path.is_absolute() and path.as_posix() == value and bool(path.parts)
            and all(part not in (".", "..") and part.casefold() != ".git" for part in path.parts)
            and not any(ord(char) < 32 for char in value))


def read_release_index(repo: Path) -> dict:
    """Resolve origin/release once; absent branch is an ordinary empty catalog."""
    response = _git(repo, "ls-remote", "--heads", "origin", "refs/heads/release").decode().splitlines()
    if not response:
        return {"commit": None, "owners": {}}
    if len(response) != 1:
        raise PagesVerificationError("ambiguous release branch")
    sha, sep, ref = response[0].partition("\t")
    if not sep or not _SHA.fullmatch(sha) or ref != "refs/heads/release":
        raise PagesVerificationError("invalid release ref")
    _git(repo, "fetch", "--no-tags", "--no-write-fetch-head", "--refmap=",
         "--no-recurse-submodules", "origin", sha)
    return index_commit(repo, sha)


def index_commit(repo: Path, sha: str) -> dict:
    """Validate package inventory from tracked paths; publisher owns byte verification."""
    if not _SHA.fullmatch(sha) or _git(repo, "cat-file", "-t", sha).strip() != b"commit":
        raise PagesVerificationError("invalid release commit")
    packages = {}
    for entry in _git(repo, "ls-tree", "-r", "-z", "--full-tree", sha).split(b"\0"):
        if not entry:
            continue
        header, raw_path = entry.split(b"\t", 1)
        mode, kind, oid = header.decode().split()
        path = raw_path.decode()
        parts = path.split("/")
        if (not _safe_path(path) or len(parts) < 4 or parts[0] != "models"
                or not _OWNER.fullmatch(parts[1]) or not _VERSION.fullmatch(parts[2])
                or kind != "blob" or mode not in ("100644", "100755")):
            raise PagesVerificationError("invalid stable release tree")
        packages.setdefault((parts[1], parts[2]), {})["/".join(parts[3:])] = oid

    if not packages:
        raise PagesVerificationError("release branch has no packages")
    owners = {}
    for (owner, version), paths in sorted(packages.items()):
        if "manifest.json" not in paths:
            raise PagesVerificationError("missing release manifest")
        try:
            manifest = json.loads(_git(repo, "cat-file", "blob", paths["manifest.json"]))
        except (ValueError, UnicodeError) as exc:
            raise PagesVerificationError("invalid release manifest") from exc
        if not isinstance(manifest, dict):
            raise PagesVerificationError("invalid release manifest")
        files = manifest.get("files")
        variants = manifest.get("public_variants")
        if (manifest.get("schema") != 1 or manifest.get("channel") != "stable"
                or manifest.get("owner") != owner or manifest.get("version") != version
                or not all(isinstance(manifest.get(key), str) and _SHA.fullmatch(manifest[key])
                           for key in ("source_commit", "build_commit"))
                or manifest.get("qualification_verification") != "full"
                or not isinstance(files, dict) or set(paths) != {"manifest.json", *files}
                or not isinstance(variants, list) or not variants
                or not all(isinstance(v, str) and _OWNER.fullmatch(v) for v in variants)
                or len(set(variants)) != len(variants)
                or not any(p.startswith("source/") for p in paths)):
            raise PagesVerificationError("release manifest differs from its tree")
        downloads = {}
        for variant in variants:
            prefix = f"build/models/{variant}/"
            links = {ext: prefix + f"model.{ext}" for ext in ("sc", "step", "stl")
                     if prefix + f"model.{ext}" in paths}
            if "sc" not in links or "step" not in links:
                raise PagesVerificationError("release variant is missing CAD files")
            downloads[variant] = links
        owners.setdefault(owner, []).append({
            "version": version, "path": f"models/{owner}/{version}",
            "source_commit": manifest["source_commit"], "variants": downloads,
        })
    for releases in owners.values():
        releases.sort(key=lambda item: tuple(map(int, item["version"].split("."))), reverse=True)
    return {"commit": sha, "owners": owners}
