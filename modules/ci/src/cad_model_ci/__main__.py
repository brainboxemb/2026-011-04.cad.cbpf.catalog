"""CLI entrypoint for project CI."""

from __future__ import annotations

import argparse
from dataclasses import replace
import os
import json
import subprocess
from pathlib import Path

from .config import current_branch, full_selection, load_build, load_project
from .history import (changed_paths, exact_pr_changes, last_successful_dev_sha,
                      successful_qualification_shas, toolchain_pin_update)
from .items import discover_models, discover_modules, select
from .project_descriptors import validate_project_descriptors
from .promotion import (retain_dev_qualification, retain_full_dev_candidate, retain_full_publication,
                        retain_reused_main_output, retain_reused_promotion,
                        reusable_dev_qualification, reusable_main_output,
                        reusable_promotion, write_receipt)
from .runner import execute
from .workflow_evidence import mark_review_reuse, record_selection
from .review_reuse import reuse_review
from .selection import (changed_selection, model_selection, report_only_selection,
                        reviewed_target_selection, verification_mode)


def _selection(repo, project, branch, modules, models):
    event = os.environ.get("GITHUB_EVENT_NAME", "")
    base = os.environ.get("GITHUB_BASE_REF", "")

    experimental = project.experimental_branch
    if branch == experimental and event == "pull_request" and base != experimental:
        raise ValueError("EXP cannot be promoted; reproduce accepted changes on DEV")
    if base == experimental and branch in {project.stable_branch, project.development_branch}:
        raise ValueError("EXP changes require a temporary branch")

    if branch == project.stable_branch:
        return replace(full_selection(branch), reason="stable-full")

    permanent = {
        project.stable_branch,
        project.development_branch,
    }

    if (
        event == "pull_request"
        and branch in permanent
        and base in permanent
    ):
        return replace(full_selection(branch), reason="permanent-promotion")

    if (
        branch == project.development_branch
        and event in {"push", "workflow_dispatch"}
    ):
        token = os.environ.get("GH_TOKEN", "")
        repository = os.environ.get("GITHUB_REPOSITORY", "")
        target = os.environ.get("GITHUB_SHA", "")
        run_id = os.environ.get("GITHUB_RUN_ID", "")
        if not all((token, repository, target, run_id.isdigit())):
            return replace(full_selection(branch), reason="missing-history-context")

        baseline = last_successful_dev_sha(
            repository=repository,
            branch=branch,
            token=token,
            current_run_id=int(run_id),
            target_sha=target,
        )
        if baseline is None:
            return replace(full_selection(branch), reason="no-successful-baseline")

        paths = changed_paths(repo, baseline, target)
        if paths is None:
            return replace(full_selection(branch), reason="history-unavailable")

        impact = changed_selection(
            branch=branch,
            paths=paths,
            modules=modules,
            models=models,
        )
        reviewed, reason = reviewed_target_selection(
            repo, project, branch, impact, models, paths=paths,
            baseline=baseline, target=target, repository=repository, token=token)
        return (reviewed if reviewed is not None else
                replace(impact, reason=f"changed-impact: {reason}", baseline_sha=baseline))

    experimental_work = branch == experimental or base == experimental
    # The request persists after a temporary-to-EXP squash merge.
    selection = load_build(repo, experimental if experimental_work else branch)
    if experimental_work:
        if (selection is None or selection.modules is None or selection.models is None
                or selection.targets is not None
                or selection.output_scope is not None):
            raise ValueError("EXP requires explicit module/model selection and no rolling TEST request")
        if ("test" in selection.tasks) != bool(selection.modules):
            raise ValueError("EXP requires selected modules exactly when the test task is enabled")
        if ("build" in selection.tasks) != bool(selection.models):
            raise ValueError("EXP requires selected models exactly when the build task is enabled")
        if "build" in selection.tasks and selection.verification not in ("full", "regression"):
            raise ValueError("EXP model builds require full or regression verification")
        active = {model.id for model in models if model.process}
        if "build" in selection.tasks and (len(active) != 1 or set(selection.models) != active):
            raise ValueError("EXP CAD builds require exactly one active and selected model owner")
        return replace(selection, branch=branch)
    if (selection is None and event == "pull_request"
            and base == project.development_branch and branch.startswith("docs/")):
        changes = exact_pr_changes(
            repo, branch=branch, base=base,
            repository=os.environ.get("GITHUB_REPOSITORY", ""),
            event_path=os.environ.get("GITHUB_EVENT_PATH", ""))
        report = report_only_selection(
            branch=branch, changes=changes, modules=modules, models=models)
        if report is not None:
            print("Report-only PR: exact regular Markdown changes; "
                  "CI and Pages tests, no CAD build.", flush=True)
            return report
        print("Report-only PR proof unavailable or mixed changes; full fallback.",
              flush=True)
    return selection or full_selection(branch)


