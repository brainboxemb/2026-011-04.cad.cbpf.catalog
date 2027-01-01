"""Load root toolchain pins and model-local build configuration."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import math
from typing import Any

import yaml


class BuildConfigError(ValueError):
    """Build configuration is missing or invalid."""


_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
_REPOSITORY = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
_PNG = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*\.png$")
_SUPPORTED_ARTIFACTS = frozenset({"stl"})
_ARTIFACT_QUALITY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
_CAMERA_KEYS = frozenset({"target", "yaw", "pitch", "distance", "fov"})
_DEFAULT_MODEL_PRIORITY = 1000


@dataclass(frozen=True)
class ForgePin:
    repository: str
    version: str
    snapshot: str | None = None


@dataclass(frozen=True)
class SolidCraftPin:
    image: str
    version: str
    allowed_paths: tuple[str, ...] = ()


@dataclass(frozen=True)
class SnapshotSpec:
    name: str
    camera: dict[str, object] | None = None
    exploded_view: str | None = None
    configuration: str | None = None


@dataclass(frozen=True)
class ModelVariant:
    id: str
    source: Path
    snapshot_camera: dict[str, object] | None = None
    qualification_only: bool = False
    artifacts: tuple[str, ...] | None = None
    stl_quality: str | None = None
    stl_chord_mm: float | None = None
    snapshots: tuple[SnapshotSpec, ...] | None = None


@dataclass(frozen=True)
class ModelConfig:
    id: str
    root: Path
    variants: tuple[ModelVariant, ...]
    artifacts: tuple[str, ...]
    snapshots: tuple[SnapshotSpec, ...]
    stl_quality: str | None = None
    stl_chord_mm: float | None = None
    snapshot_camera: dict[str, object] | None = None
    priority: int = _DEFAULT_MODEL_PRIORITY
    dependencies: tuple[str, ...] = ()
    process: bool = True
    execution_dependencies: tuple[str, ...] | None = None
    verification: dict[str, tuple[str, ...]] | None = None
    watch: tuple[str, ...] = ()


@dataclass(frozen=True)
class ProjectConfig:
    stable_branch: str
    development_branch: str
    build_branch: str
    forge: ForgePin
    solidcraft: SolidCraftPin
    models_root: Path
    output_root: Path
    native_workers: int = 1
    import_paths: tuple[str, ...] = ()
    experimental_branch: str = "exp"
    modules_root: Path = Path("modules")


def _mapping(path: Path) -> dict[str, Any]:
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise BuildConfigError(f"missing config: {path}") from exc
    except yaml.YAMLError as exc:
        raise BuildConfigError(f"invalid YAML: {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise BuildConfigError(f"config must be a mapping: {path}")
    return value


def _relative(value: object, field: str, path: Path) -> Path:
    if not isinstance(value, str) or not value:
        raise BuildConfigError(f"{field} must be a non-empty string: {path}")
    result = Path(value)
    if result.is_absolute() or ".." in result.parts:
        raise BuildConfigError(f"{field} must remain inside the repository: {path}")
    return result


def _camera(value: object, field: str, path: Path) -> dict[str, object] | None:
    if value is None:
        return None
    if not isinstance(value, dict) or set(value) - _CAMERA_KEYS:
        raise BuildConfigError(f"{field} has invalid camera fields: {path}")
    target = value.get("target")
    if target is not None:
        if (
            not isinstance(target, list)
            or len(target) != 3
            or any(type(item) not in (int, float) for item in target)
        ):
            raise BuildConfigError(f"{field}.target must contain three numbers: {path}")
    for key in ("yaw", "pitch", "distance", "fov"):
        item = value.get(key)
        if item is not None and type(item) not in (int, float):
            raise BuildConfigError(f"{field}.{key} must be numeric: {path}")
    return dict(value)


def _primary_snapshot_camera(
    data: dict[str, Any],
    path: Path,
) -> dict[str, object] | None:
    raw = data.get("snapshot")
    if raw is None:
        return None
    if not isinstance(raw, dict) or set(raw) != {"camera"}:
        raise BuildConfigError(
            f"snapshot must contain only camera: {path}"
        )
    return _camera(raw.get("camera"), "snapshot.camera", path)


def _snapshots(data: dict[str, Any], path: Path) -> tuple[SnapshotSpec, ...]:
    raw = data.get("snapshots", [])
    if raw is None:
        raw = []
    if not isinstance(raw, list):
        raise BuildConfigError(f"snapshots must be a list: {path}")

    result: list[SnapshotSpec] = []
    names: set[str] = set()
    for index, item in enumerate(raw):
        if (
            not isinstance(item, dict)
            or set(item) - {"name", "camera", "exploded_view", "configuration"}
        ):
            raise BuildConfigError(f"snapshots[{index}] is invalid: {path}")
        name = item.get("name")
        if not isinstance(name, str) or not _PNG.fullmatch(name):
            raise BuildConfigError(f"invalid snapshot name {name!r}: {path}")
        if name == "model.png" or name in names:
            raise BuildConfigError(f"duplicate/reserved snapshot name {name!r}: {path}")
        names.add(name)
        exploded_view = item.get("exploded_view")
        if exploded_view is not None:
            if not isinstance(exploded_view, str) or not exploded_view.strip():
                raise BuildConfigError(
                    f"snapshots[{index}].exploded_view must be non-empty text: {path}"
                )
            exploded_view = exploded_view.strip()
        configuration = item.get("configuration")
        if configuration is not None:
            if not isinstance(configuration, str) or not configuration.strip():
                raise BuildConfigError(f"snapshots[{index}].configuration must be non-empty text: {path}")
            if exploded_view is not None:
                raise BuildConfigError(f"snapshots[{index}] cannot select both configuration and exploded_view: {path}")
            configuration = configuration.strip()
        result.append(
            SnapshotSpec(
                name=name,
                camera=_camera(
                    item.get("camera"),
                    f"snapshots[{index}].camera",
                    path,
                ),
                exploded_view=exploded_view,
                configuration=configuration,
            )
        )
    return tuple(result)


def _artifacts(
    data: dict[str, Any],
    path: Path,
) -> tuple[tuple[str, ...], str | None, float | None]:
    raw = data.get("artifacts", [])
    if raw is None:
        raw = []

    # Backward-compatible shorthand:
    #
    #   artifacts: [stl]
    #
    # means "request STL with the adapter/runtime default quality".
    if isinstance(raw, list):
        if (
            any(not isinstance(item, str) or not item for item in raw)
            or len(set(raw)) != len(raw)
        ):
            raise BuildConfigError(
                f"artifacts must be a unique string list or mapping: {path}"
            )
        unsupported = sorted(set(raw) - _SUPPORTED_ARTIFACTS)
        if unsupported:
            raise BuildConfigError(
                f"unsupported artifact(s) {', '.join(unsupported)}: {path}"
            )
        return tuple(raw), None, None

    # Extended, still tool-independent artifact intent:
    #
    #   artifacts:
    #     stl:
    #       quality: fine
    #
    # The SolidCraft adapter translates the generic quality hint to its native
    # CLI option. Model presentation metadata remains unaware of that mapping.
    if not isinstance(raw, dict):
        raise BuildConfigError(
            f"artifacts must be a unique string list or mapping: {path}"
        )

    unsupported = sorted(set(raw) - _SUPPORTED_ARTIFACTS)
    if unsupported:
        raise BuildConfigError(
            f"unsupported artifact(s) {', '.join(unsupported)}: {path}"
        )

    stl_quality = None
    stl_chord_mm = None
    if "stl" in raw:
        options = raw["stl"]
        if options is None:
            options = {}
        if (
            not isinstance(options, dict)
            or set(options) - {"quality", "chord_mm"}
        ):
            raise BuildConfigError(
                f"artifacts.stl may contain only quality or chord_mm: {path}"
            )
        quality = options.get("quality")
        if quality is not None:
            if (
                not isinstance(quality, str)
                or not _ARTIFACT_QUALITY.fullmatch(quality)
            ):
                raise BuildConfigError(
                    f"artifacts.stl.quality must be a non-empty quality name: {path}"
                )
            stl_quality = quality
        chord = options.get("chord_mm")
        if chord is not None:
            if type(chord) not in (int, float) or not math.isfinite(chord) or chord <= 0:
                raise BuildConfigError(f"artifacts.stl.chord_mm must be finite and positive: {path}")
            if stl_quality is not None:
                raise BuildConfigError(f"artifacts.stl.quality and chord_mm are mutually exclusive: {path}")
            stl_chord_mm = float(chord)

    return tuple(raw), stl_quality, stl_chord_mm


def _dependencies(
    data: dict[str, Any],
    *,
    owner_id: str,
    path: Path,
    field: str = "dependencies",
) -> tuple[str, ...]:
    raw = data.get(field, [])
    if not isinstance(raw, list):
        raise BuildConfigError(f"dependencies must be a list: {path}")
    if not all(isinstance(item, str) and _ID.fullmatch(item) for item in raw):
        raise BuildConfigError(f"dependencies contains an invalid id: {path}")
    if len(set(raw)) != len(raw):
        raise BuildConfigError(f"dependencies must be unique: {path}")
    if owner_id in raw:
        raise BuildConfigError(f"model cannot depend on itself: {path}")
    return tuple(raw)


def _validate_dependencies(models: list[ModelConfig]) -> None:
    by_id = {model.id: model for model in models}
    for model in models:
        if model.execution_dependencies is not None and not set(model.execution_dependencies) <= set(model.dependencies):
            raise BuildConfigError(f"execution_dependencies must be a subset of dependencies: {model.root / 'ci.yml'}")
        unknown = [item for item in model.dependencies if item not in by_id]
        if unknown:
            raise BuildConfigError(
                f"unknown model dependency {unknown[0]!r}: {model.root / 'ci.yml'}"
            )

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(model_id: str, trail: tuple[str, ...]) -> None:
        if model_id in visited:
            return
        if model_id in visiting:
            cycle = " -> ".join((*trail, model_id))
            raise BuildConfigError(f"cyclic model dependency: {cycle}")
        visiting.add(model_id)
        model = by_id[model_id]
        for dependency in model.dependencies:
            visit(dependency, (*trail, model_id))
        visiting.remove(model_id)
        visited.add(model_id)

    for model in models:
        visit(model.id, ())


def _source_variant(
    *,
    owner_id: str,
    model_root: Path,
    data: dict[str, Any],
    path: Path,
) -> tuple[ModelVariant, ...]:
    source = _relative(data.get("source"), "source", path)
    if not (model_root / source).is_file():
        raise BuildConfigError(f"model source does not exist: {model_root / source}")
    return (ModelVariant(owner_id, source),)


def _variant_list(
    *,
    model_root: Path,
    data: dict[str, Any],
    path: Path,
    field: str = "variants",
) -> tuple[ModelVariant, ...]:
    raw = data.get(field)
    if not isinstance(raw, list) or not raw:
        raise BuildConfigError(f"{field} must be a non-empty list: {path}")

    result: list[ModelVariant] = []
    local_ids: set[str] = set()
    for index, item in enumerate(raw):
        if (not isinstance(item, dict) or not {"id", "source"} <= set(item)
                or set(item) - {"id", "source", "snapshot", "snapshots", "artifacts"}):
            raise BuildConfigError(
                f"{field}[{index}] must contain id and source, optionally snapshot, snapshots and artifacts: {path}"
            )
        variant_id = item.get("id")
        if not isinstance(variant_id, str) or not _ID.fullmatch(variant_id):
            raise BuildConfigError(f"invalid variant id: {path}")
        if variant_id in local_ids:
            raise BuildConfigError(f"duplicate variant id {variant_id!r}: {path}")
        local_ids.add(variant_id)

        source = _relative(item.get("source"), f"{field}[{index}].source", path)
        if not (model_root / source).is_file():
            raise BuildConfigError(
                f"variant source does not exist: {model_root / source}"
            )
        artifacts, quality, chord = _artifacts(item, path) if "artifacts" in item else (None, None, None)
        result.append(ModelVariant(
            variant_id, source, _primary_snapshot_camera(item, path),
            qualification_only=field == "qualifications",
            artifacts=artifacts, stl_quality=quality, stl_chord_mm=chord,
            snapshots=_snapshots(item, path) if "snapshots" in item else None,
        ))

    return tuple(result)


def _variants(
    *,
    owner_id: str,
    model_root: Path,
    data: dict[str, Any],
    path: Path,
) -> tuple[ModelVariant, ...]:
    has_source = "source" in data
    has_variants = "variants" in data
    if has_source == has_variants:
        raise BuildConfigError(
            f"exactly one of source or variants is required: {path}"
        )
    if has_source:
        variants = _source_variant(
            owner_id=owner_id,
            model_root=model_root,
            data=data,
            path=path,
        )
    else:
        variants = _variant_list(model_root=model_root, data=data, path=path)
    if "qualifications" in data:
        variants += _variant_list(model_root=model_root, data=data, path=path,
                                  field="qualifications")
    return variants


def load_project(repo: Path) -> ProjectConfig:
    path = repo / "ci.yml"
    data = _mapping(path)
    if data.get("schema") != 1:
        raise BuildConfigError(f"unsupported schema: {path}")

    branches = data.get("branches")
    dependencies = data.get("dependencies")
    generated = data.get("generated")
    roots = data.get("roots")
    if not all(
        isinstance(value, dict)
        for value in (branches, generated, dependencies, roots)
    ):
        raise BuildConfigError(
            f"branches, generated, dependencies and roots must be mappings: {path}"
        )

    stable = branches.get("stable")
    development = branches.get("development")
    experimental = branches.get("experimental", "exp")
    if not all(
        isinstance(value, str)
        for value in (stable, development, experimental)
    ):
        raise BuildConfigError(f"branch names must be strings: {path}")
    if (not all(_ID.fullmatch(value) for value in (stable, development, experimental))
            or len({stable, development, experimental, "test"}) != 4):
        raise BuildConfigError(f"branch names must be distinct valid output scopes: {path}")
    build_branch = generated.get("build_branch")
    if (not isinstance(build_branch, str) or not _ID.fullmatch(build_branch)
            or build_branch in {stable, development, experimental, "test"}):
        raise BuildConfigError(f"generated.build_branch must be a distinct generated branch: {path}")

    forge = dependencies.get("forge")
    solidcraft = dependencies.get("solidcraft")
    if not isinstance(forge, dict) or not isinstance(solidcraft, dict):
        raise BuildConfigError(
            f"dependencies.forge and dependencies.solidcraft are required: {path}"
        )

    repository = forge.get("repository")
    version = forge.get("version")
    if not isinstance(repository, str) or not _REPOSITORY.fullmatch(repository):
        raise BuildConfigError(f"invalid Forge repository: {path}")
    snapshot = forge.get("snapshot")
    if (
        repository != "brainboxemb/lib.py.cad.cbpf"
        or not isinstance(snapshot, str)
        or not re.fullmatch(r"step[0-9]{4}", snapshot)
        or not isinstance(version, str)
        or not re.fullmatch(r"[0-9a-f]{40}", version)
    ):
        raise BuildConfigError(f"CBPF requires an exact snapshot and commit SHA: {path}")

    image = solidcraft.get("image")
    solidcraft_version = solidcraft.get("version")
    if (
        not isinstance(image, str)
        or not (image.startswith("ghcr.io/brainboxemb/cad-solidcraft:v")
                or image == "ghcr.io/brainboxemb/cad-solidcraft:sha-a273b85@sha256:61820bca8379eaa5ad18879507a1e0df821bc94a4e1a55d83982ea6c3099e9e1")
    ):
        raise BuildConfigError(f"released SolidCraft runtime image required: {path}")
    if not isinstance(solidcraft_version, str) or not solidcraft_version:
        raise BuildConfigError(f"invalid SolidCraft version: {path}")

    # Only the managed image's system-installed fonts are approved. Native
    # allow-path is general file access, not a read-only font permission.
    allowed_paths = solidcraft.get("allowed_paths", [])
    if allowed_paths not in ([], ["/usr/share/fonts"]):
        raise BuildConfigError(f"invalid SolidCraft allowed_paths: {path}")
    if allowed_paths and int(snapshot[4:]) < 115:
        raise BuildConfigError(f"SolidCraft allowed_paths requires CBPF S115 or later: {path}")

    execution = data.get("execution", {})
    if not isinstance(execution, dict) or set(execution) - {"native_workers", "import_paths"}:
        raise BuildConfigError(f"invalid execution configuration: {path}")
    workers = execution.get("native_workers", 1)
    if type(workers) is not int or not 1 <= workers <= 4:
        raise BuildConfigError(f"execution.native_workers must be an integer from 1 to 4: {path}")

    import_paths = execution.get("import_paths", [])
    if not isinstance(import_paths, list) or not all(
        isinstance(value, str) and value.strip() == value and value
        and not value.startswith(("~", "/")) and "\\" not in value and ":" not in value
        and ".." not in Path(value).parts
        for value in import_paths
    ):
        raise BuildConfigError(f"execution.import_paths must be repository-relative directory patterns: {path}")
    if import_paths and int(snapshot[4:]) < 110:
        raise BuildConfigError(f"execution.import_paths requires CBPF S110 or later: {path}")

    return ProjectConfig(
        stable_branch=stable,
        development_branch=development,
        experimental_branch=experimental,
        native_workers=workers,
        import_paths=tuple(import_paths),
        build_branch=build_branch,
        forge=ForgePin(repository, version, snapshot),
        solidcraft=SolidCraftPin(image, solidcraft_version, tuple(allowed_paths)),
        modules_root=_relative(roots.get("modules"), "roots.modules", path),
        models_root=_relative(roots.get("models"), "roots.models", path),
        output_root=_relative(roots.get("output"), "roots.output", path),
    )


def _group_priorities(configs: dict[Path, dict]) -> dict[Path, int]:
    groups: dict[Path, int] = {}
    for path, data in configs.items():
        if data.get("kind") != "group":
            continue
        if set(data) != {"schema", "kind", "priority"}:
            raise BuildConfigError(
                f"group config may contain only schema, kind and priority: {path}"
            )
        if data.get("schema") != 1:
            raise BuildConfigError(f"unsupported group schema: {path}")
        priority = data.get("priority")
        if type(priority) is not int or priority < 0:
            raise BuildConfigError(f"group priority must be a non-negative integer: {path}")
        groups[path.parent] = priority
    return groups


def _resolved_group(
    *, model_root: Path, models_root: Path, groups: dict[Path, int]
) -> tuple[int, Path | None]:
    """Use the nearest ancestor group's priority and watch its configuration."""
    current = model_root.parent
    while current == models_root or models_root in current.parents:
        if current in groups:
            return groups[current], current / "ci.yml"
        if current == models_root:
            break
        current = current.parent
    if models_root in groups:
        return groups[models_root], models_root / "ci.yml"
    return _DEFAULT_MODEL_PRIORITY, None


