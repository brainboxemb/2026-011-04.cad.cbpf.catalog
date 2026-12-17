"""Small, testable workflow adapters. No CAD or publication policy here."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

from .config import load_build, load_project
from .history import _json, require_exact_history
from cad_model_build.drawing_artifacts import attach_drawing_artifacts
from cad_model_build.plan import resolve_plan, source_sha
from cad_model_build.publish import require_regular_tree

from .items import discover_models, select
from .selection import expand_model_dependents


def _permanent_branches(project):
    return {project.stable_branch, project.development_branch, project.experimental_branch}


def require_permanent_source(repo: Path, *, branch: str, event_sha: str,
                             requested_sha: str = "") -> None:
    """Reject stale dispatches before ordinary CI selects a baseline."""
    project = load_project(repo)
    if branch not in _permanent_branches(project):
        raise ValueError("ordinary source CI requires a configured permanent branch")
    expected = requested_sha or event_sha
    if not re.fullmatch(r"[0-9a-f]{40}", expected) or expected != event_sha:
        raise ValueError("requested source does not match workflow event revision")
    if source_sha(repo) != expected:
        raise ValueError("checked-out source does not match workflow revision")
    ref = f"refs/heads/{branch}"
    remote = subprocess.check_output(
        ["git", "-C", str(repo), "ls-remote", "--heads", "origin", ref],
        text=True,
    ).split()
    if remote != [expected, ref]:
        raise ValueError(f"permanent source ref moved or is stale: {branch}, expected {expected}")
    print(f"Verified permanent source: {branch} {expected}", flush=True)


def prepare_source_history(repo: Path, source: str) -> None:
    """Preserve the immutable checkout while retrieving its ancestry."""
    if not re.fullmatch(r"[0-9a-f]{40}", source) or source_sha(repo) != source:
        raise ValueError("checked-out source does not match workflow revision")
    require_exact_history(repo, source)


def require_qualified_source(repo: Path, *, branch: str, source: str,
                             dispatch_sha: str) -> str:
    """Prove that the requested immutable source was in the dispatched DEV history."""
    project = load_project(repo)
    if branch != project.development_branch:
        raise ValueError("qualification requires the configured development branch")
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (source, dispatch_sha)):
        raise ValueError("qualification requires exact source and dispatch SHAs")
    if source_sha(repo) != source:
        raise ValueError("qualified source differs from checkout")
    require_exact_history(repo, source, dispatch_sha)
    result = subprocess.run(
        ["git", "-C", str(repo), "merge-base", "--is-ancestor", source, dispatch_sha],
        capture_output=True)
    if result.returncode:
        raise ValueError("qualified source is not an ancestor of dispatched DEV")
    return f"Qualified source: `{source}`\nDispatch ref head: `{dispatch_sha}`\n"


def test_output(repo: Path, branch: str) -> dict[str, str]:
    project = load_project(repo)
    selection = load_build(repo, branch)
    if branch in _permanent_branches(project) or not selection or selection.output_scope != "test":
        return {"enabled": "false"}
    plan = rolling_source(repo / project.output_root / "test/build-plan.json", project)
    if plan["exists"] != "true":
        raise ValueError("Requested rolling test candidate was not built")
    if plan["source_ref"] != branch or plan["source_sha"] != source_sha(repo):
        raise ValueError("Rolling test candidate does not match the checked-out source")
    return {"enabled": "true"}


def pages_route(repo: Path, branch: str, base: str, same_repo: bool) -> dict[str, str]:
    project = load_project(repo)
    selection = load_build(repo, branch)
    if project.experimental_branch in (base, branch):
        return {"scope": project.experimental_branch, "rolling": "false"}
    rolling = (base == project.development_branch and same_repo
               and branch not in _permanent_branches(project)
               and selection is not None and selection.output_scope == "test")
    scope = (project.development_branch if project.development_branch in (base, branch)
             else project.stable_branch)
    return {"scope": scope, "rolling": str(rolling).lower()}


def rolling_source(plan: Path, project) -> dict[str, str]:
    if not plan.is_file() or not plan.stat().st_size:
        return {"exists": "false"}
    data = json.loads(plan.read_text(encoding="utf-8"))
    if (data.get("schema") != 1 or data.get("namespace") != "test"
            or data.get("publication_previews", True) is not True):
        raise ValueError("Invalid rolling test build scope")
    sha, ref = data.get("source_sha"), data.get("source_ref")
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("test build plan has no exact source_sha")
    if (not isinstance(ref, str) or not ref or "\n" in ref or "\r" in ref
            or ref in _permanent_branches(project)):
        raise ValueError("test build plan has no valid temporary source_ref")
    return {"exists": "true", "source_sha": sha, "source_ref": ref}


def review_request(*, project, repository: str, token: str, pr_number: int,
                   run_id: int, attempt: int, sha: str) -> dict[str, str]:
    """Resolve an explicitly selected successful PR run and its exact artifact.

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
            or branch in _permanent_branches(project)):
        raise ValueError("TEST requires a current open same-repository DEV PR")
    if (workflow.get("path") != ".github/workflows/ci.yml"
            or type(workflow.get("id")) is not int
            or run.get("workflow_id") != workflow["id"]
            or run.get("path") != workflow["path"]
            or run.get("id") != run_id or run.get("run_attempt") != attempt
            or type(run.get("run_number")) is not int or run["run_number"] < 1
            or run.get("event") != "pull_request"
            or run.get("status") != "completed" or run.get("conclusion") != "success"
            or run.get("head_branch") != branch or run.get("head_sha") != sha
            or (run.get("repository") or {}).get("full_name") != repository
            or (run.get("head_repository") or {}).get("full_name") != repository):
        raise ValueError("TEST requires the exact successful current CI run attempt")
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
            or check.get("conclusion") != "success"):
        raise ValueError("TEST requires a successful CI verification job")
    for step in ("Run selected project items", "Detect rolling test output",
                 "Upload rolling test candidate"):
        matches = [item for item in check.get("steps", []) if item.get("name") == step]
        if (len(matches) != 1 or matches[0].get("status") != "completed"
                or matches[0].get("conclusion") != "success"):
            raise ValueError(f"TEST requires successful CI step: {step}")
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
    if branch in _permanent_branches(trusted):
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
    attach_drawing_artifacts(artifact, expected)
    if json.loads(plan.read_text(encoding="utf-8")) != expected:
        raise ValueError("TEST artifact plan differs from the committed model selection")
    # The plan and completion report describe a successful build, but a
    # transferred artifact can still be incomplete. Reject missing exports
    # before staging, not after publication when Pages reads them.
    for row in expected["models"]:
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


