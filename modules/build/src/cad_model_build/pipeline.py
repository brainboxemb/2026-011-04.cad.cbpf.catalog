"""Resolve a build plan and execute it in one managed SolidCraft batch."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from contextvars import copy_context
import json
from pathlib import Path
import shutil
from time import perf_counter
import tempfile

from .config import BuildConfigError, ModelConfig, ProjectConfig, discover_models, load_project
from .drawing_artifacts import attach_drawing_artifacts
from .forge import build_wheel
from .native import pull_runtime, run_native_batch
from .performance import ModelProfile, phase, runtime_environment
from .plan import plan_digest, resolve_plan, write_plan
from .verification_report import write_report
from .test_preview import write_results


def _prepare_output(repo: Path, output_root: Path) -> None:
    """Replace one local build scope, never a source or durable Git checkout."""
    build_root = repo / "build"
    if (output_root == build_root or not output_root.is_relative_to(build_root)
            or output_root.resolve() != output_root):
        raise BuildConfigError("local build scope must be a real directory below build/")
    for path in (output_root, *output_root.parents):
        if path == repo:
            break
        if (path / ".git").exists():
            raise BuildConfigError("local build scope must not be a separate Git checkout")
    if output_root.exists():
        if not output_root.is_dir():
            raise BuildConfigError("local build scope is not a directory")
        shutil.rmtree(output_root)


def execute(
    *,
    repo: Path,
    namespace: str,
    selected_ids: tuple[str, ...],
    source_ref: str | None = None,
    source_base_ref: str | None = None,
    verification: str = "full",
    qualification: bool = False,
    full_models: tuple[str, ...] = (),
    selected_targets: tuple[str, ...] | None = None,
    project: ProjectConfig | None = None,
    models: tuple[ModelConfig, ...] | None = None,
) -> Path:
    """Build selected owners; CI supplies its already validated configuration and inventory."""
    repo = repo.resolve()
    if project is None:
        project = load_project(repo)
    if verification not in ("baseline", "focused", "regression", "full"):
        raise BuildConfigError("invalid verification mode")
    if not project.forge.snapshot:
        raise BuildConfigError("CBPF requires an exact snapshot and commit SHA")
    if models is None:
        models = discover_models(repo, project, include_disabled=True)
    plan = resolve_plan(
        repo=repo,
        project=project,
        models=models,
        selected_ids=selected_ids,
        namespace=namespace,
        source_ref=source_ref,
        source_base_ref=source_base_ref,
        verification=verification,
        qualification=qualification,
        full_models=full_models,
        selected_targets=selected_targets,
    )

    output_root = repo / project.output_root / namespace
    # Each candidate contains only the output of this invocation. Inherited
    # artifacts belong to durable publication, not to the local native run.
    _prepare_output(repo, output_root)
    report_path = output_root / "host-performance.json"
    plan_path = write_plan(output_root, plan)
    if not plan["models"]:
        write_report(repo, output_root, plan)
        return plan_path

    profile = ModelProfile()
    started = perf_counter()
    passed = False
    runtime_image = None
    stage = "prepare_runtime"
    failure = None
    try:
        with profile.activate(), tempfile.TemporaryDirectory(prefix="cad-model-forge-") as tmp:
            # Image acquisition and wheel creation have independent inputs.
            # Both must finish successfully before the single CAD container runs.
            with phase("prepare_runtime"), ThreadPoolExecutor(max_workers=1) as pool:
                image_ready = pool.submit(
                    copy_context().run, pull_runtime, repo, project.solidcraft.image)
                with phase("forge_wheel"):
                    wheel = build_wheel(project.forge, Path(tmp))
                runtime_image = image_ready.result()
            stage = "docker_run"
            run_native_batch(
                repo=repo,
                output_root=output_root,
                plan_path=plan_path,
                forge_wheel=wheel,
                image_id=runtime_image["id"],
                solidcraft_version=project.solidcraft.version,
                allowed_paths=project.solidcraft.allowed_paths,
            )
        stage = "finalize_plan"
        with profile.activate(), phase(stage):
            attach_drawing_artifacts(output_root, plan)
            write_plan(output_root, plan)
        passed = True
    except Exception as exc:
        failure = {"stage": stage, "type": type(exc).__name__}
        if namespace == "test" and stage == "docker_run":
            # Keep complete preview drawing manifests even when a sibling or
            # a model check failed. The host report and CI still fail.
            ready = [row for row in plan["models"] if (
                output_root / row["commands"]).with_name("preview-ready.json").is_file()]
            attach_drawing_artifacts(output_root, {"models": ready})
            write_plan(output_root, plan)
        raise
    finally:
        report = {
            "schema": 1, "status": "passed" if passed else "failed",
            "source_sha": plan.get("source_sha"),
            "plan_sha256": plan_digest(plan),
            "forge": plan.get("forge"), "solidcraft": plan.get("solidcraft"),
            "runtime_image": runtime_image,
            "verification": verification,
            "variant_count": len(plan["models"]),
            "elapsed_seconds": perf_counter() - started,
            "environment": runtime_environment(),
            "phases": profile.phases,
            **({"failure": failure} if failure is not None else {}),
        }
        output_root.mkdir(parents=True, exist_ok=True)
        report_path.write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"Host performance: {json.dumps(report)}", flush=True)
        try:
            if namespace == "test":
                write_results(output_root, plan)
            write_report(repo, output_root, plan, report)
        except Exception as exc:
            if passed:
                raise
            # Preserve the original build failure while exposing report failure.
            print(f"Verification report failed: {exc}", flush=True)

    return plan_path
