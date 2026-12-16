"""Build and verify one Hugo Pages scope from a source checkout."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib
from time import perf_counter

from .history import build_manifest, git_head
from .license_policy import read_license_policy
from .verify import PagesVerificationError, read_build_plan, verify


_HEXTRA = "github.com/imfing/hextra@v0.13.0"


def require_clean_input(repo: Path, expected_sha: str, *paths: str) -> None:
    """Refuse to label changed source files as an immutable Git revision."""
    if git_head(repo) != expected_sha:
        raise PagesVerificationError("source checkout moved during Pages generation")
    status = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", *paths],
        cwd=repo, check=True, capture_output=True, text=True,
    )
    if status.stdout.strip():
        raise PagesVerificationError(f"Pages input is not clean: {repo}: {status.stdout.strip()}")


def build_checkout_commit(build_scope: Path) -> str | None:
    """Identify a separate generated Git checkout, not uncommitted local output."""
    root = build_scope.parent
    if not (root / ".git").exists():
        return None
    status = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", build_scope.name],
        cwd=root, check=True, capture_output=True, text=True,
    )
    if status.stdout.strip():
        raise PagesVerificationError("generated build checkout is not clean")
    return git_head(root)


def _build_inputs(build_scope: Path, plan: dict) -> list[str]:
    """List only the existing plan and command JSON files needed by Hugo."""
    paths = ["build-plan.json"]
    for row in plan["models"]:
        variant, command = row.get("id"), row.get("commands")
        if (plan.get("namespace") == "test" and row.get("review", {}).get("preview") == "unavailable"
                and command is None):
            continue
        if (not isinstance(variant, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", variant)
                or command != f"models/{variant}/solidcraft.json"):
            raise PagesVerificationError("invalid Pages command path")
        paths.append(command)
    if len(set(paths)) != len(paths):
        raise PagesVerificationError("duplicate Pages input path")
    for path in paths:
        source = build_scope / path
        if not source.is_file() or source.resolve() != source:
            raise PagesVerificationError(f"missing or external Pages input: {source}")
    return paths


def _hugo_config(*, temporary: Path, site_root: Path, source_root: Path,
                 build_scope: Path, paths: list[str], manifest: dict,
                 release_index: dict | None = None) -> Path:
    """Use Hugo's project mounts to read the selected inputs in place."""
    config = temporary / "config"
    shutil.copytree(site_root / "config", config)
    module_file = config / "_default/module.toml"
    module = tomllib.loads(module_file.read_text(encoding="utf-8"))
    module_file.unlink()
    history = temporary / "history"
    history.mkdir()
    (history / "model_history.json").write_text(json.dumps(manifest), encoding="utf-8")
    (history / "release_index.json").write_text(json.dumps(release_index or {"commit": None, "owners": {}}), encoding="utf-8")
    policy = read_license_policy(source_root, git_head(source_root))
    (history / "license_policy.json").write_text(json.dumps(policy), encoding="utf-8")
    mounts = module["mounts"]
    model_mounts = [mount for mount in mounts if mount["target"] == "assets/cad-source"]
    if len(model_mounts) != 1:
        raise PagesVerificationError("site requires exactly one model resource mount")
    model_mounts[0]["source"] = str(source_root / "models")
    mounts.insert(0, {"source": str(history), "target": "data/cad",
                      "files": ["model_history.json", "release_index.json", "license_policy.json"]})
    mounts.append({"source": str(build_scope), "target": "assets/build", "files": paths})
    module_file.with_suffix(".json").write_text(json.dumps(module), encoding="utf-8")
    return config


