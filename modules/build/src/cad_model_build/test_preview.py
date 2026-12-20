"""Exact TEST preview results, independent of model verification."""

import json
import re
from pathlib import Path, PurePosixPath

from .config import load_project, read_models
from .input_changes import review_presentation_changes
from .plan import plan_digest, require_build_report, resolve_plan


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


def require_review_plan_inputs(plan: dict, expected: dict, *, origin: str, target: str) -> None:
    """Compare committed request inputs, excluding measured drawing output.

    The completed build report and preview checks bind the drawing rows to the
    original plan and artifact bytes. Only the source identity may differ
    when reusing an earlier successful preview.
    """
    def inputs(value):
        return {
            **value,
            "source_sha": target,
            "models": [{**row, "built_source_sha": target, "drawings": []}
                       for row in value["models"]],
        }
    if (plan.get("source_sha") != origin or expected.get("source_sha") != target
            or not expected["models"]
            or any(row.get("built_source_sha") != origin for row in plan["models"])
            or inputs(plan) != inputs(expected)):
        raise ValueError("Original TEST plan differs from the current CAD request")


REUSE = "review-reuse.json"


def require_reused_review(repo: Path, scope: Path, plan: dict, target: str) -> tuple[dict, dict]:
    """Validate original completed evidence against the current presentation source.

    Never rewrite the source or completion report of the earlier CAD build.
    """
    origin = _read(scope / REUSE)
    if (set(origin) != {"source_sha", "review", "run"}
            or origin["source_sha"] != plan.get("source_sha")
            or not re.fullmatch(r"[0-9a-f]{40}", str(origin["source_sha"]))
            or type(origin["review"]) is not int or origin["review"] < 1
            or not isinstance(origin["run"], dict)
            or set(origin["run"]) != {"id", "number", "attempt"}
            or any(type(value) is not int or value < 1
                   for value in origin["run"].values())
            or "review_run" in plan or "review_reuse" in plan):
        raise ValueError("Invalid original TEST reuse identity")
    project = load_project(repo)
    models = read_models(repo, project.models_root)
    if (project.models_root != Path("models") or project.modules_root != Path("modules")
            or project.import_paths != ("models/**/cbpf",)
            or review_presentation_changes(repo, origin["source_sha"], target, models) is None):
        raise ValueError("TEST reuse requires unchanged CAD and software inputs")
    results = require_test_review(scope, plan)
    if not results or any(item["build_status"] != "passed"
                          or item["verification_status"] != "passed"
                          for item in results.values()):
        raise ValueError("TEST reuse requires a complete successful original build")
    owners = tuple(sorted({row["owner"] for row in plan["models"]}))
    expected = resolve_plan(
        repo=repo, project=project, models=models, selected_ids=owners,
        namespace="test", source_ref=plan["source_ref"],
        source_base_ref=project.development_branch, verification=plan["verification"],
    )
    require_review_plan_inputs(plan, expected, origin=origin["source_sha"], target=target)
    return results, origin
