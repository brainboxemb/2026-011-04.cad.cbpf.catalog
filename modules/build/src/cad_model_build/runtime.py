"""Execute one resolved CAD build plan inside the SolidCraft runtime."""

from __future__ import annotations

import argparse
import json
import math
import os
from pathlib import Path
import re
import subprocess
from time import perf_counter

from .performance import ModelProfile, phase, runtime_environment


_VERSION = re.compile(r"(?<!\d)(\d+\.\d+\.\d+)(?!\d)")


def _solidcraft_version() -> str:
    result = subprocess.run(
        ["solidcraft-cli", "--version"],
        check=True,
        capture_output=True,
        text=True,
    )
    match = _VERSION.search((result.stdout or "") + " " + (result.stderr or ""))
    if match is None:
        raise RuntimeError("cannot determine SolidCraft runtime version")
    return match.group(1)


def _camera_args(camera: dict | None) -> list[str]:
    if camera is None:
        return []
    return ["--camera", json.dumps(camera, separators=(",", ":"))]


def _snapshot(
    saved: Path,
    target: Path,
    camera: dict | None,
    *, runner=None,
) -> None:
    command = [
        "solidcraft-cli",
        "snapshot",
        str(saved),
        "--out",
        str(target),
        "--no-grid",
        "--no-axes",
        *_camera_args(camera),
    ]
    (runner or subprocess.run)(command, check=True)
    if not target.is_file() or target.stat().st_size == 0:
        raise RuntimeError(f"SolidCraft produced no snapshot: {target}")


def _stl_options(artifact_options: dict) -> tuple[str | None, float | None]:
    """Validate the adapter boundary, including the native chord range."""
    options = artifact_options.get("stl", {})
    if not isinstance(options, dict) or set(options) - {"quality", "chord_mm"}:
        raise RuntimeError("invalid STL artifact options")
    quality = options.get("quality")
    chord = options.get("chord_mm")
    if quality is not None and (not isinstance(quality, str) or not quality):
        raise RuntimeError("invalid STL quality")
    if chord is not None:
        if type(chord) not in (int, float) or not math.isfinite(chord) or not .001 <= chord <= 1000:
            raise RuntimeError("invalid SolidCraft STL chord_mm: expected 0.001..1000 mm")
        if quality is not None:
            raise RuntimeError("STL quality and chord_mm are mutually exclusive")
    return quality, chord


def _build_snapshot_one(output_root: Path, row: dict, batch, *, review=False) -> None:
    """Build and verify one CBPF model, then export its native artifacts."""
    from .snapshot import execute_model

    started = perf_counter()

    native = row["native"]
    saved = output_root / native["sc"]
    saved.parent.mkdir(parents=True, exist_ok=True)
    def export_preview():
        _export_snapshot(output_root, row, batch)
        (saved.parent / "preview-ready.json").write_text(
            json.dumps({"schema": 1, "id": row["id"]}) + "\n", encoding="utf-8")

    execute_model(
        source=Path("/workspace") / row["source"],
        saved=saved,
        commands=output_root / row["commands"],
        batch=batch,
        verification=row.get("verification", "full"),
        **({"preview": export_preview} if review else {}),
        **({"model_tests": row["model_tests"]} if "model_tests" in row else {}),
    )
    if not review:
        _export_snapshot(output_root, row, batch)
    batch.models[-1]["elapsed_seconds"] = perf_counter() - started


