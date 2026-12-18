"""Package exact tracked source and CAD files after release evidence validation.

This module does not publish refs or execute model code.
"""
from __future__ import annotations

import hashlib
import fnmatch
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile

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
            or any(ord(char) < 32 for char in value)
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


def dependency_closure(owner_id, models):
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


def source_paths(snapshot, project, models, repo):
    """Select all files owned by the requested models and their declared dependencies."""
    paths = {"ci.yml"}
    for model in models:
        root = model.root.relative_to(repo)
        paths.update(snapshot.below(root.as_posix()))
        for parent in root.parents:
            config = (parent / "ci.yml").as_posix()
            if config in snapshot.entries:
                paths.add(config)
    build_module = snapshot.below((project.modules_root / "build").as_posix())
    if not build_module:
        raise ReleaseError("missing pinned build module")
    paths.update(build_module)
    paths.update(path for path in snapshot.entries
                 if "/" not in path and re.match(r"(?i)^(license|copying|notice)([._-]|$)", path))
    for model in models:
        for pattern in model.watch:
            _path(pattern)
            matched = {path for path in snapshot.entries
                       if fnmatch.fnmatchcase(path, pattern)}
            if not matched or not matched <= paths:
                raise ReleaseError(f"unpackaged watched model input: {pattern}")
    return sorted(paths)


def _copy_sources(snapshot, project, models, repo, target):
    for path in source_paths(snapshot, project, models, repo):
        snapshot.copy(path, target / path)


def _copy_artifacts(build, namespace, rows, target):
    """Copy all public files for each selected variant, never internal CAD cases."""
    for row in rows:
        if row.get("qualification_only", False):
            raise ReleaseError("internal qualification case is not a public artifact")
        prefix = f"models/{row['id']}"
        required = {row["commands"], *[p for p in row["native"].values() if p]}
        required.update(item["path"] for item in row["snapshots"])
        for drawing in row["drawings"]:
            required.update(drawing[key] for key in ("path", "preview", "inspect"))
        required.update(f"{prefix}/{name}" for name in
                        ("solidcraft.json", "model.sc", "model.step", "model.png"))
        if "stl" in row["artifacts"]:
            required.add(f"{prefix}/model.stl")
        paths = {path.removeprefix(namespace + "/")
                 for path in build.below(f"{namespace}/{prefix}")}
        if not required <= paths:
            raise ReleaseError(f"missing build artifacts: {sorted(required - paths)}")
        for path in sorted(paths):
            build.copy(f"{namespace}/{path}", target / path)
            if path in required and (target / path).stat().st_size == 0:
                raise ReleaseError(f"empty build artifact: {path}")


def file_inventory(root: Path, *, include_manifest=True) -> dict:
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


def validate_release_selection(manifest: dict) -> None:
    """Check new target/family identity fields while preserving historical manifests."""
    scope = manifest.get("release_scope")
    if scope is None:
        return
    release_id = manifest.get("owner")
    source_owner = manifest.get("source_owner")
    public = manifest.get("public_variants")
    components = manifest.get("component_variants")
    owners = manifest.get("source_owners")
    if (scope not in ("target", "family")
            or not isinstance(source_owner, str)
            or not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", source_owner)
            or not isinstance(owners, list) or source_owner not in owners
            or not isinstance(public, list) or not public
            or not isinstance(components, list)
            or any(not isinstance(item, str) for item in public + components)
            or len(set(public + components)) != len(public + components)):
        raise ReleaseError("invalid release selection manifest")
    if scope == "target":
        if manifest.get("release_target") != release_id or public != [release_id]:
            raise ReleaseError("target release must identify exactly one public target")
    elif source_owner != release_id or "release_target" in manifest:
        raise ReleaseError("family release must identify its source owner")


def verify_package_files(package: Path, source: GitSnapshot, build: GitSnapshot,
                         namespace: str) -> dict:
    """Compare every copied file with its original Git blob and manifest hash."""
    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
    actual = file_inventory(package, include_manifest=False)
    if (manifest.get("schema") != 1
            or manifest.get("source_commit") != source.revision
            or manifest.get("build_commit") != build.revision
            or manifest.get("files") != actual):
        raise ReleaseError("release manifest differs from package inventory")
    validate_release_selection(manifest)
    if manifest.get("licensing") != package_license_policy(package):
        raise ReleaseError("release license metadata differs from source policy")
    counts = {"source": 0, "build": 0, "evidence": 0}
    for path in actual:
        if path == "README.md":
            continue
        section, separator, relative = path.partition("/")
        if not separator or section not in counts:
            raise ReleaseError(f"unrecognized release file: {path}")
        snapshot = source if section == "source" else build
        original = relative if section == "source" else f"{namespace}/{relative}"
        file = package / path
        oid = _git(snapshot.repo, "hash-object", "--no-filters", str(file)).decode().strip()
        mode = "100755" if actual[path]["executable"] else "100644"
        if snapshot.entries.get(original) != (mode, "blob", oid):
            raise ReleaseError(f"release file differs from original Git blob: {path}")
        counts[section] += 1
    return counts


