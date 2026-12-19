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


def read_release_index(repo: Path, repository: str | None = None) -> dict:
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
    index = index_commit(repo, sha)
    if repository is not None:
        attach_zip_links(repo, repository, index)
    return index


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
        scope = manifest.get("release_scope")
        source_owner = manifest.get("source_owner")
        if scope is not None:
            if (scope not in ("target", "family")
                    or not isinstance(source_owner, str) or not _OWNER.fullmatch(source_owner)
                    or not isinstance(manifest.get("source_owners"), list)
                    or source_owner not in manifest["source_owners"]
                    or (scope == "target" and
                        (manifest.get("release_target") != owner or variants != [owner]))
                    or (scope == "family" and
                        (source_owner != owner or "release_target" in manifest))):
                raise PagesVerificationError("invalid release selection manifest")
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
            "release_id": owner,
            "source_commit": manifest["source_commit"], "variants": downloads,
            **({"scope": scope, "source_owner": source_owner} if scope else {}),
        })
    for releases in owners.values():
        releases.sort(key=lambda item: tuple(map(int, item["version"].split("."))), reverse=True)
    return {"commit": sha, "owners": owners}


def _published_assets(repository: str) -> list:
    """Read GitHub Release metadata once, including all result pages."""
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise PagesVerificationError("invalid release distribution repository")
    result = subprocess.run(
        ["gh", "api", "--paginate", "--slurp",
         f"repos/{repository}/releases?per_page=100"],
        capture_output=True,
    )
    if result.returncode:
        raise PagesVerificationError("GitHub Release metadata is unavailable")
    try:
        pages = json.loads(result.stdout)
        if not isinstance(pages, list) or not all(isinstance(page, list) for page in pages):
            raise ValueError("invalid release pages")
        return [item for page in pages for item in page]
    except (ValueError, UnicodeError) as exc:
        raise PagesVerificationError("invalid GitHub Release metadata") from exc


def attach_zip_links(repo: Path, repository: str, index: dict) -> None:
    """Add links to visible published assets, never predict unpublished URLs.

    Distribution verifies ZIP bytes before publishing. Pages checks visibility,
    the fixed tag and package history, not every ZIP's bytes again.
    """
    if not index["commit"]:
        return
    try:
        releases = _published_assets(repository)
        tags = {}
        for line in _git(repo, "ls-remote", "--tags", "--refs", "origin",
                         "refs/tags/cad-*").decode().splitlines():
            sha, sep, ref = line.partition("\t")
            if not sep or not _SHA.fullmatch(sha) or not ref.startswith("refs/tags/cad-"):
                raise PagesVerificationError("invalid distribution tag response")
            if ref in tags:
                raise PagesVerificationError("ambiguous distribution tag")
            tags[ref] = sha
    except (PagesVerificationError, OSError) as exc:
        print(f"Warning: ZIP links omitted: {exc}", flush=True)
        return

    by_tag = {}
    for item in releases:
        if isinstance(item, dict) and isinstance(item.get("tag_name"), str):
            by_tag.setdefault(item["tag_name"], []).append(item)
    for owner, versions in index["owners"].items():
        for version in versions:
            number = version["version"]
            tag = f"cad-{owner}-v{number}"
            records = by_tag.get(tag, [])
            if len(records) != 1:
                continue
            record = records[0]
            if (record.get("draft") is not False or record.get("prerelease") is not False
                    or not isinstance(record.get("published_at"), str)
                    or not record["published_at"]):
                continue
            assets = record.get("assets")
            name = f"{owner}-{number}.zip"
            url = f"https://github.com/{repository}/releases/download/{tag}/{name}"
            if not isinstance(assets, list) or len(assets) != 1 or not isinstance(assets[0], dict):
                continue
            asset = assets[0]
            if (asset.get("name") != name or asset.get("state") != "uploaded"
                    or type(asset.get("size")) is not int or asset["size"] <= 0
                    or asset.get("browser_download_url") != url):
                continue
            history = _git(repo, "log", "--first-parent", "--full-history", "--format=%H",
                           index["commit"], "--", version["path"]).decode().splitlines()
            if len(history) != 1 or tags.get(f"refs/tags/{tag}") != history[0]:
                continue
            version["zip_url"] = url
