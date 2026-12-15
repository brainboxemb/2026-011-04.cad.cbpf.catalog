"""Versioned static website packages and scope-local staging.

The caller must authenticate the artifact and supply its expected identity.
This module neither resolves GitHub authorization nor pushes a Git branch.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import stat
import tempfile


SCOPES = ("main", "dev", "test", "exp")
SIBLINGS = frozenset(SCOPES[1:])
IDENTITY_KEYS = ("scope", "review", "source", "renderer", "build", "plan_sha256")
RECEIPT = "publication-receipt.json"


class PackageError(RuntimeError):
    """The package or its publication target violates the static contract."""


def _digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _identity(value: dict) -> dict:
    if not isinstance(value, dict) or set(value) != set(IDENTITY_KEYS):
        raise PackageError("invalid package identity fields")
    if value["scope"] not in SCOPES:
        raise PackageError("invalid scope")
    review = value["review"]
    if value["scope"] == "test":
        if type(review) is not int or review < 1:
            raise PackageError("TEST requires a positive review number")
    elif review is not None:
        raise PackageError("only TEST packages may identify a review")
    # A TEST package can carry its own review assets without first writing
    # a durable CAD branch. Its exact CI run is authenticated by the caller.
    if value["scope"] == "test" and value["source"] != value["renderer"]:
        raise PackageError("TEST requires its exact source renderer")
    for key in ("source", "renderer", "build", "plan_sha256"):
        if key == "build" and value["scope"] == "test" and value[key] is None:
            continue
        length = 64 if key == "plan_sha256" else 40
        if not isinstance(value[key], str) or not re.fullmatch(
                f"[0-9a-f]{{{length}}}", value[key]):
            raise PackageError(f"invalid {key} digest")
    return value


def destination_parts(expected: dict) -> tuple[str, ...]:
    """Map the authenticated identity to its sole allowed output directory."""
    expected = _identity(expected)
    scope = expected["scope"]
    if scope == "main":
        return ()
    if scope == "test":
        return ("test", f"pr-{expected['review']}")
    return (scope,)


def _regular_tree(root: Path, scope: str) -> dict:
    """Inventory the actual tree, rejecting unsafe entries before any copy."""
    if root.is_symlink() or not root.is_dir():
        raise PackageError("site must be a real directory")
    result = {}
    seen = set()

    def visit(directory: Path):
        for path in sorted(directory.iterdir()):
            parts = path.relative_to(root).parts
            relative = "/".join(parts)
            folded = relative.casefold()
            if (folded in seen or any(
                    part.casefold() in {".git", ".github", ".gitignore", ".gitattributes",
                                        ".gitmodules", ".gitconfig"}
                    or "\\" in part or ":" in part
                    or any(ord(char) < 32 or ord(char) == 127 for char in part)
                    or part.endswith((" ", "."))
                    for part in parts)):
                raise PackageError(f"unsafe or ambiguous path: {relative}")
            seen.add(folded)
            if scope == "main" and parts[0].casefold() in SIBLINGS:
                raise PackageError(f"reserved MAIN scope: {relative}")
            if parts[0].casefold() in {".nojekyll", "cname", RECEIPT}:
                raise PackageError(f"publisher-owned path: {relative}")
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                visit(path)
            elif stat.S_ISREG(mode):
                result[relative] = {"size": path.stat().st_size, "sha256": _digest(path)}
            else:
                raise PackageError(f"non-regular site entry: {relative}")

    visit(root)
    if not result.get("index.html", {}).get("size"):
        raise PackageError("missing or empty site index")
    return result


def make_package(site: Path, expected: dict) -> dict:
    expected = _identity(expected)
    files = _regular_tree(site, expected["scope"])
    return {"schema": 1, "identity": dict(expected), "files": files}


def verify_package(site: Path, manifest: dict, expected: dict) -> None:
    if manifest != make_package(site, expected):
        raise PackageError("package manifest or file inventory differs")


def replace_scope(site: Path, manifest: dict, expected: dict, target: Path) -> None:
    """Replace one scope in a disposable local Pages staging tree.

    The caller must commit/push with a separately verified freshness check.
    Never use a live serving directory as the staging tree.
    """
    verify_package(site, manifest, expected)
    if target.is_symlink() or not target.is_dir():
        raise PackageError("target must be a real staging directory")
    site, target = site.resolve(), target.resolve()
    if site.is_relative_to(target) or target.is_relative_to(site):
        raise PackageError("package and target overlap")
    scope = expected["scope"]
    reserved = SIBLINGS | {".git", ".nojekyll", "cname"}
    # On a case-sensitive filesystem a differently cased root scope would
    # otherwise survive replacement or shadow the authorized destination.
    for child in target.iterdir():
        folded = child.name.casefold()
        canonical = "CNAME" if folded == "cname" else folded
        if folded in reserved and child.name != canonical:
            raise PackageError(f"ambiguous target path: {child.name}")
        if folded in SIBLINGS and (child.is_symlink() or not child.is_dir()):
            raise PackageError(f"invalid existing scope: {child.name}")

    # Stage and rehash a full copy before removing anything from the target.
    with tempfile.TemporaryDirectory(prefix="pages-scope-", dir=target.parent) as tmp:
        staged = Path(tmp) / "site"
        shutil.copytree(site, staged, symlinks=True)
        verify_package(staged, manifest, expected)
        if scope == "main":
            for child in tuple(target.iterdir()):
                if child.name.casefold() not in reserved:
                    _remove(child)
            for child in staged.iterdir():
                child.rename(target / child.name)
        else:
            destination = target.joinpath(*destination_parts(expected))
            if scope == "test":
                destination.parent.mkdir(exist_ok=True)
                for child in destination.parent.iterdir():
                    if child.name.casefold() == destination.name.casefold() and (
                            child.name != destination.name or child.is_symlink()
                            or not child.is_dir()):
                        raise PackageError("invalid existing TEST review scope")
            if destination.exists():
                _remove(destination)
            staged.rename(destination)


def _remove(path: Path) -> None:
    if path.is_symlink() or not path.is_dir():
        path.unlink()
    else:
        shutil.rmtree(path)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("pack", "verify", "stage"))
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--scope", choices=SCOPES, required=True)
    parser.add_argument("--review", type=int)
    parser.add_argument("--source", required=True)
    parser.add_argument("--renderer", required=True)
    parser.add_argument("--build", help="durable build commit; optional for self-contained TEST")
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--target", type=Path)
    args = parser.parse_args(argv)
    expected = {key: getattr(args, key) for key in IDENTITY_KEYS}
    if args.manifest.resolve().is_relative_to(args.site.resolve()):
        raise PackageError("manifest must be outside the site")
    if args.command == "pack":
        manifest = make_package(args.site, expected)
        args.manifest.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                                 encoding="utf-8")
    else:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        if args.command == "stage":
            if args.target is None:
                parser.error("--target is required for stage")
            replace_scope(args.site, manifest, expected, args.target)
        else:
            verify_package(args.site, manifest, expected)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
