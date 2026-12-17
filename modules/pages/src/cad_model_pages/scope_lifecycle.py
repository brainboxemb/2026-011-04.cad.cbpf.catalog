"""Commit the TEST index and closed-review cleanup without touching other scopes."""
from __future__ import annotations

from pathlib import Path
import tempfile

from .scope_git import ScopePublishError, _blob, _entries, _fetch, _git, _push, _value
from .scope_index import reconcile_test


_INDEX_FILES = {"test/index.html", "test/reviews.json"}


def _state(pr):
    """Only fields that determine the published index or deletion decision."""
    head, base = pr.get("head") or {}, pr.get("base") or {}
    return (pr.get("number"), pr.get("state"), pr.get("title"),
            head.get("ref"), head.get("sha"), (head.get("repo") or {}).get("full_name"),
            base.get("ref"), (base.get("repo") or {}).get("full_name"))


def sync_test_index(*, origin: str, repository: str, get_review,
                    max_attempts: int = 3) -> tuple[str, tuple[int, ...]]:
    """Publish the current index, retrying concurrent publication updates.

    The caller supplies an authenticated GitHub PR reader and trusted origin.
    Run after TEST publication and independently for closure and periodic repair.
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
            observed = {}

            def record(number):
                pr = get_review(number)
                observed[number] = _state(pr)
                return pr

            retired = reconcile_test(root=repo, repository=repository, get_review=record)
            _git(repo, "add", "--all", "--force", "--", "test")
            before = _entries(_git(repo, "ls-tree", "-r", "-z", base).stdout)
            after = _entries(_git(repo, "ls-files", "--stage", "-z").stdout, index=True)
            removed_prefixes = tuple(f"test/pr-{number}/" for number in retired)
            for path in set(before) | set(after):
                if before.get(path) == after.get(path):
                    continue
                if path in _INDEX_FILES:
                    continue
                if path.startswith(removed_prefixes) and path not in after:
                    continue
                raise ScopePublishError(f"index reconciliation changed unrelated file: {path}")
            algorithm = _value(repo, "rev-parse", "--show-object-format")
            for path in _INDEX_FILES:
                mode, blob = after.get(path, (None, None))
                if mode not in {"100644", "100755"} or blob != _blob(repo / path, algorithm):
                    raise ScopePublishError(f"staged index differs from generated file: {path}")
            diff = _git(repo, "diff", "--cached", "--quiet", check=False)
            if diff.returncode not in (0, 1):
                raise ScopePublishError("cannot inspect index changes")
            if diff.returncode:
                _git(repo, "commit", "-m", "pages: reconcile active TEST reviews")
            commit = _value(repo, "rev-parse", "HEAD")
            # Refuse to publish a stale lifecycle decision if a reviewed PR
            # changed while we assembled the index.
            if any(_state(get_review(number)) != state
                   for number, state in observed.items()):
                continue
            if _fetch(repo, "gh-pages", "pages", tip_only=True) != base:
                continue
            if not diff.returncode or _push(repo).returncode == 0:
                return commit, retired
            if _fetch(repo, "gh-pages", "pages", tip_only=True) == base:
                raise ScopePublishError("TEST index push failed without a competing update")
        raise ScopePublishError("TEST index did not converge within retry limit")
