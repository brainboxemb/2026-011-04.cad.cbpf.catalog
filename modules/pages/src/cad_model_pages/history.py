"""Derive model last-modified timestamps from repository Git history.

This is presentation input only. It does not define model identity, category,
build participation or build success.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import re
import subprocess
import sys
from time import perf_counter


class ModelHistoryError(RuntimeError):
    """Model history cannot be derived safely."""


def physical_model_roots(repo: Path) -> tuple[str, ...]:
    repo = repo.resolve()
    models_root = repo / "models"
    roots: list[str] = []

    for model_path in sorted(models_root.rglob("model.yml")):
        root = model_path.parent
        if not (root / "ci.yml").is_file():
            raise ModelHistoryError(f"model root has no ci.yml: {root}")
        roots.append(root.relative_to(models_root).as_posix())

    if not roots:
        raise ModelHistoryError("no physical CAD model roots found")
    return tuple(roots)


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def git_head(repo: Path) -> str:
    return _git(repo, "rev-parse", "HEAD")


class SourceInputError(RuntimeError):
    """The source checkout no longer matches the claimed revision."""


def require_clean_input(repo: Path, expected_sha: str, *paths: str) -> None:
    """Refuse to label changed source files as an immutable Git revision."""
    if git_head(repo) != expected_sha:
        raise SourceInputError("source checkout moved during Pages generation")
    status = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", *paths],
        cwd=repo, check=True, capture_output=True, text=True,
    )
    if status.stdout.strip():
        raise SourceInputError(f"Pages input is not clean: {repo}: {status.stdout.strip()}")


def restore_source_history(repo: Path, renderer: str) -> None:
    """Restore only the exact renderer ancestry, preserving lastmod and proof."""
    started = perf_counter()
    if not re.fullmatch(r"[0-9a-f]{40}", renderer) or git_head(repo) != renderer:
        raise ModelHistoryError("renderer does not match the exact checkout")
    try:
        if _git(repo, "rev-parse", "--is-shallow-repository") == "true":
            _git(repo, "fetch", "--unshallow", "--no-tags",
                 "--no-recurse-submodules", "--no-write-fetch-head",
                 "--refmap=", "origin", renderer)
    except subprocess.CalledProcessError as exc:
        raise ModelHistoryError("cannot restore exact renderer history") from exc
    if _git(repo, "rev-parse", "--is-shallow-repository") != "false":
        raise ModelHistoryError("renderer history remains shallow")
    if git_head(repo) != renderer:
        raise ModelHistoryError("renderer moved while restoring history")
    print(f"Exact renderer ancestry: {renderer}; {perf_counter()-started:.2f} s",
          file=sys.stderr, flush=True)


def git_lastmod(repo: Path, model_root: str) -> str:
    value = _git(
        repo,
        "log",
        "-1",
        "--format=%aI",
        "--",
        f"models/{model_root}",
    )
    if not value:
        raise ModelHistoryError(f"no Git history found for models/{model_root}")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ModelHistoryError(f"Git timestamp lacks timezone: {value}")
    return value


def build_manifest(
    repo: Path,
    *,
    source_commit: str | None = None,
    lastmod_resolver=git_lastmod,
) -> dict:
    repo = repo.resolve()
    source = source_commit or git_head(repo)
    roots = {
        model_root: lastmod_resolver(repo, model_root)
        for model_root in physical_model_roots(repo)
    }
    return {
        "schema": 1,
        "source_commit": source,
        "roots": roots,
    }

