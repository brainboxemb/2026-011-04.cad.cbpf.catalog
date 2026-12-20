"""Translate Git changes into module/model execution selections."""

from __future__ import annotations

from dataclasses import replace
from fnmatch import fnmatchcase
import os
import re

from .config import BuildSelection, ConfigError, full_selection, load_build, _mapping
from .history import reviewed_merge_head
from cad_model_build.config import BuildConfigError, ModelConfig
from cad_model_build.plan import resolve_targets
from cad_model_build.input_changes import (InputChange, is_change_report, is_model_presentation,
                                           regular_ancestor_changes)

from .items import PythonModule


def _matches(path: str, patterns: tuple[str, ...]) -> bool:
    return any(fnmatchcase(path, pattern) for pattern in patterns)


_REVIEW = re.compile(r"docs/dhf/history/reviews/(?:README|[a-z0-9][a-z0-9-]*)\.md")


def report_only_selection(
    *,
    branch: str,
    changes: tuple[InputChange, ...] | None,
    modules: tuple[PythonModule, ...],
    models: tuple[ModelConfig, ...],
) -> BuildSelection | None:
    """Select documentation checks only for proven, unwatched report paths."""
    if not changes:
        return None
    for change in changes:
        path = change.path
        if not (is_change_report(path) or _REVIEW.fullmatch(path)
                or path == "docs/notes/plan.md"):
            return None
        # A declared dependency overrides the document's ordinary role.
        if any(_matches(path, item.watch) for item in (*modules, *models)):
            return None
    required = ("ci",)
    if not set(required) <= {module.id for module in modules}:
        return None
    return BuildSelection(branch=branch, modules=required, models=(), tasks=("test",),
                          reason="report-only")


def _local_verification_change(path: str, model: ModelConfig) -> bool:
    """Only owner-local test contracts and their documentation are non-exported.

    The first watch pattern is always the discovered owner's directory.
    An explicit watch outside that directory remains a conservative impact.
    Unknown files, STEP artifacts and source/config changes also propagate.
    """
    if not model.watch or not _matches(path, (model.watch[0],)):
        return False
    # Verification helpers and reports never enter the CAD import path.
    if path.startswith(model.watch[0].removesuffix("**") + "verify/"):
        return True
    # Recognize deletions of historical sidecars during layout migration.
    return (path.endswith((".expected.json", ".expected.yml", ".verify.py"))
            or path.rsplit("/", 1)[-1] in {"verification.md", "qualification.md"})


def changed_selection(
    *,
    branch: str,
    paths: tuple[str, ...],
    modules: tuple[PythonModule, ...],
    models: tuple[ModelConfig, ...],
) -> BuildSelection:
    if "ci.yml" in paths:
        return full_selection(branch)

    # A parked owner's configuration can remove public variants. Merely
    # skipping its CAD work leaves the durable DEV inventory unchanged,
    # including the obsolete variants. Rebuild the remaining active catalog
    # through the ordinary publication gate. Parked source edits still skip.
    for model in models:
        if (not model.process and model.watch
                and model.watch[0].removesuffix("**") + "ci.yml" in paths):
            return full_selection(branch)

    selected_modules: set[str] = set()
    selected_models: set[str] = set()
    propagate_models: set[str] = set()

    for module in modules:
        if not any(_matches(path, module.watch) for path in paths):
            continue
        if module.impact == "full":
            return full_selection(branch)
        selected_modules.add(module.id)
        if module.impact == "models":
            selected_models.update(
                model.id for model in models if model.process
            )
            propagate_models.update(selected_models)

    for model in models:
        if not model.process:
            continue
        matches = [path for path in paths if _matches(path, model.watch)
                   and not is_model_presentation(path, models)]
        if matches:
            selected_models.add(model.id)
            if any(not _local_verification_change(path, model) for path in matches):
                propagate_models.add(model.id)

    return BuildSelection(
        branch=branch,
        modules=tuple(sorted(selected_modules)),
        models=tuple(sorted(selected_models)),
        tasks=("test", "build"),
        propagate_models=tuple(sorted(propagate_models)),
    )