def _export_snapshot(output_root: Path, row: dict, batch) -> None:
    """Export the already saved nominal model without rebuilding it."""
    from .snapshot_batch import export_model

    native = row["native"]
    saved = output_root / native["sc"]
    step = output_root / native["step"]
    png = output_root / native["png"] if native["png"] else None
    _, backend = batch.session("build")
    export_start = len(backend.trace)
    with phase("export_step"):
        export_model(backend, step, format="step")
    required = [saved, step]
    if native.get("stl"):
        stl = output_root / native["stl"]
        quality, chord = _stl_options(row.get("artifact_options", {}))
        with phase("export_stl"):
            export_model(backend, stl, format="stl", quality=quality, chord_mm=chord)
        required.append(stl)
    (output_root / row["commands"]).with_name("exports-session.json").write_text(
        json.dumps(list(backend.trace[export_start:]), indent=2, default=str) + "\n",
        encoding="utf-8")
    presentation_start = len(batch.native_snapshots)
    if png is not None:
        camera = row.get("snapshot", {}).get("camera")
        with phase("snapshot"):
            if not batch.snapshot(png, camera):
                _snapshot(saved, png, camera, runner=batch.run_snapshot_cli)
        required.append(png)
    for extra in row.get("snapshots", []):
        target = output_root / extra["path"]
        camera = extra.get("camera")
        exploded_view = extra.get("exploded_view")
        selector = ({"configuration": extra["configuration"]}
                    if "configuration" in extra else {})
        with phase("snapshot"):
            if not batch.snapshot(target, camera, exploded_view=exploded_view, **selector):
                _snapshot(saved, target, camera, runner=batch.run_snapshot_cli)
        required.append(target)
    for artifact in required:
        if not artifact.is_file() or artifact.stat().st_size == 0:
            raise RuntimeError(f"{row['id']}: missing native artifact {artifact}")
    (output_root / row["commands"]).with_name("presentation-evidence.json").write_text(
        json.dumps(batch.native_snapshots[presentation_start:], indent=2) + "\n",
        encoding="utf-8")



def _native_host_paths(plan: dict) -> tuple[str, ...] | None:
    """Resolve the approved host grants for the pinned connector contract."""
    allowed_paths = plan.get("solidcraft", {}).get("allowed_paths", [])
    if allowed_paths not in ([], ["/usr/share/fonts"]):
        raise RuntimeError("unapproved SolidCraft allowed_paths in build plan")
    snapshot = plan.get("forge", {}).get("snapshot")
    # Earlier connector signatures consume the managed container environment.
    # An empty tuple on S117+ means explicit workspace-only native access.
    if snapshot and int(snapshot[4:]) >= 117:
        return tuple(allowed_paths)
    return None


def run(plan_path: Path) -> None:
    expected = os.environ.get("EXPECTED_SOLIDCRAFT_VERSION", "").strip()
    actual = _solidcraft_version()
    if not expected:
        raise RuntimeError("EXPECTED_SOLIDCRAFT_VERSION is required")
    if actual != expected:
        raise RuntimeError(
            f"SolidCraft runtime version {actual} differs from expected {expected}"
        )

    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    if plan.get("solidcraft", {}).get("version") != expected:
        raise RuntimeError("build plan SolidCraft version differs from runtime contract")

    _native_host_paths(plan)
    allowed_paths = plan.get("solidcraft", {}).get("allowed_paths", [])
    if os.environ.get("CBPF_SOLIDCRAFT_ALLOWED_PATHS", "") != ":".join(allowed_paths):
        raise RuntimeError("SolidCraft allowed_paths differs from build plan")

    output_root = plan_path.parent
    workers = plan.get("execution", {}).get("native_workers", 1)
    if type(workers) is not int or not 1 <= workers <= 4:
        raise RuntimeError("native worker count must be an integer from 1 to 4")
    if not re.fullmatch(r"step[0-9]{4}", plan.get("forge", {}).get("snapshot") or ""):
        raise RuntimeError("CBPF build plan requires an exact snapshot")
    if workers > 1:
        from .native_parallel import run_parallel

        run_parallel(output_root, plan, workers)
    else:
        run_snapshot_batch(output_root, plan, output_root, version_probes=1)


