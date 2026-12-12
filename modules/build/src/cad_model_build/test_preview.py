"""Exact TEST preview results, independent of model verification."""

import json
from pathlib import Path, PurePosixPath

from .plan import plan_digest, require_build_report


MANIFEST = "test-preview-results.json"


def _read(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Invalid TEST record: {path.name}")
    return value


def _require_artifact(scope, model_id, name):
    path = PurePosixPath(name)
    if (path.is_absolute() or path.as_posix() != name or "\\" in name
            or ".." in path.parts or path.parts[:2] != ("models", model_id)
            or len(path.parts) < 3):
        raise ValueError("Invalid TEST artifact path")
    target = scope / path
    if not target.is_file() or target.stat().st_size == 0:
        raise ValueError(f"Missing TEST preview artifact: {name}")


def collect_results(scope: Path, plan: dict) -> dict:
    """Derive each result from the actual export marker and verification record."""
    if plan.get("namespace") != "test" or plan.get("publication_previews", True) is not True:
        raise ValueError("Preview results require an explicit TEST build")
    result = {}
    for row in plan["models"]:
        model_id = row["id"]
        root = scope / "models" / model_id
        marker = root / "preview-ready.json"
        verification = root / "verification-scope.json"
        observed = _read(verification) if verification.is_file() else {}
        ready = marker.is_file()
        if ready:
            if _read(marker) != {"schema": 1, "id": model_id}:
                raise ValueError("Invalid TEST preview marker")
            if observed.get("status") not in {"passed", "failed", "not_started", "pending"}:
                raise ValueError("TEST preview lacks a verification record")
            if observed["status"] == "failed" and observed.get("failure_stage") != "verification":
                raise ValueError("Failed export cannot be marked as a completed preview")
            files = [row["commands"], *row["native"].values(),
                     *(item["path"] for item in row["snapshots"])]
            for drawing in row.get("drawings", []):
                files.extend(drawing[key] for key in ("path", "preview", "inspect"))
            for name in filter(None, files):
                _require_artifact(scope, model_id, name)
        elif observed.get("status") == "passed":
            raise ValueError("Passed model is missing its TEST preview")
        error = observed.get("error", {})
        result[model_id] = {
            "build_status": "passed" if ready else "failed" if observed else "not_run",
            "verification_status": (observed["status"] if ready and observed["status"] in
                                    {"passed", "failed"} else "not_run"),
            "failure_stage": observed.get("failure_stage"),
            "message": str(error.get("message", ""))[:2000],
        }
    return {"schema": 1, "source_sha": plan["source_sha"],
            "plan_sha256": plan_digest(plan), "models": result}


def write_results(scope: Path, plan: dict) -> None:
    (scope / MANIFEST).write_text(
        json.dumps(collect_results(scope, plan), indent=2) + "\n", encoding="utf-8")


def require_test_review(scope: Path, plan: dict) -> dict:
    """Accept only exact completed review evidence; never a permanent build."""
    report = require_build_report(scope, plan, {"passed", "failed"})
    expected = collect_results(scope, plan)
    if _read(scope / MANIFEST) != expected:
        raise ValueError("TEST preview results differ from the build evidence")
    passed = all(row["build_status"] == row["verification_status"] == "passed"
                 for row in expected["models"].values())
    if (report["status"] == "passed") != passed:
        raise ValueError("TEST results disagree with host build status")
    return expected["models"]
