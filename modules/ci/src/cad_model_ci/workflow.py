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
from .items import discover_models, select
from .selection import model_selection, verification_mode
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
        full_models=selection.full_models)
    plan = json.loads((scope / "build-plan.json").read_text(encoding="utf-8"))
    require_review_plan_inputs(plan, expected, origin=plan["source_sha"], target=sha)
    return plan


def pages_route(repo: Path, branch: str, base: str, same_repo: bool) -> dict[str, str]:
    project = load_project(repo)
    selection = load_build(repo, branch)
    if project.experimental_branch in (base, branch):
        return {"scope": project.experimental_branch, "rolling": "false"}
    rolling = (base == project.development_branch and same_repo
               and branch not in permanent_branches(project)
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


def pages_dispatch_refs(repo: Path, branch: str) -> tuple[str, ...]:
    """Bootstrap all permanent renderers when MAIN changes the publisher."""
    ref = pages_dispatch_ref(repo, branch)
    if branch != "main":
        return (ref,)
    marker = ".github/workflows/pages-publish.yml"
    current = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "HEAD", "--", marker], text=True).strip()
    if not current:
        return (ref,)
    previous = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "HEAD^1", "--", marker], text=True).strip()
    return (ref,) if previous == current else (ref, "dev", "exp")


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
        for ref in pages_dispatch_refs(repo, os.environ["GITHUB_REF_NAME"]):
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
