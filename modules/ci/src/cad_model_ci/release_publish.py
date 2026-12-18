"""Prepare and publish an explicitly selected stable model release."""
import argparse
import json
from pathlib import Path
import tempfile

from cad_model_build.release import ReleaseError, require_version
from cad_model_build.release_publish import append_release

from .release import assemble_main_release
from .release_preview import resolve_main, require_unchanged


def publish_selected_release(*, repo: Path, expected_main: str, expected_build: str,
                             owner_id: str, version: str, selection: str = "family") -> str:
    """Publish an explicitly selected exact stable pair after full validation.

    This function is not an authorization interface. The trusted MAIN workflow
    must verify maintainer approval before invoking it.
    """
    require_version(version, "stable")
    repo = repo.resolve()
    source, build, tree = resolve_main(repo, expected_main)
    if build != expected_build:
        raise ReleaseError("selected build differs from current MAIN publication")
    with tempfile.TemporaryDirectory(prefix="cad-stable-release-") as tmp:
        package = assemble_main_release(
            repo=repo, source_sha=source, build_sha=build,
            owner_id=owner_id, version=version, output=Path(tmp).resolve(),
            channel="stable", selection=selection,
        )
        return append_release(
            repo=repo, package=package,
            require_fresh=lambda: require_unchanged(repo, source, tree),
        )


def prepare_selected_release(*, repo: Path, expected_main: str,
                             owner_id: str, version: str, selection: str = "family") -> dict:
    """Validate a stable package without publishing or writing a Git ref."""
    require_version(version, "stable")
    repo = repo.resolve()
    source, build, tree = resolve_main(repo, expected_main)
    with tempfile.TemporaryDirectory(prefix="cad-release-preflight-") as tmp:
        assemble_main_release(
            repo=repo, source_sha=source, build_sha=build,
            owner_id=owner_id, version=version, output=Path(tmp).resolve(),
            channel="stable", selection=selection,
        )
        require_unchanged(repo, source, tree)
    return {"source_sha": source, "build_sha": build, "owner": owner_id,
            "version": version, "selection": selection}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--expected-main", required=True)
    parser.add_argument("--owner", required=True, help="Release target or family ID")
    parser.add_argument("--selection", choices=("target", "family"), default="family")
    parser.add_argument("--version", required=True)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--prepare", action="store_true")
    modes.add_argument("--publish", action="store_true")
    parser.add_argument("--expected-build")
    args = parser.parse_args(argv)
    common = dict(repo=args.repo, expected_main=args.expected_main,
                  owner_id=args.owner, version=args.version, selection=args.selection)
    if args.prepare:
        if args.expected_build is not None:
            parser.error("--expected-build is only accepted with --publish")
        print(json.dumps(prepare_selected_release(**common), sort_keys=True))
    else:
        if args.expected_build is None:
            parser.error("--publish requires the exact --expected-build")
        print(publish_selected_release(**common, expected_build=args.expected_build))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