def qualification_selection(repo, project, branch, modules, models, *, scope, source_sha):
    """Select from a successful regression ancestor, never a build baseline.

    A cancelled or failed regression cannot advance this chain. A new run
    covers the union of changes since the newest available qualified ancestor.
    Missing/unsafe history conservatively falls back to the full catalog.
    """
    if scope == "full":
        return full_selection(branch), None, "explicit-full"
    token = os.environ.get("GH_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    run_id = os.environ.get("GITHUB_RUN_ID", "")
    if not all((token, repository, run_id.isdigit())):
        return full_selection(branch), None, "missing-history-context"
    try:
        candidates = successful_qualification_shas(
            repository=repository, branch=project.development_branch,
            token=token, current_run_id=int(run_id))
    except (OSError, ValueError):
        return full_selection(branch), None, "history-unavailable"
    for baseline in candidates:
        paths = changed_paths(repo, baseline, source_sha)
        if paths is not None:
            if project.forge.snapshot and toolchain_pin_update(repo, baseline, source_sha, paths):
                return replace(full_selection(branch), verification="regression"), baseline, "toolchain-regression"
            impact = changed_selection(branch=branch, paths=paths, modules=modules,
                                       models=models)
            reviewed, reason = reviewed_target_selection(
                repo, project, branch, impact, models, paths=paths,
                baseline=baseline, target=source_sha, repository=repository, token=token)
            if reviewed is not None:
                return reviewed, baseline, "accepted-target-request"
            return replace(impact, reason=f"changed-impact: {reason}",
                           baseline_sha=baseline), baseline, "changed-impact"
    return full_selection(branch), None, "no-qualified-ancestor"


def _output_namespace(project, branch: str, selection) -> str:
    if project.experimental_branch in (branch, os.environ.get("GITHUB_BASE_REF", "").strip()):
        return project.experimental_branch

    if selection.output_scope == "test":
        return "test"

    permanent = {
        project.stable_branch,
        project.development_branch,
    }
    base = os.environ.get("GITHUB_BASE_REF", "").strip()
    if base in permanent:
        return base
    if branch in permanent:
        return branch
    return project.development_branch


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--qualification", action="store_true",
                        help="independent full or impacted DEV verification")
    parser.add_argument("--qualification-scope", choices=("full", "impacted"),
                        default="full", help="regression scope (default: full)")
    args = parser.parse_args(argv)
    if args.qualification_scope != "full" and not args.qualification:
        parser.error("--qualification-scope requires --qualification")
    repo = Path.cwd()
    project = load_project(repo)
    branch = current_branch(repo)
    if branch == project.experimental_branch and args.qualification:
        parser.error("EXP uses build.yml; independent DEV qualification is not available")

    modules = discover_modules(repo, project)
    models = discover_models(repo, project)
    validate_project_descriptors(repo, models)
    if args.qualification:
        source_sha = subprocess.check_output(
            ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
        initial, baseline, reason = qualification_selection(
            repo, project, branch, modules, models,
            scope=args.qualification_scope, source_sha=source_sha)
    else:
        initial = _selection(repo, project, branch, modules, models)
    selection = model_selection(
        project, branch, initial, models, qualification=args.qualification,
    )

    if "build" in selection.tasks:
        selection = replace(selection, verification=verification_mode(
            project, branch, selection, qualification=args.qualification))

    selected_modules = select(modules, selection.modules)
    selected_models = select(models, selection.models)
    reused_dev = None
    reused = None
    reused_output = None
    if (not args.qualification and project.forge.snapshot
            and branch == project.development_branch
            and os.environ.get("GITHUB_EVENT_NAME") == "pull_request"
            and os.environ.get("GITHUB_BASE_REF") == project.stable_branch):
        reused_dev, reuse_reason = reusable_dev_qualification(
            repo, project, selected_modules, selected_models)
        if reused_dev is not None:
            selection = replace(selection, verification="baseline")
        print(json.dumps({"promotion_verification": selection.verification,
                          "reason": reuse_reason, "reused": reused_dev}), flush=True)
    if (not args.qualification and project.forge.snapshot
            and branch == project.stable_branch
            and os.environ.get("GITHUB_EVENT_NAME") in {"push", "workflow_dispatch"}):
        reused, reason = reusable_promotion(repo, project, selected_modules, selected_models)
        output_reason = "no-complete-promotion-proof"
        if reused is not None:
            selection = replace(selection, verification="baseline")
            reused_output, output_reason = reusable_main_output(repo, project, selected_models, reused)
            if reused_output is not None:
                selection = replace(selection, tasks=("test",), models=())
                selected_models = ()
            elif output_reason == "published-main-runtime-changed":
                # We observed a new image, so the earlier full proof no
                # longer establishes the design on the current runtime.
                selection = replace(selection, verification="full")
                reason = "promotion-runtime-changed"
                reused = None
        decision = {"verification": "reuse-pending" if reused_output is not None else selection.verification,
                    "reason": reason,
                    "reused": reused, "publication_reason": output_reason,
                    "reused_publication": None}
        path = repo / project.output_root / "stable-publication-verification.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(decision, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(decision, indent=2), flush=True)
    if args.qualification:
        evidence = {
            "source_sha": source_sha,
            "baseline_sha": baseline,
            "requested_scope": args.qualification_scope,
            "reason": reason,
            "verification": selection.verification,
            "full_models": list(selection.full_models),
            "modules": [item.id for item in selected_modules],
            "models": [item.id for item in selected_models],
            "targets": list(selection.targets) if selection.targets is not None else None,
            "request_source_sha": selection.request_source_sha,
            "review_pr": selection.review_pr,
        }
        path = repo / project.output_root / "qualification-selection.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(evidence, indent=2), flush=True)

    namespace = _output_namespace(project, branch, selection)
    record_selection(repo, initial, selection, selected_modules, selected_models,
                     namespace=namespace, qualification=args.qualification,
                     reason=selection.reason or (reason if args.qualification else None),
                     baseline=baseline if args.qualification else selection.baseline_sha)
    if not args.qualification and namespace == "test" and reuse_review(
            repo, project, branch, selection, modules, models, selected_models):
        mark_review_reuse(repo)
        return
    output = project.output_root / namespace if "build" in selection.tasks and selected_models else "none"
    print(f"Tasks: {', '.join(selection.tasks)}; output: {output}", flush=True)
    print("Software tests: " + (", ".join(item.id for item in selected_modules)
                                if "test" in selection.tasks and selected_modules else "none"), flush=True)
    print("Model owners: " + (", ".join(item.id for item in selected_models)
                              if "build" in selection.tasks and selected_models else "none"), flush=True)
    if selection.targets is not None:
        print("CAD targets: " + ", ".join(selection.targets), flush=True)
    print("Model verification: " + (selection.verification
                                    if "build" in selection.tasks and selected_models else "not run"), flush=True)
    execute(
        repo=repo,
        project=project,
        selection=selection,
        namespace=namespace,
        modules=selected_modules,
        models=selected_models,
        qualification=args.qualification,
    )
    if branch == project.experimental_branch:
        return
    if args.qualification:
        retain_dev_qualification(repo, project, branch, selection, selected_modules, selected_models)
    else:
        write_receipt(repo, project, branch, selection, selected_modules, selected_models,
                      reused_dev=reused_dev)
        if reused_output is not None:
            retain_reused_main_output(repo, project, reused, reused_output)
            decision = {**decision, "verification": "reused",
                        "reused_publication": reused_output}
            path.write_text(json.dumps(decision, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(decision, indent=2), flush=True)
        elif reused is not None:
            retain_reused_promotion(repo, project, reused)
        retain_full_publication(repo, project, branch, selection, selected_modules, selected_models)
        retain_full_dev_candidate(repo, project, branch, selection, selected_modules,
                                  selected_models, namespace)


if __name__ == "__main__":
    main()
