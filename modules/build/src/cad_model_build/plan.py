"""Resolve selected model ids into one deterministic build plan."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess

from .config import BuildConfigError, ModelConfig, ProjectConfig


def source_sha(repo: Path) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def _selected_in_build_order(
    models: tuple[ModelConfig, ...],
    selected_ids: tuple[str, ...],
) -> tuple[ModelConfig, ...]:
    by_id = {model.id: model for model in models}
    missing = [model_id for model_id in selected_ids if model_id not in by_id]
    if missing:
        raise BuildConfigError(f"unknown selected model(s): {', '.join(missing)}")

    selected = {model_id for model_id in selected_ids}
    remaining = {model_id: by_id[model_id] for model_id in selected}
    ordered: list[ModelConfig] = []

    while remaining:
        ready = [
            model
            for model in remaining.values()
            if not any(
                dependency in remaining
                for dependency in model.dependencies
                if dependency in selected
            )
        ]
        if not ready:
            raise BuildConfigError("selected model dependency graph contains a cycle")
        model = min(ready, key=lambda item: (item.priority, item.id))
        ordered.append(model)
        del remaining[model.id]

    return tuple(ordered)


def resolve_targets(
    models: tuple[ModelConfig, ...], targets: tuple[str, ...],
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Resolve explicit variants and existing generated-artifact inputs only."""
    if not targets or len(set(targets)) != len(targets):
        raise BuildConfigError("selected target ids must be non-empty and unique")
    by_target = {variant.id: model for model in models for variant in model.variants}
    unknown = set(targets) - set(by_target)
    if unknown:
        raise BuildConfigError(f"unknown selected target(s): {', '.join(sorted(unknown))}")
    by_owner = {model.id: model for model in models}
    owners = {by_target[target].id for target in targets}
    effective = set(targets)
    pending = list(owners)
    visited: set[str] = set()
    while pending:
        owner = pending.pop()
        if owner in visited:
            continue
        visited.add(owner)
        model = by_owner[owner]
        dependencies = (model.dependencies if model.execution_dependencies is None
                        else model.execution_dependencies)
        for dependency in dependencies:
            if dependency not in by_owner:
                raise BuildConfigError(f"unknown generated input owner: {dependency}")
            owners.add(dependency)
            effective.update(variant.id for variant in by_owner[dependency].variants)
            pending.append(dependency)
    return tuple(sorted(owners)), tuple(sorted(effective))