def _model_watch(repo: Path, root: Path, data: dict, group: Path | None) -> tuple[str, ...]:
    extra = data.get("watch", [])
    if not isinstance(extra, list) or not all(isinstance(value, str) and value for value in extra):
        raise BuildConfigError(f"watch must be a string list: {root / 'ci.yml'}")
    watch = (f"{root.relative_to(repo).as_posix()}/**", *extra)
    return watch + ((group.relative_to(repo).as_posix(),) if group is not None else ())


def _verification(data: dict, path: Path) -> dict[str, tuple[str, ...]] | None:
    """Read explicit model test groups; both lists must contain unique names."""
    if "verification" not in data:
        return None
    raw = data["verification"]
    if not isinstance(raw, dict) or set(raw) != {"model", "regression"}:
        raise BuildConfigError(f"verification requires model and regression lists: {path}")
    if "source" not in data or "qualifications" in data:
        raise BuildConfigError(f"explicit verification requires one model source: {path}")
    groups = {}
    for group, names in raw.items():
        if (not isinstance(names, list) or not names
                or not all(isinstance(name, str) and re.fullmatch(r"test_[A-Za-z0-9_]+", name)
                           for name in names)
                or len(set(names)) != len(names)):
            raise BuildConfigError(f"verification.{group} requires unique test names: {path}")
        groups[group] = tuple(names)
    if not set(groups["regression"]) <= set(groups["model"]):
        raise BuildConfigError(f"verification.regression must be a subset of model: {path}")
    return groups