def build(
    *,
    source_root: Path,
    build_scope: Path,
    destination: Path,
    base_url: str,
    source_ref: str,
    source_repository: str | None = None,
    renderer_root: Path | None = None,
    release_index: dict | None = None,
    review_package: bool = False,
) -> None:
    started = perf_counter()
    source_root = source_root.resolve()
    renderer_root = renderer_root.resolve() if renderer_root is not None else source_root
    build_scope = build_scope.resolve()
    plan = read_build_plan(build_scope)
    build_namespace = plan["namespace"]
    if review_package and build_namespace != "test":
        raise PagesVerificationError("local review assets require TEST output")
    if build_scope.name != build_namespace:
        raise PagesVerificationError("build scope directory does not match its plan")
    source_commit = git_head(source_root)
    if re.fullmatch(r"[0-9a-f]{40}", source_ref) and source_ref != source_commit:
        raise PagesVerificationError("Pages source ref does not match the checkout")
    if build_namespace == "exp":
        if plan.get("source_ref") != "exp" or plan.get("source_sha") != source_commit:
            raise PagesVerificationError("EXP Pages require the exact experimental build source")
        if source_ref not in ("exp", plan["source_sha"]):
            raise PagesVerificationError("EXP Pages source link does not match the experimental build")
    build_commit = (build_checkout_commit(build_scope)
                    if build_scope.parent != source_root else None)
    destination = destination.resolve()

    site_root = renderer_root / "site"
    renderer_commit = source_commit if renderer_root == source_root else git_head(renderer_root)
    if not site_root.is_dir():
        raise PagesVerificationError(f"missing site root: {site_root}")
    protected = [build_scope]
    if build_commit is not None:
        protected.append(build_scope.parent)
    if (any(root.is_relative_to(destination)
            or (destination.is_relative_to(root) and not destination.is_relative_to(root / "build"))
            for root in (source_root, renderer_root))
            or any(path.is_relative_to(destination) or destination.is_relative_to(path)
                   for path in protected)):
        raise PagesVerificationError("Pages destination overlaps an input directory")

    require_clean_input(source_root, source_commit, "models")
    require_clean_input(renderer_root, renderer_commit, "site")
    paths = _build_inputs(build_scope, plan)
    manifest = build_manifest(source_root, source_commit=source_commit)
    print(f"Pages input: {len(paths)} JSON files mounted directly", flush=True)

    if destination.exists():
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)

    env = dict(os.environ)
    env["HUGO_BASEURL"] = base_url
    env["HUGO_PARAMS_SOURCEREF"] = source_commit
    env["HUGO_PARAMS_BUILDSCOPE"] = build_namespace
    env["HUGO_PARAMS_BUILDREF"] = "review-package" if review_package else build_commit or "build"
    env.pop("HUGO_PARAMS_REVIEWASSETS", None)
    review_assets = base_url.rstrip("/") + "/cad/" if review_package else None
    if review_assets:
        env["HUGO_PARAMS_REVIEWASSETS"] = review_assets
    if source_repository:
        env["HUGO_PARAMS_CADSOURCEREPOSITORY"] = source_repository

    with tempfile.TemporaryDirectory(prefix="cad-pages-config-") as tmp:
        config = _hugo_config(temporary=Path(tmp), site_root=site_root,
                              source_root=source_root, build_scope=build_scope,
                              paths=paths, manifest=manifest, release_index=release_index)
        graph = subprocess.run(
            ["hugo", "mod", "graph", "--configDir", str(config)],
            cwd=site_root, env=env, check=True, capture_output=True, text=True,
        )
        if _HEXTRA not in graph.stdout:
            raise PagesVerificationError(f"site does not resolve accepted Hextra version {_HEXTRA}")
        subprocess.run(
            ["hugo", "--configDir", str(config), "--noBuildLock", "--minify", "--printPathWarnings",
             "--destination", str(destination)],
            cwd=site_root, env=env, check=True,
        )

    verify(
        repo=source_root,
        site=destination,
        build_scope=build_scope,
        source_repository=source_repository,
        build_ref="review-package" if review_package else build_commit or "build",
        review_assets=review_assets,
        source_commit=source_commit,
        renderer_root=renderer_root,
    )
    require_clean_input(source_root, source_commit, "models")
    require_clean_input(renderer_root, renderer_commit, "site")
    if build_commit is not None and build_checkout_commit(build_scope) != build_commit:
        raise PagesVerificationError("generated build checkout moved during rendering")
    evidence = {
        "schema": 1,
        "namespace": build_namespace,
        "source_commit": source_commit,
        "renderer_commit": renderer_commit,
        "build_commit": build_commit,
        "plan_source_sha": plan.get("source_sha"),
        "release_commit": (release_index or {}).get("commit"),
        "plan_sha256": hashlib.sha256((build_scope / "build-plan.json").read_bytes()).hexdigest(),
    }
    (destination / "pages-build.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(f"Pages total: {perf_counter() - started:.2f} s", flush=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--build-scope", type=Path, required=True)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--source-ref", required=True)
    parser.add_argument("--source-repository")
    parser.add_argument("--renderer-root", type=Path,
                        help="repository containing the site templates (default: source root)")
    args = parser.parse_args(argv)

    build(
        source_root=args.source_root,
        build_scope=args.build_scope,
        destination=args.destination,
        base_url=args.base_url,
        source_ref=args.source_ref,
        source_repository=args.source_repository,
        renderer_root=args.renderer_root,
    )
    print(f"Built verified Pages scope: {args.destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
