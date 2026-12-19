"""Classify source changes without conflating presentation and CAD inputs."""

from __future__ import annotations

from dataclasses import dataclass
from fnmatch import fnmatchcase
from pathlib import Path
import re
import subprocess

from .config import ModelConfig


_REPORT = re.compile(r"docs/dhf/changes/[0-9]{4}-[a-z0-9][a-z0-9-]*\.md")


@dataclass(frozen=True)
class InputChange:
    path: str
    status: str


def is_change_report(path: str) -> bool:
    return path == "docs/dhf/changes/README.md" or bool(_REPORT.fullmatch(path))


def explicitly_watched(path: str, models: tuple[ModelConfig, ...]) -> bool:
    """An explicit dependency overrides the default owner directory boundary."""
    return any(fnmatchcase(path, pattern)
               for model in models for pattern in model.watch[1:])


def is_model_presentation(path: str, models: tuple[ModelConfig, ...]) -> bool:
    """Only the physical owner's own presentation files are outside CAD."""
    if explicitly_watched(path, models):
        return False
    return any(
        model.watch and path in {
            model.watch[0].removesuffix("**") + "model.yml",
            model.watch[0].removesuffix("**") + "page.md",
        }
        for model in models
    )


def regular_ancestor_changes(repo: Path, ancestor: str, target: str) -> tuple[InputChange, ...] | None:
    """Return regular-file changes, or None when their identity is uncertain.

    Renames are a deletion plus an addition. Mode changes, symlinks,
    submodules, unknown Git records and non-ancestor history are refused.
    """
    if not all(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}", value)
               for value in (ancestor, target)):
        return None

    def git(*args):
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], stderr=subprocess.DEVNULL)

    try:
        git("merge-base", "--is-ancestor", ancestor, target)
        raw = git("diff", "--raw", "--no-renames", "--no-abbrev",
                  "--ignore-submodules=none", "-z", ancestor, target, "--")
        if not raw:
            return ()
        if not raw.endswith(b"\0"):
            return None
        records = raw[:-1].split(b"\0")
        if len(records) % 2:
            return None
        changes = []
        for header, path in zip(records[::2], records[1::2], strict=True):
            match = re.fullmatch(
                rb":(000000|100644) (000000|100644) "
                rb"[0-9a-f]{40} [0-9a-f]{40} ([AMD])", header)
            if not match:
                return None
            modes = match.group(1, 2)
            status = match.group(3)
            if modes != {
                b"A": (b"000000", b"100644"),
                b"M": (b"100644", b"100644"),
                b"D": (b"100644", b"000000"),
            }[status]:
                return None
            changes.append(InputChange(path.decode("utf-8"), status.decode("ascii")))
        return tuple(changes)
    except (OSError, UnicodeError, subprocess.SubprocessError):
        return None


def review_presentation_changes(repo: Path, ancestor: str, target: str,
                                models: tuple[ModelConfig, ...]) -> tuple[str, ...] | None:
    """Prove that a different review revision changes only presentation.

    Unlike permanent promotion, the work request must also be unchanged.
    """
    if ancestor == target:
        return None
    try:
        if subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"],
                                   text=True).strip() != target:
            return None
        if subprocess.check_output(["git", "-C", str(repo), "status", "--porcelain",
                                    "--untracked-files=all"]):
            return None
    except (OSError, subprocess.SubprocessError):
        return None
    changes = regular_ancestor_changes(repo, ancestor, target)
    if changes is None:
        return None
    for change in changes:
        if explicitly_watched(change.path, models):
            return None
        if is_change_report(change.path):
            continue
        if change.status != "M" or not is_model_presentation(change.path, models):
            return None
    return tuple(change.path for change in changes)
