"""Locate and reuse an existing successful TEST candidate, not a second cache."""

from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import quote

from cad_model_build.input_changes import review_presentation_changes
from cad_model_build.plan import source_sha
from cad_model_build.test_preview import REUSE, require_reused_review

from .history import _json, require_exact_history
from .selection import changed_selection


def _prior_runs(repository, branch, review, current_run, token):
    url = (f"https://api.github.com/repos/{repository}/actions/workflows/ci.yml/runs"
           f"?branch={quote(branch, safe='')}&event=pull_request&status=success&per_page=20")
    owner = repository.split("/", 1)[0].casefold()
    for run in _json(url, token).get("workflow_runs", []):
        if (run.get("id") == current_run or run.get("head_branch") != branch
                or run.get("path") != ".github/workflows/ci.yml"
                or run.get("event") != "pull_request"
                or run.get("status") != "completed" or run.get("conclusion") != "success"
                or (run.get("repository") or {}).get("full_name") != repository
                or (run.get("head_repository") or {}).get("full_name") != repository
                or str((run.get("actor") or {}).get("login", "")).casefold() != owner
                or not re.fullmatch(r"[0-9a-f]{40}", str(run.get("head_sha")))
                or any(type(run.get(key)) is not int or run[key] < 1
                       for key in ("id", "run_number", "run_attempt"))):
            continue
        if run.get("pull_requests") and not any(
                item.get("number") == review for item in run["pull_requests"]):
            continue
        yield run


def reuse_review(repo, project, branch, selection, modules, models, selected_models):
    """Reuse only an owner-authorized same-review build with identical inputs.

    On missing or rejected evidence, leave no staged output and run the
    existing requested tasks. Never issue new permanent verification proof.
    """
    if (os.environ.get("GITHUB_EVENT_NAME") != "pull_request"
            or selection.output_scope != "test" or "build" not in selection.tasks
            or not selected_models or branch in (project.development_branch,
                                                project.stable_branch,
                                                project.experimental_branch)):
        return False
    try:
        repository = os.environ["GITHUB_REPOSITORY"]
        token = os.environ["GH_TOKEN"]
        current_run = int(os.environ["GITHUB_RUN_ID"])
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        pr = event["pull_request"]
        review = pr["number"]
        target = source_sha(repo)
        owner = repository.split("/", 1)[0].casefold()
        if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)
                or type(review) is not int or review < 1
                or pr["head"]["repo"]["full_name"] != repository
                or pr["base"]["repo"]["full_name"] != repository
                or pr["base"]["ref"] != project.development_branch
                or pr["head"]["ref"] != branch or pr["head"]["sha"] != target
                or pr["user"]["login"].casefold() != owner):
            return False
        destination = repo / project.output_root / "test"
        if destination.exists():
            return False
        runs = list(_prior_runs(repository, branch, review, current_run, token))
        if not runs:
            return False
        require_exact_history(repo, target)
        for run in runs:
            prior = run["head_sha"]
            paths = review_presentation_changes(repo, prior, target, models)
            if paths is None:
                continue
            impact = changed_selection(branch=branch, paths=paths, modules=modules, models=models)
            if impact.models != () or impact.modules not in ((), ("pages",)):
                continue
            # The exact request is unchanged by the proven diff. All software
            # tests requested by it succeeded in the original CI workflow.
            destination.parent.mkdir(parents=True, exist_ok=True)
            try:
                with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
                    staged = Path(temp) / "candidate"
                    name = f"cad-review-output-pr-{review}-{run['id']}-{run['run_attempt']}"
                    subprocess.run(["gh", "run", "download", str(run["id"]),
                                    "--repo", repository, "--name", name,
                                    "--dir", str(staged)], check=True,
                                   capture_output=True, text=True)
                    plan = json.loads((staged / "build-plan.json").read_text())
                    if ((staged / REUSE).exists() or plan.get("source_sha") != prior
                            or plan.get("source_ref") != branch
                            or plan.get("verification") != selection.verification
                            or {row["owner"] for row in plan["models"]}
                               != {model.id for model in selected_models}
                            or (selection.targets is not None
                                and {row["id"] for row in plan["models"]}
                                != set(selection.targets))):
                        continue
                    origin = {"source_sha": prior, "review": review, "run": {
                        "id": run["id"], "number": run["run_number"],
                        "attempt": run["run_attempt"]}}
                    (staged / REUSE).write_text(json.dumps(origin, indent=2) + "\n")
                    require_reused_review(repo, staged, plan, target)
                    staged.rename(destination)
                print(f"TEST presentation only: reuse successful CAD source {prior}, "
                      f"CI run {run['id']} attempt {run['run_attempt']}. "
                      "No software tests or CAD build executed.", flush=True)
                return True
            except (OSError, ValueError, TypeError, KeyError, AttributeError,
                    RuntimeError, subprocess.SubprocessError) as exc:
                print(f"Earlier TEST artifact not reusable: {exc}", flush=True)
    except (OSError, ValueError, TypeError, KeyError, AttributeError,
            RuntimeError, subprocess.SubprocessError) as exc:
        print(f"TEST reuse unavailable: {exc}", flush=True)
    return False
