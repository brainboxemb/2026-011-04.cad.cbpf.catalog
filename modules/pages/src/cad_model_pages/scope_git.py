"""Publish one verified static scope using ordinary fast-forward Git pushes.

The trusted caller must authenticate the run, artifact and source ref.
This module checks Git freshness and staged bytes, not GitHub authorization.
It never imports or executes candidate renderer or CAD code.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

from .scope_package import PackageError, replace_scope, verify_package


class ScopePublishError(RuntimeError):
    """The scope cannot be safely published."""


def _git(repo: Path, *args: str, check=True):
    result = subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "-c", "core.autocrlf=false",
         "-C", str(repo), *args], capture_output=True, check=False)
    if check and result.returncode:
        raise ScopePublishError(f"git {args[0]} failed: "
                                f"{result.stderr.decode(errors='replace').strip()}")
    return result


def _value(repo: Path, *args: str) -> str:
    return _git(repo, *args).stdout.decode("utf-8").strip()


def _fetch(repo: Path, branch: str, slot: str) -> str:
    ref = f"refs/remotes/origin/{slot}"
    _git(repo, "fetch", "--no-tags", "--no-recurse-submodules", "origin",
         f"+refs/heads/{branch}:{ref}")
    return _value(repo, "rev-parse", ref)


def _require_source_ref(repo: Path, scope: str, source_ref: str) -> None:
    if (not isinstance(source_ref, str) or not source_ref
            or source_ref.startswith("-")
            or _git(repo, "check-ref-format", f"refs/heads/{source_ref}",
                    check=False).returncode):
        raise ScopePublishError("invalid source ref")
    if scope == "test":
        if source_ref in {"main", "dev", "test", "exp", "build", "gh-pages",
                          "release", "release-exp"}:
            raise ScopePublishError("TEST requires an authorized temporary source ref")
    elif scope != source_ref:
        raise ScopePublishError("renderer ref does not own the requested scope")


def _ancestor(repo: Path, older: str, newer: str) -> bool:
    return _git(repo, "merge-base", "--is-ancestor", older, newer,
                check=False).returncode == 0


def _fresh(repo: Path, expected: dict, source_ref: str) -> None:
    scope = expected["scope"]
    renderer = _fetch(repo, source_ref, "renderer")
    if renderer != expected["renderer"]:
        raise ScopePublishError("renderer ref moved")
    source = expected["source"]
    if not _ancestor(repo, source, renderer) or (scope == "test" and source != renderer):
        raise ScopePublishError("CAD source is not eligible for this renderer")
    build = _fetch(repo, "build", "build")
    original = expected["build"]
    if not _ancestor(repo, original, build):
        raise ScopePublishError("generated build is not on the accepted history")
    if (_value(repo, "rev-parse", f"{original}:{scope}")
            != _value(repo, "rev-parse", f"{build}:{scope}")):
        raise ScopePublishError("generated scope moved")
    plan_bytes = _git(repo, "show", f"{original}:{scope}/build-plan.json").stdout
    if hashlib.sha256(plan_bytes).hexdigest() != expected["plan_sha256"]:
        raise ScopePublishError("generated plan hash differs")
    try:
        plan = json.loads(plan_bytes)
    except ValueError as exc:
        raise ScopePublishError("invalid generated plan") from exc
    if (not isinstance(plan, dict) or plan.get("namespace") != scope
            or plan.get("source_sha") != source or plan.get("source_ref") != source_ref):
        raise ScopePublishError("generated plan has different scope or source")


def _entries(output: bytes, *, index=False) -> dict:
    entries = {}
    for entry in output.split(b"\0"):
        if not entry:
            continue
        header, path = entry.split(b"\t", 1)
        fields = header.decode("ascii").split()
        if index:
            mode, blob, stage = fields
            if stage != "0":
                raise ScopePublishError("unmerged staging entry")
        else:
            mode, _, blob = fields
        entries[path.decode("utf-8")] = (mode, blob)
    return entries


def _owns(scope: str, path: str) -> bool:
    if scope != "main":
        return path.startswith(scope + "/")
    return path.split("/", 1)[0].casefold() not in {
        "dev", "test", "exp", ".nojekyll", "cname",
    }


def _blob(path: Path, algorithm: str) -> str:
    digest = hashlib.new(algorithm)
    digest.update(f"blob {path.stat().st_size}\0".encode("ascii"))
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _verify_index(repo: Path, base: str, manifest: dict, expected: dict) -> None:
    scope = expected["scope"]
    before = _entries(_git(repo, "ls-tree", "-r", "-z", base).stdout)
    after = _entries(_git(repo, "ls-files", "--stage", "-z").stdout, index=True)
    if ({p: row for p, row in before.items() if not _owns(scope, p)}
            != {p: row for p, row in after.items() if not _owns(scope, p)}):
        raise ScopePublishError("staging changed another Pages scope")
    prefix = "" if scope == "main" else scope + "/"
    wanted = {prefix + p for p in manifest["files"]}
    actual = {p for p in after if _owns(scope, p)}
    if actual != wanted:
        raise ScopePublishError("staged file inventory differs from manifest")
    algorithm = _value(repo, "rev-parse", "--show-object-format")
    for path in wanted:
        mode, blob = after[path]
        if mode not in {"100644", "100755"} or blob != _blob(repo / path, algorithm):
            raise ScopePublishError(f"Git staging changed package bytes: {path}")


def _push(repo: Path):
    return _git(repo, "push", "origin", "HEAD:refs/heads/gh-pages", check=False)


def publish_scope(*, origin: str, site: Path, manifest: dict, expected: dict,
                  source_ref: str, max_attempts: int = 3) -> str:
    """Stage a complete scope, preserve sibling Git blobs and retry races.

    Origin, source_ref and expected identity come from the trusted caller,
    not the downloaded package. The existing gh-pages ref must be present.
    """
    verify_package(site, manifest, expected)
    if type(max_attempts) is not int or not 1 <= max_attempts <= 5:
        raise ScopePublishError("invalid attempt limit")
    with tempfile.TemporaryDirectory(prefix="pages-git-publish-") as tmp:
        repo = Path(tmp)
        _git(repo, "init")
        _git(repo, "remote", "add", "origin", origin)
        _git(repo, "config", "user.name", "github-actions[bot]")
        _git(repo, "config", "user.email",
             "41898282+github-actions[bot]@users.noreply.github.com")
        _require_source_ref(repo, expected["scope"], source_ref)
        for _ in range(max_attempts):
            base = _fetch(repo, "gh-pages", "pages")
            _git(repo, "checkout", "--detach", "--force", base)
            _git(repo, "clean", "-ffdx")
            _fresh(repo, expected, source_ref)
            if not (repo / ".nojekyll").is_file() or (repo / ".nojekyll").is_symlink():
                raise ScopePublishError("existing Pages tree lacks regular .nojekyll")
            replace_scope(site, manifest, expected, repo)
            _git(repo, "add", "--all", "--force", "--", ".")
            _verify_index(repo, base, manifest, expected)
            unchanged = _git(repo, "diff", "--cached", "--quiet", check=False)
            if unchanged.returncode not in (0, 1):
                raise ScopePublishError("cannot inspect staged scope")
            if unchanged.returncode == 1:
                _git(repo, "commit", "-m",
                     f"pages: {expected['scope']} {expected['renderer']} "
                     f"build {expected['build']}")
            commit = _value(repo, "rev-parse", "HEAD")
            # Recheck source and only this generated scope after staging.
            # Other build scopes may advance without invalidating the package.
            _fresh(repo, expected, source_ref)
            if _fetch(repo, "gh-pages", "pages") != base:
                continue
            if unchanged.returncode == 0:
                return commit
            result = _push(repo)
            if result.returncode == 0:
                return commit
            if _fetch(repo, "gh-pages", "pages") == base:
                raise ScopePublishError("Pages push failed without a competing update")
        raise ScopePublishError("Pages update did not converge within retry limit")