def read_models(repo: Path, models_root: Path) -> tuple[ModelConfig, ...]:
    """Read each owner and group configuration once; validate the complete inventory."""
    root = repo / models_root
    configs = {path: _mapping(path) for path in sorted(root.rglob("ci.yml"))}
    groups = _group_priorities(configs)
    result: list[ModelConfig] = []
    owner_ids: set[str] = set()
    variant_ids: set[str] = set()

    for path, data in configs.items():
        if data.get("kind") == "group":
            continue
        if data.get("schema") != 1:
            raise BuildConfigError(f"unsupported model schema: {path}")
        process = data.get("process", True)
        if type(process) is not bool:
            raise BuildConfigError(f"process must be boolean: {path}")
        owner_id = data.get("id")
        if not isinstance(owner_id, str) or not _ID.fullmatch(owner_id):
            raise BuildConfigError(f"invalid model id: {path}")
        if owner_id in owner_ids:
            raise BuildConfigError(f"duplicate model owner id {owner_id!r}: {path}")
        owner_ids.add(owner_id)

        if data.get("builder") != "forge":
            raise BuildConfigError(f"model builder must be forge: {path}")
        model_root = path.parent
        variants = _variants(
            owner_id=owner_id,
            model_root=model_root,
            data=data,
            path=path,
        )
        for variant in variants:
            if variant.id in variant_ids:
                raise BuildConfigError(
                    f"duplicate build variant id {variant.id!r}: {path}"
                )
            variant_ids.add(variant.id)

        artifacts, stl_quality, stl_chord_mm = _artifacts(data, path)
        priority, group = _resolved_group(model_root=model_root, models_root=root, groups=groups)

        result.append(
            ModelConfig(
                id=owner_id,
                root=model_root,
                variants=variants,
                artifacts=artifacts,
                snapshots=_snapshots(data, path),
                stl_quality=stl_quality,
                stl_chord_mm=stl_chord_mm,
                snapshot_camera=_primary_snapshot_camera(data, path),
                priority=priority,
                watch=_model_watch(repo, model_root, data, group),
                process=process,
                verification=_verification(data, path),
                dependencies=_dependencies(
                    data,
                    owner_id=owner_id,
                    path=path,
                ),
                execution_dependencies=(
                    _dependencies(data, owner_id=owner_id, path=path, field="execution_dependencies")
                    if "execution_dependencies" in data else None
                ),
            )
        )

    _validate_dependencies(result)
    return tuple(sorted(result, key=lambda model: (model.priority, model.id)))


def discover_models(
    repo: Path, project: ProjectConfig, *, include_disabled: bool = False
) -> tuple[ModelConfig, ...]:
    models = read_models(repo, project.models_root)
    return models if include_disabled else tuple(model for model in models if model.process)


def active_variant_ids(models: tuple[ModelConfig, ...]) -> set[str]:
    return {
        variant.id
        for model in models
        for variant in model.variants
        if not variant.qualification_only
    }