def qualification_summary(path: Path) -> str:
    if not path.is_file():
        return ""
    data = json.loads(path.read_text(encoding="utf-8"))
    models, modules = data.get("models", []), data.get("modules", [])
    return ("\n### Qualification selection\n\n"
            f"- Source: `{data.get('source_sha')}`\n"
            f"- Baseline: `{data.get('baseline_sha') or 'none'}`\n"
            f"- Scope: {data.get('requested_scope')} ({data.get('reason')})\n"
            f"- Verification: {data.get('verification', 'full')}\n"
            f"- Full-test overrides: {', '.join(data.get('full_models', [])) or 'none'}\n"
            f"- Modules: {', '.join(modules) or 'none'}\n"
            f"- Model owners ({len(models)}): {', '.join(models) or 'none'}\n")


def pages_dispatch_ref(repo: Path, branch: str) -> str:
    """Keep the legacy MAIN route until the new publisher reaches MAIN."""
    if branch not in {"main", "dev", "exp"}:
        raise ValueError("Pages dispatch requires a permanent source")
    if branch == "main":
        return branch
    subprocess.run(["git", "-C", str(repo), "fetch", "--no-tags",
                    "--no-recurse-submodules", "origin", "refs/heads/main"],
                   check=True)
    marker = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "FETCH_HEAD", "--",
         ".github/workflows/pages-publish.yml"], text=True).strip()
    return branch if marker else "main"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("test-output", "pages-route",
                                            "rolling-source", "qualification-summary",
                                            "review-request", "stage-review-candidate",
                                            "permanent-source", "source-history",
                                            "qualified-source", "dispatch-pages"))
    parser.add_argument("--pr", type=int)
    parser.add_argument("--run", type=int)
    parser.add_argument("--attempt", type=int)
    parser.add_argument("--sha")
    parser.add_argument("--candidate-repo", type=Path)
    parser.add_argument("--artifact", type=Path)
    parser.add_argument("--branch")
    args = parser.parse_args(argv)
    repo = Path.cwd()
    branch = os.environ.get("GITHUB_HEAD_REF", "")
    if args.command == "dispatch-pages":
        ref = pages_dispatch_ref(repo, os.environ["GITHUB_REF_NAME"])
        subprocess.run(["gh", "workflow", "run", "pages.yml", "--ref", ref], check=True)
        return
    if args.command == "source-history":
        prepare_source_history(repo, args.sha or "")
        return
    if args.command == "qualified-source":
        print(require_qualified_source(repo, branch=os.environ["GITHUB_REF_NAME"],
                                       source=args.sha or "", dispatch_sha=os.environ["GITHUB_SHA"]),
              end="")
        return
    if args.command == "permanent-source":
        require_permanent_source(repo, branch=os.environ["GITHUB_REF_NAME"],
                                 event_sha=os.environ["GITHUB_SHA"],
                                 requested_sha=args.sha or "")
        prepare_source_history(repo, os.environ["GITHUB_SHA"])
        return
    if args.command == "review-request":
        outputs = review_request(project=load_project(repo),
                                 repository=os.environ["GITHUB_REPOSITORY"],
                                 token=os.environ["GH_TOKEN"], pr_number=args.pr,
                                 run_id=args.run, attempt=args.attempt, sha=args.sha or "")
    elif args.command == "stage-review-candidate":
        if not all((args.candidate_repo, args.artifact, args.branch, args.sha)):
            parser.error("stage-review-candidate needs candidate repo, artifact, branch and SHA")
        stage_review_candidate(publisher=repo, repo=args.candidate_repo,
                               artifact=args.artifact, branch=args.branch, sha=args.sha)
        return
    elif args.command == "test-output":
        outputs = test_output(repo, branch)
    elif args.command == "pages-route":
        outputs = pages_route(repo, branch, os.environ.get("GITHUB_BASE_REF", ""),
                              os.environ["PR_HEAD_REPO"] == os.environ["GITHUB_REPOSITORY"])
    elif args.command == "rolling-source":
        outputs = rolling_source(repo / "prepared-build/test/build-plan.json", load_project(repo))
    else:
        print(qualification_summary(repo / "build/qualification-selection.json"), end="")
        return
    for key, value in outputs.items():
        print(f"{key}={value}")


if __name__ == "__main__":
    main()