def run_snapshot_batch(output_root: Path, plan: dict, report_root: Path,
                       *, version_probes: int) -> None:
    """Execute a serial shard; retain one independent session pair per worker."""
    from .snapshot_batch import SnapshotBatch

    batch = SnapshotBatch(
        output_root, import_paths=tuple(plan.get("execution", {}).get("import_paths", ())),
        allowed_paths=_native_host_paths(plan),
    )
    started = perf_counter()
    completed = False
    profiles = []
    review = plan.get("namespace") == "test"
    errors = []
    unavailable_owners = set()
    try:
        with batch:
            for row in plan.get("models", []):
                profile = ModelProfile()
                model_started = perf_counter()
                passed = False
                count_before = len(batch.models)
                try:
                    if review and unavailable_owners.intersection(row.get("execution_dependencies", [])):
                        raise RuntimeError("Required generated dependency is unavailable")
                    with profile.activate():
                        if review:
                            _build_snapshot_one(output_root, row, batch, review=True)
                        else:
                            _build_snapshot_one(output_root, row, batch)
                    passed = True
                except Exception as exc:
                    if not review:
                        raise
                    errors.append(row["id"])
                    model_root = (output_root / row["commands"]).parent
                    model_root.mkdir(parents=True, exist_ok=True)
                    if not (model_root / "preview-ready.json").is_file():
                        unavailable_owners.add(row["owner"])
                    scope = model_root / "verification-scope.json"
                    if not scope.is_file():
                        scope.write_text(json.dumps({
                            "profile": row.get("verification", "full"),
                            "status": "failed", "failure_stage": "dependency",
                            "error": {"type": type(exc).__name__, "message": str(exc)},
                        }) + "\n", encoding="utf-8")
                    print(f"TEST {row['id']}: {type(exc).__name__}: {exc}", flush=True)
                finally:
                    if len(batch.models) > count_before:
                        batch.models[-1]["id"] = row["id"]
                    elif review:
                        batch.models.append({"id": row["id"], "source": row["source"]})
                    profiles.append({
                        "id": row["id"], "status": "passed" if passed else "failed",
                        "elapsed_seconds": perf_counter() - model_started,
                        **profile.report(),
                    })
        if errors:
            raise RuntimeError("TEST variants failed: " + ", ".join(errors))
        completed = True
    finally:
        report = {"status": "passed" if completed else "failed",
                  "python_pid": os.getpid(),
                  "process_starts": batch.starts, "models": batch.models,
                  "snapshot_cli_invocations": batch.snapshot_process_starts,
                  "native_snapshots": batch.native_snapshots,
                  "version_probe_invocations": version_probes,
                  "elapsed_seconds": perf_counter() - started}
        performance = {
            "schema": 1, "status": report["status"],
            "source_sha": plan.get("source_sha"),
            "verification": plan.get("verification", "full"),
            "forge": plan["forge"], "solidcraft": plan["solidcraft"],
            "elapsed_seconds": report["elapsed_seconds"],
            "requested_workers": plan.get("execution", {}).get("native_workers", 1),
            "actual_workers": 1,
            "environment": runtime_environment(),
            "models": profiles,
        }
        write_reports(report_root, report, performance, log=bool(version_probes))


def write_reports(root: Path, report: dict, performance: dict, *, log=True) -> None:
    """Keep the original report names and machine-readable CI evidence."""
    (root / "native-batch-sessions.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (root / "performance.json").write_text(
        json.dumps(performance, indent=2) + "\n", encoding="utf-8")
    if log:
        models = performance.get("models", [])
        failed = [row["id"] for row in models if row["status"] != "passed"]
        print(f"CAD build and verification time: {report['elapsed_seconds']:.2f} s; "
              f"status: {report['status']}; variants: {len(models)}", flush=True)
        if failed:
            print("Failed variants: " + ", ".join(failed), flush=True)
        print("Detailed timings and session evidence: performance.json, native-batch-sessions.json",
              flush=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", type=Path, required=True)
    args = parser.parse_args(argv)
    run(args.plan)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
