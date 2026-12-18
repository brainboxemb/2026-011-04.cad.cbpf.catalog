"""Commit the TEST index and closed-review cleanup without touching other scopes."""
from __future__ import annotations

from pathlib import Path
import tempfile

from .scope_git import (
    ScopePublishError, _fetch, _git, _push, _stage_test_index, _test_index_current, _value,
)


def sync_test_index(*, origin: str, repository: str, get_review,
                    max_attempts: int = 3) -> tuple[str, tuple[int, ...]]:
    """Publish the current index, retrying concurrent publication updates.

    The caller supplies an authenticated GitHub PR reader and trusted origin.
    Run independently for closure and periodic repair.
    The existing gh-pages branch must exist.
    """
    if type(max_attempts) is not int or not 1 <= max_attempts <= 5:
        raise ScopePublishError("invalid attempt limit")
    with tempfile.TemporaryDirectory(prefix="pages-index-") as tmp:
        repo = Path(tmp)
        _git(repo, "init")
        _git(repo, "remote", "add", "origin", origin)
        _git(repo, "config", "user.name", "github-actions[bot]")
        _git(repo, "config", "user.email",
             "41898282+github-actions[bot]@users.noreply.github.com")
        for _ in range(max_attempts):
            base = _fetch(repo, "gh-pages", "pages", tip_only=True)
            _git(repo, "checkout", "--detach", "--force", base)
            _git(repo, "clean", "-ffdx")
            retired, observed = _stage_test_index(repo, repository, get_review)
            diff = _git(repo, "diff", "--cached", "--quiet", check=False)
            if diff.returncode not in (0, 1):
                raise ScopePublishError("cannot inspect index changes")
            if diff.returncode:
                _git(repo, "commit", "-m", "pages: reconcile active TEST reviews")
            commit = _value(repo, "rev-parse", "HEAD")
            # Refuse to publish a stale lifecycle decision if a reviewed PR
            # changed while we assembled the index.
            if not _test_index_current(get_review, observed):
                continue
            if _fetch(repo, "gh-pages", "pages", tip_only=True) != base:
                continue
            if not diff.returncode or _push(repo).returncode == 0:
                return commit, retired
            if _fetch(repo, "gh-pages", "pages", tip_only=True) == base:
                raise ScopePublishError("TEST index push failed without a competing update")
        raise ScopePublishError("TEST index did not converge within retry limit")
