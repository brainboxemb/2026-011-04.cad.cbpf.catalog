"""Assemble all existing durable CAD scopes using one explicit site renderer."""

from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import tempfile
from time import perf_counter

from .build import build, build_checkout_commit
from .history import git_head
from .verify import PUBLIC_SCOPES, PagesVerificationError, read_durable_scopes


def _git(repo: Path, *args: str, check: bool = True):
    result = subprocess.run(["git", "-C", str(repo), *args], check=False,
                            capture_output=True, text=True)
    if check and result.returncode:
        raise PagesVerificationError(f"git {args[0]} failed: {result.stderr.strip()}")
    return result


def _restore_renderer_history(repo: Path, renderer_commit: str) -> None:
    """Fetch complete ancestry of the exact renderer, not all remote branches."""
    if _git(repo, "rev-parse", "--is-shallow-repository").stdout.strip() == "true":
        _git(repo, "fetch", "--unshallow", "--no-tags",
             "--no-recurse-submodules", "origin", renderer_commit)
    if _git(repo, "rev-parse", "--is-shallow-repository").stdout.strip() != "false":
        raise PagesVerificationError("renderer history remains shallow")
    if git_head(repo) != renderer_commit:
        raise PagesVerificationError("renderer moved while restoring history")


def assemble(*, repo: Path, build_root: Path, destination: Path, base_url: str,
             source_repository: str | None = None, scope: str | None = None,
             expected_source_sha: str | None = None) -> None:
    """Render all existing scopes, or one read-only preview, without CAD.

    The current source checkout supplies the renderer. Each durable plan
    identifies its own model source, which is checked out in a temporary
    Git worktree. The renderer and model source revisions stay distinct.
    """
    started = perf_counter()
    repo, build_root, destination = repo.resolve(), build_root.resolve(), destination.resolve()
    if build_root == repo or not (build_root / ".git").exists():
        raise PagesVerificationError("assembly requires a separate generated Git checkout")
    if (repo.is_relative_to(destination)
            or (destination.is_relative_to(repo) and not destination.is_relative_to(repo / "build"))
            or destination.is_relative_to(build_root) or build_root.is_relative_to(destination)):
        raise PagesVerificationError("Pages destination overlaps an input directory")

    scopes = read_durable_scopes(build_root)
    if scope is None:
        if expected_source_sha is not None:
            raise PagesVerificationError("an expected source requires one preview scope")
    else:
        if scope not in scopes:
            raise PagesVerificationError(f"preview scope is not available: {scope}")
        if scope == "test" and expected_source_sha is None:
            raise PagesVerificationError("a rolling test preview requires its exact source SHA")
        if expected_source_sha is not None and scopes[scope]["source_sha"] != expected_source_sha:
            raise PagesVerificationError(f"preview scope source does not match: {scope}")
        scopes = {scope: scopes[scope]}
    single_scope = scope is not None
    renderer_commit = git_head(repo)
    build_commit = git_head(build_root)
    for scope in scopes:
        if build_checkout_commit(build_root / scope) != build_commit:
            raise PagesVerificationError("generated build checkout moved before assembly")

    # Full history is needed for model modification dates and stable ancestry.
    _restore_renderer_history(repo, renderer_commit)

    # Fetch only a historical source absent from the existing repository.
    # This never writes to the remote. Resolve all sources before rendering.
    for sha in dict.fromkeys(plan["source_sha"] for plan in scopes.values()):
        if _git(repo, "cat-file", "-e", sha + "^{commit}", check=False).returncode:
            _git(repo, "fetch", "--no-tags", "--no-recurse-submodules", "origin", sha)
        _git(repo, "cat-file", "-e", sha + "^{commit}")
    if _git(repo, "rev-parse", "--is-shallow-repository").stdout.strip() != "false":
        raise PagesVerificationError("model source history remains shallow")

    base_url = base_url.rstrip("/") + "/"
    with tempfile.TemporaryDirectory(prefix="cad-pages-source-") as tmp:
        source = Path(tmp) / "source"
        for scope, plan in scopes.items():
            sha = plan["source_sha"]
            print(f"Pages {scope}: model source {sha}; renderer {renderer_commit}", flush=True)
            _git(repo, "worktree", "add", "--detach", str(source), sha)
            try:
                build(source_root=source, renderer_root=repo,
                      build_scope=build_root / scope,
                      destination=destination if single_scope or scope == "main" else destination / scope,
                      base_url=base_url if scope == "main" else base_url + scope + "/",
                      source_ref=sha, source_repository=source_repository)
            finally:
                _git(repo, "worktree", "remove", "--force", str(source))

    if git_head(repo) != renderer_commit or git_head(build_root) != build_commit:
        raise PagesVerificationError("site inputs moved during assembly")
    print(f"Pages assembly: {len(scopes)} scopes, {perf_counter() - started:.2f} s", flush=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--build-root", type=Path, required=True)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--source-repository")
    parser.add_argument("--scope", choices=PUBLIC_SCOPES,
                        help="render one durable scope as a read-only preview")
    parser.add_argument("--expected-source-sha", help="exact source SHA for a single preview")
    args = parser.parse_args(argv)
    assemble(repo=args.repo, build_root=args.build_root, destination=args.destination,
             base_url=args.base_url, source_repository=args.source_repository,
             scope=args.scope, expected_source_sha=args.expected_source_sha)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
