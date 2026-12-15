"""Stable release publisher candidate; not connected to any live workflow."""
from pathlib import Path
import tempfile

from cad_model_build.release import ReleaseError, require_version
from cad_model_build.release_publish import append_release

from .release import assemble_main_release
from .release_preview import resolve_main, require_unchanged


def publish_selected_release(*, repo: Path, expected_main: str, expected_build: str,
                             owner_id: str, version: str) -> str:
    """Publish an explicitly selected exact stable pair after full validation.

    This internal function is not an authorization interface. A future trusted
    MAIN workflow must verify maintainer approval before invoking it.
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
            channel="stable",
        )
        return append_release(
            repo=repo, package=package,
            require_fresh=lambda: require_unchanged(repo, source, tree),
        )