def expand_model_dependents(
    selection: BuildSelection,
    models: tuple[ModelConfig, ...],
) -> BuildSelection:
    """Close an explicit model selection over downstream dependents."""
    if selection.models is None:
        return selection

    selected = set(selection.models)
    unknown = selected - {model.id for model in models}
    if unknown:
        raise ConfigError(f"unknown model(s): {', '.join(sorted(unknown))}")
    impacted = (set(selected) if selection.propagate_models is None
                else set(selection.propagate_models))
    if not impacted <= selected:
        raise ConfigError("downstream impact seeds must be selected models")
    changed = True
    while changed:
        changed = False
        for model in models:
            if model.id in impacted or not model.process:
                continue
            if any(dependency in impacted for dependency in model.dependencies):
                impacted.add(model.id)
                changed = True

    ordered = tuple(model.id for model in models if model.id in selected | impacted)
    return replace(selection, models=ordered)


def reviewed_target_selection(repo, project, branch, impact, models, *, paths,
                              baseline, target, repository, token):
    """Keep automatic owner selection unless exact accepted target scope is proved."""
    # Model metadata may select Pages software tests without requiring more CAD.
    # Keep those tests; only a full impact or incomplete owner coverage blocks reuse.
    if (impact.modules is None or not impact.models
            or not any(path.startswith(project.models_root.as_posix() + "/") for path in paths)
            or any(path != "build.yml" and not is_change_report(path)
                   and not path.startswith(project.models_root.as_posix() + "/")
                   for path in paths)):
        return None, "not-model-only"
    try:
        path = repo / "build.yml"
        if not path.is_file() or path.is_symlink():
            return None, "missing-work-request"
        data = _mapping(path)
        request_branch = data.get("branch")
        if ("targets" not in data or not isinstance(request_branch, str)
                or request_branch in (branch, project.stable_branch, project.experimental_branch)):
            return None, "no-explicit-target-request"
        request = load_build(repo, request_branch)
        if request is None or request.targets is None:
            return None, "invalid-work-request"
        owners, _ = resolve_targets(models, request.targets)
        affected = expand_model_dependents(impact, models)
        if not set(affected.models or ()) <= set(owners):
            return None, "affected-owner-not-covered"
        active = {model.id for model in models if model.process}
        if not set(owners) <= active:
            return None, "inactive-target-owner"
        if regular_ancestor_changes(repo, baseline, target) is None:
            return None, "unproved-regular-source-changes"
        proof = reviewed_merge_head(
            repo, baseline, target, repository=repository, branch=branch,
            token=token, request_branch=request_branch)
        if proof is None:
            return None, "unproved-accepted-merge"
        head, number = proof
        return replace(impact, targets=request.targets, verification=request.verification,
                       request_source_sha=head, request_branch=request_branch, review_pr=number,
                       reason="accepted-target-request", baseline_sha=baseline), "accepted-target-request"
    except (ConfigError, BuildConfigError, OSError, ValueError, TypeError):
        return None, "invalid-target-request"


def verification_mode(project, branch, selection, *, qualification=False):
    """Split ordinary CBPF development from immutable full qualification."""
    if qualification:
        return "regression" if selection.verification == "regression" else "full"
    target = os.environ.get("GITHUB_BASE_REF", "").strip()
    if not project.forge.snapshot or project.stable_branch in (branch, target):
        if selection.verification in ("baseline", "focused", "regression"):
            raise ValueError("reduced verification is restricted to CBPF development")
        return "full"
    return selection.verification or "baseline"


def model_selection(project, branch, selection, models, *, qualification=False):
    """Honor explicit development verification scopes; expand normal impacts."""
    permanent = {project.stable_branch, project.development_branch}
    target = os.environ.get("GITHUB_BASE_REF", "").strip()
    if not qualification and project.experimental_branch in (branch, target):
        return selection
    if selection.targets is not None:
        try:
            owners, targets = resolve_targets(models, selection.targets)
        except BuildConfigError as exc:
            raise ConfigError(str(exc)) from exc
        return replace(selection, models=owners, targets=targets)
    if (not qualification and project.forge.snapshot
            and branch not in permanent
            and target in ("", project.development_branch)
            and selection.verification in ("focused", "regression", "full")
            and selection.output_scope is None):
        return selection
    expanded = expand_model_dependents(selection, models)
    # Only unchanged downstream consumers may use shorter regression tests.
    # Full CI/runner/config changes and missing history stay full.
    # A pure toolchain pin update already requests regression above.
    if (qualification and project.forge.snapshot and selection.models is not None
            and expanded.models is not None
            and set(expanded.models) - set(selection.models)):
        return replace(expanded, verification="regression",
                       full_models=tuple(selection.models))
    return expanded
