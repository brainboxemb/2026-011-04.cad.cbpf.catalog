"""Small, testable workflow adapters. No CAD or publication policy here."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess

from .config import load_build, load_project
from .history import require_exact_history
from .items import discover_models, discover_modules, select
from .selection import model_selection, report_only_selection, verification_mode
from cad_model_build.input_changes import regular_ancestor_changes
from cad_model_build.plan import resolve_plan, source_sha
from cad_model_build.publish import require_regular_tree
from cad_model_build.test_preview import (REUSE, require_reused_review,
                                          require_review_plan_inputs)


def permanent_branches(project):
    return {project.stable_branch, project.development_branch, project.experimental_branch}


def require_permanent_source(repo: Path, *, branch: str, event_sha: str,
                             requested_sha: str = "") -> None:
    """Reject stale dispatches before ordinary CI selects a baseline."""
    project = load_project(repo)
    if branch not in permanent_branches(project):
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
    if branch in permanent_branches(project) or not selection or selection.output_scope != "test":
        return {"enabled": "false"}
    plan = rolling_source(repo / project.output_root / "test/build-plan.json", project)
    if plan["exists"] != "true":
        raise ValueError("Requested rolling test candidate was not built")
    if plan["source_ref"] != branch:
        raise ValueError("Rolling test candidate does not match the checked-out source branch")
    scope = repo / project.output_root / "test"
    sha = source_sha(repo)
    reused = (scope / REUSE).is_file()
    if not reused and plan["source_sha"] != sha:
        raise ValueError("Rolling test candidate does not match the checked-out source")
    original = _require_review_request(repo, project, branch, selection, scope, sha)
    if reused:
        require_reused_review(repo, scope, original, sha)
    return {"enabled": "true"}


def _require_review_request(repo, project, branch, selection, scope, sha):
    """Match the artifact plan to the same committed request used by CI."""
    for name in ("ci.yml", "build.yml"):
        path = repo / name
        if not path.is_file() or path.is_symlink():
            raise ValueError("TEST requires regular committed configuration files")
    require_regular_tree(repo.absolute() / project.models_root)
    require_regular_tree(scope.absolute())
    status = subprocess.check_output(
        ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=all",
         "--", "ci.yml", "build.yml", project.models_root.as_posix()])
    if status:
        raise ValueError("TEST candidate configuration or model inputs are not clean")
    models = discover_models(repo, project)
    selection = model_selection(project, branch, selection, models)
    expected = resolve_plan(
        repo=repo, project=project, models=models,
        selected_ids=tuple(item.id for item in select(models, selection.models)),
        namespace="test", source_ref=branch, source_base_ref=project.development_branch,
        verification=verification_mode(project, branch, selection),
        full_models=selection.full_models, selected_targets=selection.targets)
    plan = json.loads((scope / "build-plan.json").read_text(encoding="utf-8"))
    require_review_plan_inputs(plan, expected, origin=plan["source_sha"], target=sha)
    return plan


def pages_route(repo: Path, branch: str, base: str, same_repo: bool) -> dict[str, str]:
    """Select one durable preview route; TEST output still belongs to PR CI."""
    project = load_project(repo)
    selection = load_build(repo, branch)
    if project.experimental_branch in (base, branch):
        return {"scope": project.experimental_branch, "rolling": "false", "package": "false"}
    package = base == project.development_branch and same_repo
    rolling = (package and branch not in permanent_branches(project)
               and selection is not None and selection.output_scope == "test")
    scope = (project.development_branch if project.development_branch in (base, branch)
             else project.stable_branch)
    return {"scope": scope, "rolling": str(rolling).lower(),
            "package": str(package).lower()}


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
            or ref in permanent_branches(project)):
        raise ValueError("test build plan has no valid temporary source_ref")
    return {"exists": "true", "source_sha": sha, "source_ref": ref}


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


def _publication_refs(repo: Path) -> dict[str, str]:
    """Read the exact refs without fetching generated trees."""
    output = subprocess.check_output(
        ["git", "-C", str(repo), "ls-remote", "--heads", "origin",
         "refs/heads/dev", "refs/heads/build", "refs/heads/gh-pages",
         "refs/heads/release"], text=True, timeout=10)
    refs = {}
    for line in output.splitlines():
        sha, ref = line.split()
        if not re.fullmatch(r"[0-9a-f]{40}", sha) or ref in refs:
            raise ValueError("invalid publication ref response")
        refs[ref] = sha
    return refs


def _pages_api(repository: str, suffix: str, *, raw: bool = False):
    command = ["gh", "api"]
    if raw:
        command.extend(["-H", "Accept: application/vnd.github.raw+json"])
    return json.loads(subprocess.check_output(
        [*command, f"repos/{repository}/{suffix}"], text=True, timeout=10))


def report_only_pages_current(repo: Path, branch: str, *, event: str,
                              repository: str, actor: str = "", requested_sha: str = "") -> bool:
    """Skip a DEV render only when the deployed inputs are demonstrably unchanged."""
    merge_dispatch = event == "workflow_dispatch" and actor == "github-actions[bot]"
    if (branch != "dev" or not (event == "push" or merge_dispatch)
            or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)):
        return False

    def report_changes(ancestor, target):
        return report_only_selection(
            branch=branch, changes=regular_ancestor_changes(repo, ancestor, target),
            modules=modules, models=models) is not None

    try:
        project = load_project(repo)
        if project.development_branch != branch or project.build_branch != "build":
            return False
        target = source_sha(repo)
        if merge_dispatch and requested_sha != target:
            return False
        parent = subprocess.check_output(
            ["git", "-C", str(repo), "rev-parse", "HEAD^1"], text=True).strip()
        modules = discover_modules(repo, project)
        models = discover_models(repo, project)
        # Cheap rejection of non-report pushes, before querying publication.
        if not report_changes(parent, target):
            return False
        refs = _publication_refs(repo)
        if (refs.get("refs/heads/dev") != target or "refs/heads/release" in refs
                or not {"refs/heads/build", "refs/heads/gh-pages"} <= refs.keys()):
            return False
        pages = refs["refs/heads/gh-pages"]
        receipt = _pages_api(repository, f"contents/dev/pages-build.json?ref={pages}",
                             raw=True)
        renderer = receipt["renderer_commit"]
        if (receipt.get("schema") != 1 or receipt.get("namespace") != branch
                or receipt.get("build_commit") != refs["refs/heads/build"]
                or receipt.get("release_commit", "missing") is not None
                or receipt.get("source_commit") != receipt.get("plan_source_sha")
                or not isinstance(renderer, str)
                or not re.fullmatch(r"[0-9a-f]{40}", renderer)
                or not re.fullmatch(r"[0-9a-f]{40}", receipt["source_commit"])
                or not re.fullmatch(r"[0-9a-f]{64}", receipt["plan_sha256"])
                or not report_changes(renderer, target)):
            return False
        runs = _pages_api(repository, f"actions/runs?branch=gh-pages&head_sha={pages}&per_page=30")
        deployments = [
            run for run in runs["workflow_runs"]
            if run.get("path") == "dynamic/pages/pages-build-deployment"
            and run.get("head_sha") == pages and run.get("head_branch") == "gh-pages"
        ]
        if not deployments:
            return False
        latest = max(deployments, key=lambda run: run["id"])
        if latest.get("status") != "completed" or latest.get("conclusion") != "success":
            return False
        # A concurrent source/build/Pages update is not proof of unchanged inputs.
        if _publication_refs(repo) != refs:
            return False
        print(f"Skip Pages: report-only DEV change; deployed renderer {renderer}, "
              f"build {receipt['build_commit']}, deployment {latest['id']}.", flush=True)
        return True
    except (OSError, ValueError, TypeError, KeyError, AttributeError,
            subprocess.SubprocessError):
        print("Pages publication proof unavailable; dispatch normally.", flush=True)
        return False


def pages_dispatch_refs(repo: Path, branch: str) -> tuple[str, ...]:
    """Dispatch the accepted source lane; refresh all lanes on a writer change."""
    if branch not in {"main", "dev", "exp"}:
        raise ValueError("Pages dispatch requires a permanent source")
    if branch != "main":
        return (branch,)
    marker = ".github/workflows/pages-publish.yml"
    current = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "HEAD", "--", marker], text=True).strip()
    if not current:
        raise ValueError("MAIN lacks the trusted Pages publisher workflow")
    previous = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "HEAD^1", "--", marker], text=True).strip()
    return (branch,) if previous == current else (branch, "dev", "exp")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("test-output", "pages-route",
                                            "rolling-source", "qualification-summary",
                                            "permanent-source", "source-history",
                                            "qualified-source", "dispatch-pages"))
    parser.add_argument("--sha")
    args = parser.parse_args(argv)
    repo = Path.cwd()
    branch = os.environ.get("GITHUB_HEAD_REF", "")
    if args.command == "dispatch-pages":
        permanent = os.environ["GITHUB_REF_NAME"]
        if report_only_pages_current(repo, permanent,
                                     event=os.environ.get("GITHUB_EVENT_NAME", ""),
                                     repository=os.environ.get("GITHUB_REPOSITORY", ""),
                                     actor=os.environ.get("GITHUB_ACTOR", ""),
                                     requested_sha=os.environ.get("REQUESTED_SOURCE_SHA", "")):
            return
        for ref in pages_dispatch_refs(repo, permanent):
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
    if args.command == "test-output":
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
