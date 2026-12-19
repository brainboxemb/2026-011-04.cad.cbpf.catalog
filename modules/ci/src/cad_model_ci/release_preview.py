"""Resolve accepted MAIN output and prepare a read-only model release ZIP."""
from __future__ import annotations

import argparse
import filecmp
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from cad_model_build.release import ReleaseError, _git, file_inventory

from .history import HistoryError, require_exact_history
from .release import assemble_main_release


def _remote_tips(repo):
    refs = {"refs/heads/main", "refs/heads/build"}
    tips = {}
    for line in _git(repo, "ls-remote", "--heads", "origin", *sorted(refs)).decode().splitlines():
        sha, ref = line.split("\t")
        if ref not in refs or ref in tips or not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ReleaseError("invalid origin ref response")
        tips[ref] = sha
    if set(tips) != refs:
        raise ReleaseError("origin requires both MAIN and build refs")
    return tips["refs/heads/main"], tips["refs/heads/build"]


def _fetch_commits(repo, *commits):
    # The release proof needs the exact MAIN and build ancestries only.
    try:
        require_exact_history(repo, *commits)
    except HistoryError as exc:
        raise ReleaseError("release preview requires exact complete Git history") from exc


def _scope_tree(repo, sha):
    return _git(repo, "rev-parse", "--verify", f"{sha}:main").decode().strip()


def resolve_main(repo, expected_main):
    """Select the immutable commit that last changed the published MAIN scope."""
    if not re.fullmatch(r"[0-9a-f]{40}", expected_main):
        raise ReleaseError("an exact expected MAIN commit is required")
    main, build = _remote_tips(repo)
    if main != expected_main:
        raise ReleaseError("MAIN changed since the request; start a new preview")
    _fetch_commits(repo, main, build)
    # Use the first-parent history so unrelated DEV/EXP/TEST updates cannot
    # change the package identity when MAIN output is byte-identical.
    revision = _git(repo, "log", "-1", "--first-parent", "--format=%H",
                    build, "--", "main").decode().strip()
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ReleaseError("no published MAIN scope in build history")
    tree = _scope_tree(repo, revision)
    if tree != _scope_tree(repo, build):
        raise ReleaseError("cannot identify the current MAIN output commit")
    plan = json.loads(_git(repo, "show", f"{revision}:main/completed-build-plan.json"))
    if (plan.get("namespace") != "main" or plan.get("source_ref") != "main"
            or plan.get("source_sha") != main):
        raise ReleaseError("published MAIN output does not match the requested MAIN source")
    return main, revision, tree


def require_unchanged(repo, source_sha, scope_tree):
    """Reject changed MAIN source or output; allow unrelated generated scopes."""
    main, build = _remote_tips(repo)
    if main != source_sha:
        raise ReleaseError("MAIN changed during release preview")
    _fetch_commits(repo, main, build)
    if _scope_tree(repo, build) != scope_tree:
        raise ReleaseError("published MAIN output changed during release preview")


def write_zip(package: Path, destination: Path) -> Path:
    """Archive exact package bytes with stable names, timestamps and Unix modes."""
    files = file_inventory(package)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_symlink():
        raise ReleaseError("unsafe existing ZIP destination")
    with tempfile.TemporaryDirectory(prefix=".release-zip-", dir=destination.parent) as tmp:
        archive = Path(tmp) / "package.zip"
        with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as output:
            for relative, metadata in sorted(files.items()):
                entry = ZipInfo(relative, date_time=(1980, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = (0o100755 if metadata["executable"] else 0o100644) << 16
                entry.compress_type = ZIP_DEFLATED
                entry._compresslevel = 9
                with (package / relative).open("rb") as src, output.open(entry, "w") as dst:
                    shutil.copyfileobj(src, dst)
        # Exclusive link: a competing writer cannot overwrite an accepted ZIP.
        try:
            os.link(archive, destination)
        except FileExistsError:
            if (destination.is_symlink() or not destination.is_file()
                    or not filecmp.cmp(archive, destination, shallow=False)):
                raise ReleaseError("release ZIP already exists with different content")
    return destination


def prepare_preview(*, repo, expected_main, owner_id, version, output, selection="family"):
    """Resolve, validate and archive an experimental candidate for a stable version."""
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", version):
        raise ReleaseError("version must be numeric major.minor.patch")
    repo = repo.resolve()
    output = output.absolute()
    if (output.resolve() != output or output == repo or output.is_relative_to(repo)
            or repo.is_relative_to(output)):
        raise ReleaseError("preview output must be separate from the source checkout")
    source_sha, build_sha, tree = resolve_main(repo, expected_main)
    output.mkdir(parents=True, exist_ok=True)
    candidate_version = f"{version}-exp.1"
    with tempfile.TemporaryDirectory(prefix=".release-preview-", dir=output) as tmp:
        package = assemble_main_release(repo=repo, source_sha=source_sha,
                                        build_sha=build_sha, owner_id=owner_id,
                                        version=candidate_version, output=Path(tmp),
                                        selection=selection)
        require_unchanged(repo, source_sha, tree)
        destination = output / f"{owner_id}-{candidate_version}.zip"
        return write_zip(package, destination)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--expected-main", required=True)
    parser.add_argument("--owner", required=True, help="Release target or family ID")
    parser.add_argument("--selection", choices=("target", "family"), default="family")
    parser.add_argument("--version", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    print(prepare_preview(repo=args.repo, expected_main=args.expected_main,
                          owner_id=args.owner, version=args.version, output=args.output,
                          selection=args.selection))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
