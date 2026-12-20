"""Declare retained CI evidence paths; Actions handles artifact transport."""
from __future__ import annotations

import argparse
import base64
import json
import os
from pathlib import Path
import re
import subprocess


_MODEL_REPORTS = (
    "build/*/models/*/*verification*.json",
    "build/*/models/*/measurements.json",
    "build/*/models/*/parameter-baseline.json",
    "build/*/models/*/model-checks.json",
    "build/*/models/*/reference-comparison.json",
    "build/*/models/*/joint-baseline.json",
)
_PERFORMANCE_REPORTS = (
    "build/*/performance.json",
    "build/*/host-performance.json",
    "build/*/native-batch-sessions.json",
)
_ATTEMPT = "build/ci-attempt.json"
_DRAWING_REPORT = "build/*/models/*/drawing-artifacts.json"


def evidence_paths() -> dict[str, tuple[str, ...]]:
    """Preserve the accepted archive path patterns for every CI evidence type."""
    return {
        "performance": (_ATTEMPT, *_PERFORMANCE_REPORTS, "build/*/verification-report.md",
                        "build/*/build-plan.json", *_MODEL_REPORTS, _DRAWING_REPORT),
        "verification": (_ATTEMPT, "build/*/build-plan.json", "build/*/verification-report.md",
                         *_MODEL_REPORTS, _DRAWING_REPORT, "build/*/models/*/drawings/**"),
        "qualification": (_ATTEMPT, "build/qualification-selection.json", "build/*/build-plan.json",
                          *_PERFORMANCE_REPORTS, "build/*/verification-report.md",
                          *_MODEL_REPORTS),
    }


def write_outputs(repo: Path, destination: Path) -> str:
    """Emit the checked-out SHA and multiline path inputs without staging copies."""
    source = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    if not re.fullmatch(r"[0-9a-f]{40}", source):
        raise ValueError("CI evidence requires an exact source commit")
    with destination.open("a", encoding="utf-8") as output:
        output.write(f"sha={source}\n")
        for name, paths in evidence_paths().items():
            output.write(f"{name}_paths<<CAD_EVIDENCE\n")
            output.write("\n".join(paths) + "\nCAD_EVIDENCE\n")
    return source


def _config_blob(repo: Path, source: str, name: str):
    """Retain the original committed bytes, not a later working-tree file."""
    entry = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", source, "--", name], text=True).strip()
    if not entry:
        return None
    match = re.fullmatch(r"(100644|100755) blob ([0-9a-f]{40})\t" + re.escape(name), entry)
    if not match:
        return {"source_sha": source, "status": "not-a-regular-file"}
    blob = match[2]
    raw = subprocess.check_output(["git", "-C", str(repo), "cat-file", "blob", blob])
    try:
        content, encoding = raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        content, encoding = base64.b64encode(raw).decode("ascii"), "base64"
    return {"source_sha": source, "blob_sha": blob, "encoding": encoding, "content": content}


def _write_attempt(repo: Path, data: dict):
    path = repo / _ATTEMPT
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def capture_configuration(repo: Path, source: str):
    """Capture configuration before selection or verification can fail."""
    data = {
        "schema": 1,
        "workflow": os.environ.get("GITHUB_WORKFLOW"),
        "run_id": os.environ.get("GITHUB_RUN_ID"),
        "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "source_sha": source,
        "source_ref": os.environ.get("GITHUB_HEAD_REF") or os.environ.get("GITHUB_REF_NAME"),
        "config": {name: _config_blob(repo, source, name) for name in ("ci.yml", "build.yml")},
        "selection": None,
    }
    _write_attempt(repo, data)


def record_selection(repo, initial, selection, modules, models, *, namespace,
                     qualification, reason=None, baseline=None):
    """Attach the resolved work request before executing software or CAD."""
    path = repo / _ATTEMPT
    if not path.is_file():
        return  # Local invocations have no Actions attempt to archive.
    data = json.loads(path.read_text(encoding="utf-8"))
    source = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    if data["source_sha"] != source or data["run_id"] != os.environ.get("GITHUB_RUN_ID") \
            or data["run_attempt"] != os.environ.get("GITHUB_RUN_ATTEMPT"):
        raise ValueError("CI attempt evidence does not match the current run")
    request_source = initial.request_source_sha or (source if initial.request_branch else None)
    request = data["config"]["build.yml"]
    if initial.request_branch:
        status = "applied"
    elif request is None:
        status = "absent"
    else:
        status = "ignored"
    effective_targets = []
    if "build" in selection.tasks:
        effective_targets = (list(selection.targets) if selection.targets is not None else
                             sorted(variant.id for model in models for variant in model.variants))
    data["selection"] = {
        "request_status": status,
        "request_source_sha": request_source,
        "request_branch": initial.request_branch,
        "review_pr": initial.review_pr,
        "baseline_sha": baseline,
        "reason": reason or ("explicit-request" if status == "applied" else "automatic-selection"),
        "requested_targets": initial.targets,
        "effective_targets": effective_targets,
        "target_mode": "explicit" if selection.targets is not None else "owner",
        "modules": [item.id for item in modules] if "test" in selection.tasks else [],
        "models": [item.id for item in models] if "build" in selection.tasks else [],
        "tasks": list(selection.tasks),
        "verification": selection.verification,
        "full_models": list(selection.full_models),
        "namespace": namespace,
        "output_scope": selection.output_scope,
        "qualification": qualification,
    }
    _write_attempt(repo, data)


def mark_review_reuse(repo):
    path = repo / _ATTEMPT
    if not path.is_file():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    data["selection"]["execution_route"] = "reused-review"
    _write_attempt(repo, data)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github-output", type=Path, required=True)
    args = parser.parse_args(argv)
    repo = Path.cwd()
    source = write_outputs(repo, args.github_output)
    capture_configuration(repo, source)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
