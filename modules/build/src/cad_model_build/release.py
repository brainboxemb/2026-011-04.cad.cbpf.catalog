"""Assemble an explicit EXP model release from two immutable Git commits.

This module does not publish refs or execute model code.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tempfile

from .config import discover_models, load_project
from .plan import require_completed_build
from .publish import require_regular_tree


class ReleaseError(ValueError):
    """The requested release is incomplete or cannot be proved."""


def _git(repo: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout


def _path(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        raise ReleaseError(f"unsafe package path: {value!r}")
    path = PurePosixPath(value)
    if (path.is_absolute() or path.as_posix() != value or not path.parts
            or any(part in (".", "..") or part.casefold() == ".git"
                   for part in path.parts)):
        raise ReleaseError(f"unsafe package path: {value!r}")
    return path


class GitSnapshot:
    """Read tracked regular blobs only, independently of the current checkout."""

    def __init__(self, repo: Path, revision: str):
        if not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ReleaseError("an exact commit SHA is required")
        if _git(repo, "cat-file", "-t", revision).strip() != b"commit":
            raise ReleaseError("revision is not a commit")
        self.repo = repo
        self.revision = revision
        self.entries = {}
        for record in _git(repo, "ls-tree", "-r", "-z", revision).split(b"\0"):
            if not record:
                continue
            info, raw_path = record.split(b"\t", 1)
            mode, kind, oid = info.decode("ascii").split()
            path = _path(raw_path.decode("utf-8")).as_posix()
            self.entries[path] = (mode, kind, oid)

    def below(self, prefix: str) -> list[str]:
        prefix = _path(prefix).as_posix() + "/"
        return sorted(path for path in self.entries if path.startswith(prefix))

    def copy(self, path: str, target: Path) -> None:
        path = _path(path).as_posix()
        if path not in self.entries:
            raise ReleaseError(f"missing tracked file: {path}")
        mode, kind, oid = self.entries[path]
        if kind != "blob" or mode not in ("100644", "100755"):
            raise ReleaseError(f"not a regular Git file: {path}")
        data = _git(self.repo, "cat-file", "blob", oid)
        if data.startswith(b"version https://git-lfs.github.com/spec/v1\n"):
            raise ReleaseError(f"unresolved Git LFS pointer: {path}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(0o755 if mode == "100755" else 0o644)


def _source_inventory(snapshot: GitSnapshot, scratch: Path):
    # Discovery reads configs and checks variant entrypoint existence.
    # Materialize the exact tracked model tree, never the moving worktree.
    snapshot.copy("ci.yml", scratch / "ci.yml")
    project = load_project(scratch)
    for path in snapshot.below(project.models_root.as_posix()):
        snapshot.copy(path, scratch / path)
    return project, discover_models(scratch, project, include_disabled=True)


def _dependency_closure(owner_id, models):
    by_id = {model.id: model for model in models}
    if owner_id not in by_id:
        raise ReleaseError(f"unknown owner: {owner_id}")
    pending = [owner_id]
    seen = set()
    while pending:
        item = pending.pop()
        if item in seen:
            continue
        seen.add(item)
        pending.extend(by_id[item].dependencies)
    return [by_id[item] for item in sorted(seen)]


def _pins(project):
    forge = {"repository": project.forge.repository, "version": project.forge.version,
             "snapshot": project.forge.snapshot}
    solidcraft = {"image": project.solidcraft.image, "version": project.solidcraft.version}
    if project.solidcraft.allowed_paths:
        solidcraft["allowed_paths"] = list(project.solidcraft.allowed_paths)
    return {"forge": forge, "solidcraft": solidcraft}


def _load_evidence(build, project, owner, inventory, scratch, source_sha):
    scope = project.experimental_branch
    for name in ("build-plan.json", "host-performance.json"):
        build.copy(f"{scope}/{name}", scratch / name)
    plan = json.loads((scratch / "build-plan.json").read_text())
    report = json.loads((scratch / "host-performance.json").read_text())
    if (plan.get("schema") != 1 or plan.get("namespace") != scope
            or plan.get("source_ref") != scope or plan.get("source_sha") != source_sha
            or plan.get("verification") != "full"
            or plan.get("publication_previews") is False
            or any(plan.get(key) != value for key, value in _pins(project).items())):
        raise ReleaseError("EXP plan identity, verification or toolchain mismatch")
    expected = {variant.id: variant for variant in owner.variants
                if not variant.qualification_only}
    if len(expected) != len(owner.variants):
        raise ReleaseError("pilot requires the original completed plan for internal cases")
    rows = plan["models"]
    if not expected or len(rows) != len(expected) or {row["id"] for row in rows} != set(expected):
        raise ReleaseError("published rows do not exactly cover the requested owner")
    for row in rows:
        variant = expected[row["id"]]
        if (row.get("owner") != owner.id or row.get("verification") != "full"
                or row.get("qualification_only", False)
                or row.get("built_source_sha") != source_sha
                or row.get("built_toolchain") != _pins(project)
                or row.get("source") != (owner.root / variant.source).relative_to(
                    inventory).as_posix()
                or row.get("root") != owner.root.relative_to(inventory).as_posix()
                or row.get("dependencies") != list(owner.dependencies)
                or row.get("execution_dependencies") != list(
                    owner.dependencies if owner.execution_dependencies is None
                    else owner.execution_dependencies)
                or row.get("artifacts") != list(owner.artifacts)):
            raise ReleaseError(f"variant provenance mismatch: {row['id']}")
    # EXP publication adds built_toolchain and sorts rows. A single owner's
    # original full plan has the same ID order. Undo only that known change,
    # then require the original host report's digest; never rewrite the report.
    original = {**plan, "models": [
        {key: value for key, value in row.items() if key != "built_toolchain"}
        for row in sorted(rows, key=lambda row: row["id"])
    ]}
    try:
        require_completed_build(scratch, original)
    except ValueError as exc:
        raise ReleaseError("published EXP plan cannot be bound to completed build") from exc
    runtime = report.get("runtime_image")
    digest = runtime.get("id", "") if isinstance(runtime, dict) else ""
    if not isinstance(digest, str) or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        raise ReleaseError("missing observed runtime image digest")
    return plan, report


def _copy_sources(snapshot, project, models, inventory, target):
    paths = {"ci.yml"}
    for model in models:
        root = model.root.relative_to(inventory)
        paths.update(snapshot.below(root.as_posix()))
        for parent in root.parents:
            config = (parent / "ci.yml").as_posix()
            if config in snapshot.entries:
                paths.add(config)
    paths.update(snapshot.below((project.modules_root / "build").as_posix()))
    paths.update(path for path in snapshot.entries
                 if "/" not in path and re.match(r"(?i)^(license|copying|notice)([._-]|$)", path))
    if not snapshot.below((project.modules_root / "build").as_posix()):
        raise ReleaseError("missing pinned build module")
    # The first pilot has no external watched inputs. Do not silently drop one.
    for model in models:
        root = model.root.relative_to(inventory).as_posix()
        for pattern in model.watch:
            if pattern != f"{root}/**" and pattern not in paths:
                raise ReleaseError(f"unsupported external model input: {pattern}")
    for path in sorted(paths):
        snapshot.copy(path, target / path)


def _copy_artifacts(build, scope, rows, target):
    for row in rows:
        prefix = f"models/{row['id']}"
        required = {row["commands"], *[p for p in row["native"].values() if p]}
        required.update(item["path"] for item in row["snapshots"])
        for drawing in row["drawings"]:
            for key in ("path", "preview", "inspect"):
                path = drawing[key]
                required.add(f"{prefix}/{path}" if not path.startswith(prefix + "/") else path)
        required.update(f"{prefix}/{name}" for name in ("solidcraft.json", "model.sc", "model.step", "model.png"))
        if "stl" in row["artifacts"]:
            required.add(f"{prefix}/model.stl")
        paths = {path.removeprefix(scope + "/") for path in build.below(f"{scope}/{prefix}")}
        if not required <= paths:
            raise ReleaseError(f"missing build artifacts: {sorted(required - paths)}")
        for path in sorted(paths):
            build.copy(f"{scope}/{path}", target / path)
            if path in required and (target / path).stat().st_size == 0:
                raise ReleaseError(f"empty build artifact: {path}")


def _inventory(root: Path, *, include_manifest=True) -> dict:
    require_regular_tree(root)
    return {
        path.relative_to(root).as_posix(): {
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "bytes": path.stat().st_size,
            "executable": bool(path.stat().st_mode & 0o111),
        }
        for path in sorted(root.rglob("*")) if path.is_file()
        and (include_manifest or path != root / "manifest.json")
    }


def _write_package(source, build, owner_id, version, package, scratch):
    inventory = scratch / "inventory"
    project, models = _source_inventory(source, inventory)
    closure = _dependency_closure(owner_id, models)
    owner = next(model for model in closure if model.id == owner_id)
    if not owner.process or {model.id for model in models if model.process} != {owner_id}:
        raise ReleaseError("EXP must have exactly the requested active owner")
    if any((model.dependencies if model.execution_dependencies is None
            else model.execution_dependencies) for model in closure):
        raise ReleaseError("pilot does not support dependencies requiring generated build inputs")
    evidence = scratch / "evidence"
    plan, report = _load_evidence(build, project, owner, inventory, evidence, source.revision)
    _copy_sources(source, project, closure, inventory, package / "source")
    _copy_artifacts(build, project.experimental_branch, plan["models"], package / "build")
    shutil.copytree(evidence, package / "evidence")
    for name in ("verification-report.md", "performance.json", "native-batch-sessions.json"):
        path = f"{project.experimental_branch}/{name}"
        if path in build.entries:
            build.copy(path, package / "evidence" / name)
    (package / "README.md").write_text(
        f"# {owner_id} — {version}\n\nExperimental release, not a production approval.\n\n"
        "The source tree preserves model import paths and the exact build module. "
        "See manifest.json for the pinned CBPF commit and observed runtime image. "
        "External toolchain retrieval is required. Licensing must be reviewed before distribution.\n",
        encoding="utf-8",
    )
    manifest = {
        "schema": 1, "channel": "experimental", "owner": owner_id, "version": version,
        "source_commit": source.revision, "build_commit": build.revision,
        "source_owners": [model.id for model in closure],
        "public_variants": sorted(row["id"] for row in plan["models"]),
        "toolchain": _pins(project), "runtime_image": report["runtime_image"],
        "verification": "full", "completed_plan_sha256": report["plan_sha256"],
        "files": _inventory(package, include_manifest=False),
    }
    (package / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def assemble_release(*, repo: Path, source_sha: str, build_sha: str,
                     owner_id: str, version: str, output: Path) -> Path:
    """Stage an append-only experimental package outside the input repository."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", owner_id):
        raise ReleaseError("invalid owner ID")
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)-exp\.[1-9][0-9]*", version):
        raise ReleaseError("pilot requires an explicit experimental version")
    repo = repo.resolve()
    output = output.absolute()
    if output.resolve() != output or output == repo or output.is_relative_to(repo):
        raise ReleaseError("output must be a real directory outside the input checkout")
    source, build = GitSnapshot(repo, source_sha), GitSnapshot(repo, build_sha)
    parent = output / "models" / owner_id
    if parent.resolve() != parent or repo.is_relative_to(parent):
        raise ReleaseError("unsafe destination path")
    parent.mkdir(parents=True, exist_ok=True)
    target = parent / version
    # Serialize cooperating writers and move a complete sibling directory.
    lock = parent / f".{version}.lock"
    try:
        lock.mkdir()
    except FileExistsError as exc:
        raise ReleaseError("release assembly already in progress") from exc
    try:
        with tempfile.TemporaryDirectory(prefix=".release-", dir=parent) as tmp:
            work = Path(tmp)
            package = work / "package"
            package.mkdir()
            _write_package(source, build, owner_id, version, package, work / "scratch")
            if target.is_symlink():
                raise ReleaseError("unsafe existing release path")
            if target.exists():
                if _inventory(target) != _inventory(package):
                    raise ReleaseError("release version already exists with different content")
            else:
                package.rename(target)
    finally:
        lock.rmdir()
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--build-sha", required=True)
    parser.add_argument("--owner", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    print(assemble_release(repo=args.repo, source_sha=args.source_sha, build_sha=args.build_sha,
                           owner_id=args.owner, version=args.version, output=args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
