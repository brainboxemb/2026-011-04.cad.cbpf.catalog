"""Conservative comparison of CAD inputs across report and Pages edits."""

from __future__ import annotations

from pathlib import Path
import re
import subprocess

from cad_model_build.config import load_project
from cad_model_build.input_changes import (is_change_report, is_model_presentation,
                                           regular_ancestor_changes)
from cad_model_build.plan import source_sha
from cad_model_build.publish import validate_complete_main_scope

from .items import discover_models, discover_modules
from .selection import changed_selection


# Permanent builds ignore the root work-branch request.
_ALLOWED_FILES = {"build.yml"}

# Existing regular files only: no new or removed executable Pages paths,
# workflow/configuration changes, or arbitrary site assets.
_PAGES_SOURCE = re.compile(
    rb"modules/pages/(?:src/cad_model_pages/[a-z_][a-z0-9_]*\.py|tests/test_[a-z0-9_]+\.py)")
_PAGES_CONTENT = re.compile(rb"site/content/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.md")
_ENGINEERING_DOCS = {b"docs/dhf/architecture/ci.md", b"docs/notes/plan.md"}


def _pages_path(path):
    return bool(_PAGES_SOURCE.fullmatch(path) or _PAGES_CONTENT.fullmatch(path))


def _isolated_pages_changes(repo, target, changes, git):
    """Use the ordinary dependency selection at the actual target tree."""
    try:
        if (git("rev-parse", "HEAD^{tree}") != git("rev-parse", f"{target}^{{tree}}")
                or git("status", "--porcelain", "--untracked-files=all")):
            return False
        project = load_project(Path(repo))
        if (project.modules_root != Path("modules") or project.models_root != Path("models")
                or project.import_paths != ("models/**/cbpf",)):
            return False
        modules = discover_modules(Path(repo), project)
        models = discover_models(Path(repo), project)
        pages = [module for module in modules if module.id == "pages"]
        if len(pages) != 1 or pages[0].impact != "self" or not any(m.process for m in models):
            return False
        paths = tuple(change.path for change in changes)
        presentation = tuple(path for path in paths if is_model_presentation(path, models))
        if any(path not in _ALLOWED_FILES and not is_change_report(path)
               and not _pages_path(path.encode("utf-8"))
               and path.encode("utf-8") not in _ENGINEERING_DOCS
               and path not in presentation for path in paths):
            return False
        selection = changed_selection(
            branch=project.development_branch,
            paths=paths,
            modules=modules, models=models)
        if selection.models != () or selection.modules not in ((), ("pages",)):
            return False
        return not (presentation or any(_pages_path(path.encode("utf-8")) for path in paths)) or selection.modules == ("pages",)
    except (OSError, ValueError, TypeError, KeyError, AttributeError,
            RuntimeError, subprocess.SubprocessError):
        return False



def unchanged_cad_inputs(repo, ancestor: str, target: str) -> bool:
    """Return true only for ancestors differing by permitted regular files.

    Use raw NUL-delimited Git records to check both file modes and paths.
    Disable rename detection so moving an input into docs cannot hide it.
    The caller must separately validate the complete original evidence.
    """
    changes = regular_ancestor_changes(repo, ancestor, target)
    if changes is None:
        return False

    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], stderr=subprocess.DEVNULL)

    extended = False
    for change in changes:
        if change.path in _ALLOWED_FILES or is_change_report(change.path):
            continue
        if change.status != "M":
            return False
        extended = True
    return not extended or _isolated_pages_changes(repo, target, changes, git)


def check_published_main_inputs(repo, scope, project, models):
    """Read-only candidate check; never authorizes a build or publication skip."""
    try:
        current = source_sha(repo)
        completed = validate_complete_main_scope(repo, scope, project, models)
        previous = completed["source_sha"]
        if not unchanged_cad_inputs(repo, previous, current):
            return None, "published-main-inputs-changed-or-unavailable"
        return completed, "published-main-inputs-unchanged"
    except (OSError, ValueError, TypeError, KeyError, AttributeError,
            RuntimeError, subprocess.SubprocessError):
        return None, "published-main-evidence-unavailable"