def require_version(version: str, channel: str) -> None:
    numeric = r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    pattern = {"experimental": numeric + r"-exp\.[1-9][0-9]*",
               "stable": numeric}.get(channel)
    if pattern is None or not re.fullmatch(pattern, version):
        raise ReleaseError(f"invalid {channel} release version")


def stage_package(*, repo: Path, output: Path, owner_id: str, version: str,
                  writer, channel: str = "experimental") -> Path:
    """Atomically stage a complete release package; never write a Git ref."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", owner_id):
        raise ReleaseError("invalid owner ID")
    require_version(version, channel)
    repo = repo.resolve()
    output = output.absolute()
    if output.resolve() != output or output == repo or output.is_relative_to(repo):
        raise ReleaseError("output must be a real directory outside the input checkout")
    parent = output / "models" / owner_id
    if parent.resolve() != parent or repo.is_relative_to(parent):
        raise ReleaseError("unsafe destination path")
    parent.mkdir(parents=True, exist_ok=True)
    target = parent / version
    lock = parent / f".{version}.lock"
    try:
        lock.mkdir()
    except FileExistsError as exc:
        raise ReleaseError("release assembly already in progress") from exc
    try:
        with tempfile.TemporaryDirectory(prefix=".release-", dir=parent) as tmp:
            package = Path(tmp) / "package"
            package.mkdir()
            writer(package)
            if target.is_symlink():
                raise ReleaseError("unsafe existing release path")
            if target.exists():
                if file_inventory(target) != file_inventory(package):
                    raise ReleaseError("release version already exists with different content")
            else:
                package.rename(target)
    finally:
        lock.rmdir()
    return target


def package_license_policy(package: Path) -> dict | None:
    """Read the scoped source policy already copied into this package."""
    policy = package / "source/LICENSE.policy.json"
    if not policy.is_file():
        return None
    data = json.loads(policy.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("schema") != 1
            or data.get("notice") != "LICENSE.md"
            or not (package / "source/LICENSE.md").is_file()
            or not isinstance(data.get("designs"), dict)
            or not isinstance(data.get("software"), dict)
            or not isinstance(data.get("exceptions"), str)
            or not data["exceptions"]):
        raise ReleaseError("invalid or incomplete source license policy")
    for key, spdx, url in (
        ("designs", "CC-BY-NC-SA-4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/"),
        ("software", "MIT", "https://opensource.org/license/mit"),
    ):
        item = data[key]
        if (item.get("spdx") != spdx or item.get("url") != url
                or not isinstance(item.get("scope"), str) or not item["scope"]):
            raise ReleaseError("invalid scoped license terms")
    if (not isinstance(data["designs"].get("attribution"), str)
            or not data["designs"]["attribution"]):
        raise ReleaseError("invalid or incomplete source license policy")
    return data


def write_package(*, package, source, build, source_repo, project, models, owner_id,
                  version, public_rows, evidence_paths, metadata, channel="experimental"):
    """Write a package from already-validated immutable release evidence."""
    require_version(version, channel)
    namespace = project.stable_branch
    _copy_sources(source, project, models, source_repo, package / "source")
    _copy_artifacts(build, namespace, public_rows, package / "build")
    for path in sorted(evidence_paths):
        build.copy(f"{namespace}/{path}", package / "evidence" / path)
    label = ("Experimental release candidate, not a production approval."
             if channel == "experimental" else "Stable model release package.")
    rights = ("Licensing is not yet approved." if channel == "experimental"
              else "The package generator does not grant redistribution rights.")
    licensing = package_license_policy(package)
    if licensing is not None:
        rights = ("See source/LICENSE.md and source/LICENSE.policy.json for the scoped "
                  "design and software license terms. Third-party rights remain unchanged.")
    target = metadata.get("release_scope") == "target"
    primary = {row["id"] for row in public_rows
               if (row["id"] == owner_id if target else row["owner"] == owner_id)}
    selection_text = (
        "This release contains one selected public CAD target. Other source files "
        "and generated execution inputs are included only for reproduction. "
        if target else
        "This family package includes its public CAD outputs and component exports. "
        "The included parts are not separately versioned by this package. "
        if metadata.get("release_scope") == "family" else
        "Build files are the original public CAD outputs, including component exports. "
    )
    (package / "README.md").write_text(
        f"# {owner_id} — {version}\n\n{label}\n\n"
        "The source tree contains the source owner and all declared component owners. "
        + selection_text +
        "Internal qualification cases are evidence only. "
        "See manifest.json for toolchain, source and verification identities. "
        f"External pinned tools must be retrieved separately. {rights}\n",
        encoding="utf-8",
    )
    manifest = {
        "schema": 1, "channel": channel, "owner": owner_id, "version": version,
        "source_commit": source.revision, "build_commit": build.revision,
        "source_owners": sorted(model.id for model in models),
        "public_variants": sorted(primary),
        "component_variants": sorted(row["id"] for row in public_rows if row["id"] not in primary),
        "files": file_inventory(package, include_manifest=False),
        **metadata,
    }
    if licensing is not None:
        manifest["licensing"] = licensing
    (package / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return verify_package_files(package, source, build, namespace)
