"""Translate Git changes into module/model execution selections."""

from __future__ import annotations

from dataclasses import replace
from fnmatch import fnmatchcase
import re

from .config import BuildSelection, ConfigError, full_selection
from cad_model_build.config import ModelConfig
from cad_model_build.input_changes import InputChange, is_change_report, is_model_presentation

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
    required = ("ci", "pages")
    if not set(required) <= {module.id for module in modules}:
        return None
    return BuildSelection(branch=branch, modules=required, models=(), tasks=("test",))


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
