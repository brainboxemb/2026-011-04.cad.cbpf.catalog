"""Resolve completed CI and stage explicitly requested TEST output."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess

from cad_model_ci.config import load_build, load_project
from cad_model_ci.history import _json
from cad_model_ci.items import discover_models, select
from cad_model_ci.selection import expand_model_dependents
from cad_model_ci.workflow import permanent_branches, rolling_source, test_output
from cad_model_build.drawing_artifacts import attach_drawing_artifacts
from cad_model_build.plan import resolve_plan, source_sha
from cad_model_build.publish import require_regular_tree
from cad_model_build.test_preview import MANIFEST, require_test_review


def completed_run(*, project, repository: str, token: str,
                  run_id: int, attempt: int, sha: str) -> dict[str, str]:
    """Find the TEST artifact for this CI attempt; ordinary CI is a no-op."""
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)
            or not token or not re.fullmatch(r"[0-9a-f]{40}", sha)
            or any(type(value) is not int or value < 1
                   for value in (run_id, attempt))):
        raise ValueError("Invalid completed CI identity")
    api = f"https://api.github.com/repos/{repository}"
    # A same-repository CI event can omit its PR number. The uploaded
    # artifact name identifies the PR; review_request then verifies it
    # independently against GitHub's current PR, run, job and artifact.
    pattern = re.compile(rf"cad-test-output-pr-([1-9][0-9]*)-{run_id}-{attempt}")
    result = _json(f"{api}/actions/runs/{run_id}/artifacts?per_page=100", token)
    artifacts = result.get("artifacts")
    if (not isinstance(artifacts, list)
            or result.get("total_count") != len(artifacts)):
        raise ValueError("Incomplete CI artifact inventory")
    candidates = [match for item in artifacts
                  if (match := pattern.fullmatch(str(item.get("name", ""))))]
    if not candidates:
        return {"enabled": "false"}
    if len(candidates) != 1:
        raise ValueError("Ambiguous TEST artifacts for completed CI attempt")
    return {"enabled": "true", **review_request(
        project=project, repository=repository, token=token,
        pr_number=int(candidates[0][1]), run_id=run_id, attempt=attempt, sha=sha)}


def review_request(*, project, repository: str, token: str, pr_number: int,
                   run_id: int, attempt: int, sha: str) -> dict[str, str]:
    """Resolve an explicitly selected completed PR run and its exact artifact.

    The caller must be an authorized stable workflow. This checks identity
    and result metadata, not the truth of PR-produced verification evidence.
    """
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)
            or not token or not re.fullmatch(r"[0-9a-f]{40}", sha)
            or any(type(value) is not int or value < 1
                   for value in (pr_number, run_id, attempt))):
        raise ValueError("Invalid TEST publication request")

    api = f"https://api.github.com/repos/{repository}"
    workflow = _json(f"{api}/actions/workflows/ci.yml", token)
    run = _json(f"{api}/actions/runs/{run_id}", token)
    pr = _json(f"{api}/pulls/{pr_number}", token)
    head, base = pr.get("head") or {}, pr.get("base") or {}
    branch = head.get("ref")
    if (pr.get("number") != pr_number or pr.get("state") != "open"
            or (head.get("repo") or {}).get("full_name") != repository
            or (base.get("repo") or {}).get("full_name") != repository
            or base.get("ref") != project.development_branch
            or head.get("sha") != sha
            or not isinstance(branch, str) or not branch
            or "\n" in branch or "\r" in branch
            or branch in permanent_branches(project)):
        raise ValueError("TEST requires a current open same-repository DEV PR")
    if (workflow.get("path") != ".github/workflows/ci.yml"
            or type(workflow.get("id")) is not int
            or run.get("workflow_id") != workflow["id"]
            or run.get("path") != workflow["path"]
            or run.get("id") != run_id or run.get("run_attempt") != attempt
            or type(run.get("run_number")) is not int or run["run_number"] < 1
            or run.get("event") != "pull_request"
            or run.get("status") != "completed" or run.get("conclusion") not in {"success", "failure"}
            or run.get("head_branch") != branch or run.get("head_sha") != sha
            or (run.get("repository") or {}).get("full_name") != repository
            or (run.get("head_repository") or {}).get("full_name") != repository):
        raise ValueError("TEST requires the exact completed current CI run attempt")
    # GitHub can omit pull_requests for a same-repository run. The separate
    # PR read above still binds its exact current branch and head SHA.
    if run.get("pull_requests") and not any(
            item.get("number") == pr_number for item in run["pull_requests"]):
        raise ValueError("CI run belongs to a different pull request")
    jobs = _json(f"{api}/actions/runs/{run_id}/attempts/{attempt}/jobs?per_page=100", token)
    checks = [job for job in jobs.get("jobs", []) if job.get("name") == "ci"]
    if len(checks) != 1:
        raise ValueError("TEST requires exactly one CI verification job")
    check = checks[0]
    if (check.get("run_id") != run_id or check.get("run_attempt") != attempt
            or check.get("head_sha") != sha or check.get("status") != "completed"
            or check.get("conclusion") != run["conclusion"]):
        raise ValueError("TEST requires the matching completed CI job")
    for step in ("Run selected project items", "Detect rolling test output",
                 "Upload rolling test candidate"):
        matches = [item for item in check.get("steps", []) if item.get("name") == step]
        if (len(matches) != 1 or matches[0].get("status") != "completed"
                or matches[0].get("conclusion") != (
                    run["conclusion"] if step == "Run selected project items" else "success")):
            raise ValueError(f"TEST requires matching CI step result: {step}")
    name = f"cad-test-output-pr-{pr_number}-{run_id}-{attempt}"
    result = _json(f"{api}/actions/runs/{run_id}/artifacts?name={name}&per_page=100", token)
    artifacts = result.get("artifacts", [])
    if result.get("total_count") != 1 or len(artifacts) != 1:
        raise ValueError("TEST requires exactly one artifact from the selected attempt")
    artifact = artifacts[0]
    origin = artifact.get("workflow_run") or {}
    repository_id = (run.get("repository") or {}).get("id")
    if (artifact.get("name") != name or artifact.get("expired") is not False
            or type(artifact.get("id")) is not int or artifact["id"] < 1
            or type(artifact.get("size_in_bytes")) is not int or artifact["size_in_bytes"] < 1
            or type(repository_id) is not int
            or origin.get("id") != run_id or origin.get("head_sha") != sha
            or origin.get("head_branch") != branch
            or origin.get("repository_id") != repository_id
            or origin.get("head_repository_id") != repository_id):
        raise ValueError("TEST artifact identity does not match the requested run")
    return {"source_ref": branch, "source_sha": sha, "run_id": str(run_id),
            "run_number": str(run["run_number"]), "run_attempt": str(attempt),
            "artifact_id": str(artifact["id"])}


def stage_review_candidate(*, publisher: Path, repo: Path, artifact: Path,
                           branch: str, sha: str) -> None:
    """Stage downloaded files without running candidate code or trusting its paths."""
    publisher, repo = publisher.resolve(), repo.resolve()
    if publisher == repo or repo.is_relative_to(publisher) or publisher.is_relative_to(repo):
        raise ValueError("TEST requires a separate candidate checkout")
    for path in (repo / "ci.yml", repo / "build.yml"):
        if path.is_symlink() or not path.is_file():
            raise ValueError("TEST requires regular candidate configuration files")
    status = subprocess.check_output(
        ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=all",
         "--", "ci.yml", "build.yml"], text=True).strip()
    if status or source_sha(repo) != sha:
        raise ValueError("TEST candidate configuration or source changed")
    trusted, project = load_project(publisher), load_project(repo)
    if (project.output_root != trusted.output_root
            or project.models_root != trusted.models_root):
        raise ValueError("TEST candidate paths differ from stable configuration")
    if branch in permanent_branches(trusted):
        raise ValueError("TEST requires a temporary source branch")
    selection = load_build(repo, branch)
    if selection is None or selection.output_scope != "test":
        raise ValueError("TEST requires explicit output.scope: test in matching build.yml")
    output = repo / trusted.output_root
    if output.resolve() != output or output.exists() or output.is_symlink():
        raise ValueError("TEST candidate output directory must not exist before staging")
    artifact = Path(os.path.abspath(artifact))
    if (artifact.resolve() != artifact or not artifact.is_dir()
            or artifact.is_relative_to(repo) or artifact.is_relative_to(publisher)
            or repo.is_relative_to(artifact) or publisher.is_relative_to(artifact)):
        raise ValueError("TEST artifact must be a separate directory")
    plan = artifact / "build-plan.json"
    if plan.is_symlink() or not plan.is_file():
        raise ValueError("TEST artifact requires a regular build plan")
    observed = rolling_source(plan, project)
    if observed != {"exists": "true", "source_ref": branch, "source_sha": sha}:
        raise ValueError("TEST artifact does not match the selected source")
    require_regular_tree(artifact)
    models_root = repo / project.models_root
    require_regular_tree(models_root)
    status = subprocess.check_output(
        ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=all",
         "--", str(project.models_root)], text=True).strip()
    if status:
        raise ValueError("TEST candidate model inputs are not clean")
    # Use the same inventory, dependent expansion, and plan resolver as CI.
    # TEST comes from a temporary DEV PR, whose default verification is baseline.
    models = discover_models(repo, project)
    expanded = expand_model_dependents(selection, models)
    expected = resolve_plan(repo=repo, project=project, models=models,
                            selected_ids=tuple(model.id for model in select(models, expanded.models)),
                            namespace="test", source_ref=branch,
                            verification=selection.verification or "baseline")
    if not expected["models"]:
        raise ValueError("TEST requires at least one selected model")
    # The build adds only verified drawing records to its resolved plan.
    # Recreate them from the downloaded files; do not execute candidate code.
    review = (artifact / MANIFEST).is_file()
    if review:
        ready = [row for row in expected["models"] if (
            artifact / row["commands"]).with_name("preview-ready.json").is_file()]
        attach_drawing_artifacts(artifact, {"models": ready})
    else:
        attach_drawing_artifacts(artifact, expected)
    if json.loads(plan.read_text(encoding="utf-8")) != expected:
        raise ValueError("TEST artifact plan differs from the committed model selection")
    # The plan and completion report describe a successful build, but a
    # transferred artifact can still be incomplete. Reject missing exports
    # before staging, not after publication when Pages reads them.
    results = require_test_review(artifact, expected) if review else None
    for row in expected["models"]:
        if results is not None and results[row["id"]]["build_status"] != "passed":
            continue
        files = [row["commands"], *row["native"].values(),
                 *(item["path"] for item in row["snapshots"])]
        for relative in filter(None, files):
            path = artifact / relative
            if not path.is_file() or path.stat().st_size == 0:
                raise ValueError(f"TEST artifact missing or empty model output: {relative}")
    output.mkdir(parents=True)
    shutil.move(str(artifact), str(output / "test"))
    if test_output(repo, branch) != {"enabled": "true"}:
        raise ValueError("TEST candidate is not explicitly requested")
