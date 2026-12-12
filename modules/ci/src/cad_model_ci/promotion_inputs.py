"""Conservative comparison of CAD inputs across numbered change reports."""

from __future__ import annotations

import re
import subprocess

from cad_model_build.plan import source_sha
from cad_model_build.publish import validate_complete_main_scope


_REPORT = re.compile(rb"docs/dhf/changes/[0-9]{4}-[a-z0-9][a-z0-9-]*\.md")
# Permanent builds ignore the root work-branch request.
_ALLOWED_FILES = {b"docs/dhf/changes/README.md", b"build.yml"}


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
    for header, path in zip(records[::2], records[1::2], strict=True):
        if path not in _ALLOWED_FILES and not _REPORT.fullmatch(path):
            return False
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
    return True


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
