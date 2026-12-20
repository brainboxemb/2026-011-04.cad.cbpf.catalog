"""Render and package exactly one permanent website from its own source."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile

from .assemble import _git
from .build import build, build_checkout_commit, require_clean_input
from .history import git_head, restore_source_history
from .releases import read_release_index
from .scope_package import make_package
from .verify import PagesVerificationError, read_build_plan


def render_scope(*, repo: Path, build_root: Path, destination: Path,
                 scope: str, renderer: str, base_url: str,
                 source_repository: str | None = None) -> dict:
    """Create one static package, without reading unrelated CAD scopes."""
    if scope not in ("main", "dev", "exp") or not re.fullmatch(r"[0-9a-f]{40}", renderer):
        raise PagesVerificationError("invalid permanent renderer request")
    repo, build_root, destination = repo.resolve(), build_root.resolve(), destination.resolve()
    if git_head(repo) != renderer or not (build_root / ".git").exists() or build_root == repo:
        raise PagesVerificationError("renderer or separate build checkout differs")
    if (repo.is_relative_to(destination)
            or (destination.is_relative_to(repo) and not destination.is_relative_to(repo / "build"))
            or destination.is_relative_to(build_root) or build_root.is_relative_to(destination)):
        raise PagesVerificationError("package destination overlaps an input directory")
    if destination.exists():
        raise PagesVerificationError("package destination must be new")
    require_clean_input(repo, renderer, "ci.yml", "site", "modules/pages")
    build_sha = git_head(build_root)
    build_scope = build_root / scope
    if build_scope.is_symlink() or build_checkout_commit(build_scope) != build_sha:
        raise PagesVerificationError("generated scope is not a clean tracked checkout")
    plan = read_build_plan(build_scope)
    source = plan.get("source_sha")
    if (plan["namespace"] != scope or plan.get("source_ref") != scope
            or not isinstance(source, str) or not re.fullmatch(r"[0-9a-f]{40}", source)):
        raise PagesVerificationError("generated source identity differs from requested scope")
    restore_source_history(repo, renderer)
    if _git(repo, "cat-file", "-e", source + "^{commit}", check=False).returncode:
        _git(repo, "fetch", "--no-tags", "origin", source)
    if _git(repo, "merge-base", "--is-ancestor", source, renderer, check=False).returncode:
        raise PagesVerificationError("CAD source is not an ancestor of the renderer")
    plan_path = build_scope / "build-plan.json"
    plan_hash = hashlib.sha256(plan_path.read_bytes()).hexdigest()
    release_index = read_release_index(repo, source_repository)
    base_url = base_url.rstrip("/") + "/"
    if scope != "main":
        base_url += scope + "/"
    site = destination / "site"
    destination.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix="pages-lane-source-") as tmp:
        checkout = Path(tmp) / "source"
        _git(repo, "worktree", "add", "--detach", str(checkout), source)
        try:
            build(source_root=checkout, renderer_root=repo,
                  build_scope=build_scope, destination=site,
                  base_url=base_url, source_ref=source,
                  source_repository=source_repository, release_index=release_index)
        finally:
            _git(repo, "worktree", "remove", "--force", str(checkout))
    require_clean_input(repo, renderer, "ci.yml", "site", "modules/pages")
    if (build_checkout_commit(build_scope) != build_sha
            or hashlib.sha256(plan_path.read_bytes()).hexdigest() != plan_hash):
        raise PagesVerificationError("package inputs moved during rendering")
    identity = {"scope": scope, "review": None, "source": source, "renderer": renderer,
                "build": build_sha, "plan_sha256": plan_hash}
    evidence = json.loads((site / "pages-build.json").read_text(encoding="utf-8"))
    for key, wanted in {
            "namespace": scope, "source_commit": source, "renderer_commit": renderer,
            "build_commit": build_sha, "plan_source_sha": source, "plan_sha256": plan_hash,
            "release_commit": release_index["commit"]}.items():
        if evidence.get(key) != wanted:
            raise PagesVerificationError(f"rendered evidence differs: {key}")
    manifest = make_package(site, identity)
    (destination / "manifest.json").write_text(json.dumps(
        manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{scope}: renderer {renderer}; CAD source {source}; "
          f"{len(manifest['files'])} static files", flush=True)
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--build-root", type=Path, required=True)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--scope", choices=("main", "dev", "exp"), required=True)
    parser.add_argument("--renderer", required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--source-repository")
    args = parser.parse_args(argv)
    render_scope(repo=args.repo, build_root=args.build_root, destination=args.destination,
                 scope=args.scope, renderer=args.renderer, base_url=args.base_url,
                 source_repository=args.source_repository)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