def resolve_plan(
    *,
    repo: Path,
    project: ProjectConfig,
    models: tuple[ModelConfig, ...],
    selected_ids: tuple[str, ...],
    namespace: str,
    source_ref: str | None = None,
    source_base_ref: str | None = None,
    verification: str = "full",
    qualification: bool = False,
    full_models: tuple[str, ...] = (),
    selected_targets: tuple[str, ...] | None = None,
) -> dict:
    if verification not in ("baseline", "focused", "regression", "full"):
        raise BuildConfigError("invalid verification mode")
    allowed = {
        project.stable_branch,
        project.development_branch,
        "test",
        project.experimental_branch,
    }
    experimental = project.experimental_branch
    if namespace == experimental:
        # A PR candidate retains its real temporary source identity. The
        # permanent publisher still requires the exact experimental ref.
        if source_base_ref is None:
            if source_ref != experimental:
                raise BuildConfigError(f"experiment output requires source ref {experimental}")
        elif (source_base_ref != experimental or not source_ref
              or source_ref in allowed | {project.build_branch}):
            raise BuildConfigError("experiment PR output requires a temporary source targeting EXP")
    elif experimental in (source_ref, source_base_ref):
        raise BuildConfigError(f"experiment source requires output namespace {experimental}")
    if namespace not in allowed:
        raise BuildConfigError(
            f"output namespace must be one of {', '.join(sorted(allowed))}"
        )
    if len(set(selected_ids)) != len(selected_ids):
        raise BuildConfigError("selected model ids must be unique")

    if qualification and (not project.forge.snapshot or verification not in ("full", "regression")
                          or namespace != project.development_branch
                          or source_ref not in (None, project.development_branch)):
        raise BuildConfigError("Preview-free qualification requires full CBPF DEV verification or regression")
    built_source_sha = source_sha(repo)
    rows = []
    if selected_targets is not None:
        owners, selected_targets = resolve_targets(models, selected_targets)
        if set(owners) != set(selected_ids):
            raise BuildConfigError("selected target owners do not match selected models")
    selected = _selected_in_build_order(models, selected_ids)
    if namespace == experimental and any(not model.process for model in selected):
        raise BuildConfigError("experiment selection must contain only active models")
    if (len(set(full_models)) != len(full_models)
            or (full_models and verification != "regression")
            or not set(full_models) <= {model.id for model in selected}):
        raise BuildConfigError("full-model overrides require selected regression owners")
    if verification == "regression" and (not project.forge.snapshot
            or namespace not in (project.development_branch, experimental)):
        raise BuildConfigError("regression requires CBPF development or experiment")
    # Retain previews for owners that supply generated artifacts to consumers.
    execution_inputs = {dep for model in selected for dep in
                        (model.dependencies if model.execution_dependencies is None
                         else model.execution_dependencies)}
    for model in selected:
        previews = not qualification or model.id in execution_inputs
        relative_root = model.root.relative_to(repo).as_posix()
        for variant in sorted(model.variants, key=lambda item: item.id):
            if selected_targets is not None and variant.id not in selected_targets:
                continue
            target = f"models/{variant.id}"
            artifacts = model.artifacts if variant.artifacts is None else variant.artifacts
            quality = model.stl_quality if variant.artifacts is None else variant.stl_quality
            chord = model.stl_chord_mm if variant.artifacts is None else variant.stl_chord_mm
            snapshots = model.snapshots if variant.snapshots is None else variant.snapshots
            rows.append(
                {
                    "id": variant.id,
                    "owner": model.id,
                    "verification": "full" if model.id in full_models else verification,
                    **({"model_tests": {group: list(names) for group, names in model.verification.items()}}
                       if model.verification is not None else {}),
                    **({"qualification_only": True} if variant.qualification_only else {}),
                    "priority": model.priority,
                    "dependencies": list(model.dependencies),
                    "execution_dependencies": list(model.dependencies if model.execution_dependencies is None else model.execution_dependencies),
                    "built_source_sha": built_source_sha,
                    "root": relative_root,
                    "source": (model.root / variant.source).relative_to(repo).as_posix(),
                    "commands": f"{target}/solidcraft.json",
                    "snapshot": {
                        "camera": variant.snapshot_camera if variant.snapshot_camera is not None else model.snapshot_camera,
                    },
                    "native": {
                        "sc": f"{target}/model.sc",
                        "step": f"{target}/model.step",
                        "png": f"{target}/model.png" if previews else None,
                        "stl": f"{target}/model.stl"
                        if "stl" in artifacts
                        else None,
                    },
                    "drawings": [],
                    "snapshots": [
                        {
                            "name": item.name,
                            "path": f"{target}/{item.name}",
                            "camera": item.camera,
                            **(
                                {"exploded_view": item.exploded_view}
                                if item.exploded_view is not None
                                else {}
                            ),
                            **({"configuration": item.configuration}
                               if item.configuration is not None else {}),
                        }
                        for item in snapshots
                        if previews or item.exploded_view is not None or item.configuration is not None
                    ],
                    "artifacts": list(artifacts),
                    "artifact_options": (
                        {
                            "stl": {
                                "quality": quality,
                            },
                        }
                        if quality is not None
                        else {"stl": {"chord_mm": chord}}
                        if chord is not None
                        else {}
                    ),
                }
            )

    return {
        "schema": 1,
        "namespace": namespace,
        "source_ref": source_ref or namespace,
        "source_sha": built_source_sha,
        "verification": verification,
        **({"selected_targets": list(selected_targets)} if selected_targets is not None else {}),
        **({"publication_previews": False} if qualification else {}),
        **({"execution": {"native_workers": project.native_workers,
                          **({"import_paths": list(project.import_paths)} if project.import_paths else {})}}
           if project.forge.snapshot else {}),
        "forge": {
            "repository": project.forge.repository,
            "version": project.forge.version,
            **({"snapshot": project.forge.snapshot} if project.forge.snapshot else {}),
        },
        "solidcraft": {
            "image": project.solidcraft.image,
            "version": project.solidcraft.version,
            **({"allowed_paths": list(project.solidcraft.allowed_paths)}
               if project.solidcraft.allowed_paths else {}),
        },
        "models": rows,
    }


def plan_digest(plan: dict) -> str:
    """Identify the exact resolved plan regardless of JSON formatting."""
    return hashlib.sha256(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def require_completed_build(scope: Path, plan: dict) -> None:
    """Require the successful host report for this exact completed plan."""
    require_build_report(scope, plan, {"passed"})


def require_build_report(scope: Path, plan: dict, statuses: set[str]) -> dict:
    """Read the exact host report; the caller owns the permitted statuses."""
    try:
        report = json.loads((scope / "host-performance.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError("candidate has no valid build completion report") from exc
    if (not isinstance(report, dict) or report.get("schema") != 1
            or report.get("status") not in statuses
            or report.get("source_sha") != plan.get("source_sha")
            or report.get("verification") != plan.get("verification")
            or report.get("forge") != plan.get("forge")
            or report.get("solidcraft") != plan.get("solidcraft")
            or type(report.get("variant_count")) is not int
            or report["variant_count"] != len(plan["models"])
            or report.get("plan_sha256") != plan_digest(plan)):
        raise ValueError("candidate build completion report is failed or does not match the plan")
    return report


def write_plan(output_root: Path, plan: dict) -> Path:
    output_root.mkdir(parents=True, exist_ok=True)
    path = output_root / "build-plan.json"
    path.write_text(
        json.dumps(plan, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return path
