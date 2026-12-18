"""Conservative comparison of CAD inputs across report and Pages edits."""

from __future__ import annotations

from pathlib import Path
import re
import subprocess

from cad_model_build.config import load_project
from cad_model_build.plan import source_sha
from cad_model_build.publish import validate_complete_main_scope

from .items import discover_models, discover_modules
from .selection import changed_selection


_REPORT = re.compile(rb"docs/dhf/changes/[0-9]{4}-[a-z0-9][a-z0-9-]*\.md")
# Permanent builds ignore the root work-branch request.
_ALLOWED_FILES = {b"docs/dhf/changes/README.md", b"build.yml"}

# Existing regular files only: no new or removed executable Pages paths,
# workflow/configuration changes, or arbitrary site assets.
_PAGES_SOURCE = re.compile(
    rb"modules/pages/(?:src/cad_model_pages/[a-z_][a-z0-9_]*\.py|tests/test_[a-z0-9_]+\.py)")
_PAGES_CONTENT = re.compile(rb"site/content/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.md")
_ENGINEERING_DOCS = {b"docs/ci.md", b"docs/notes/plan.md"}


def _pages_path(path):
    return bool(_PAGES_SOURCE.fullmatch(path) or _PAGES_CONTENT.fullmatch(path))


def _isolated_pages_changes(repo, target, paths, git):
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
        selection = changed_selection(
            branch=project.development_branch,
            paths=tuple(path.decode("utf-8") for path in paths),
            modules=modules, models=models)
        if selection.models != () or selection.modules not in ((), ("pages",)):
            return False
        return not any(_pages_path(path) for path in paths) or selection.modules == ("pages",)
    except (OSError, ValueError, TypeError, KeyError, AttributeError,
            RuntimeError, subprocess.SubprocessError):
        return False



def unchanged_cad_inputs(repo, ancestor: str, target: str) -> bool:
    """Return true only for ancestors differing by permitted regular files.

    Use raw NUL-delimited Git records to check both file modes and paths.
    Disable rename detection so moving an input into docs cannot hide it.
    The caller must separately validate the complete original evidence.
    """
    if not all(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}", value)
               for value in (ancestor, target)):
        return False

    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], stderr=subprocess.DEVNULL)

    try:
        git("merge-base", "--is-ancestor", ancestor, target)
        raw = git("diff", "--raw", "--no-renames", "--no-abbrev",
                  "--ignore-submodules=none", "-z", ancestor, target, "--")
    except (OSError, subprocess.SubprocessError):
        return False

    if not raw:
        return True
    if not raw.endswith(b"\0"):
        return False
    records = raw[:-1].split(b"\0")
    if len(records) % 2:
        return False
    extended = False
    paths = records[1::2]
    for header, path in zip(records[::2], paths, strict=True):
        match = re.fullmatch(
            rb":(000000|100644) (000000|100644) "
            rb"[0-9a-f]{40} [0-9a-f]{40} ([AMD])", header)
        if not match:
            return False
        modes = match.group(1, 2)
        status = match.group(3)
        if modes != {
            b"A": (b"000000", b"100644"),
            b"M": (b"100644", b"100644"),
            b"D": (b"100644", b"000000"),
        }[status]:
            return False
        if path in _ALLOWED_FILES or _REPORT.fullmatch(path):
            continue
        if status != b"M" or not (_pages_path(path) or path in _ENGINEERING_DOCS):
            return False
        extended = True
    return not extended or _isolated_pages_changes(repo, target, paths, git)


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
