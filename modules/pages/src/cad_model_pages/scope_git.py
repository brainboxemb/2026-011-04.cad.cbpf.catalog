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
from time import perf_counter

from .scope_package import RECEIPT, destination_parts, replace_scope, verify_package
from .scope_index import reconcile_test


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


def _fetch(repo: Path, branch: str, slot: str, *, tip_only: bool = False,
           filter_blobs: bool = False) -> str:
    """Fetch one ref, explicitly preserving the requested depth and blob policy.

    Git persists the filter on the promisor remote. Always request --no-filter
    for the Pages tree and unfiltered source history, including later rechecks.
    """
    if tip_only and filter_blobs:
        raise ScopePublishError("current Pages tree must be fully materialized")
    started = perf_counter()
    ref = f"refs/remotes/origin/{slot}"
    depth = ("--depth=1",) if tip_only else ()
    blob_policy = "--filter=blob:none" if filter_blobs else "--no-filter"
    result = _git(repo, "fetch", *depth, blob_policy, "--no-tags",
                  "--no-recurse-submodules", "origin", f"+refs/heads/{branch}:{ref}")
    revision = _value(repo, "rev-parse", ref)
    mode = "tip only" if tip_only else "required history"
    if filter_blobs:
        warning = result.stderr.decode(errors="replace").lower()
        if "filtering not recognized by server" in warning:
            mode += " (filter unsupported; full transfer)"
        else:
            mode += " (blob:none requested)"
    print(f"Pages Git fetch: {slot}; {mode}; {revision}; "
          f"{perf_counter() - started:.2f} s", flush=True)
    return revision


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
    # Self-contained TEST output is bound to the exact authorized CI
    # artifact by the caller. It need not already exist on the build branch.
    if scope == "test" and expected["build"] is None:
        return
    build = _fetch(repo, "build", "build", filter_blobs=True)
    original = expected["build"]
    if not _ancestor(repo, original, build):
        raise ScopePublishError("generated build is not on the accepted history")
    if (_value(repo, "rev-parse", f"{original}:{scope}")
            != _value(repo, "rev-parse", f"{build}:{scope}")):
        raise ScopePublishError("generated scope moved")
    started = perf_counter()
    plan_bytes = _git(repo, "show", f"{original}:{scope}/build-plan.json").stdout
    if hashlib.sha256(plan_bytes).hexdigest() != expected["plan_sha256"]:
        raise ScopePublishError("generated plan hash differs")
    print(f"Pages Git plan: {scope}; {original}; {len(plan_bytes)} bytes; "
          f"{perf_counter() - started:.2f} s", flush=True)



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


def _owns(expected: dict, path: str) -> bool:
    parts = destination_parts(expected)
    if parts:
        return path.startswith("/".join(parts) + "/")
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
    before = _entries(_git(repo, "ls-tree", "-r", "-z", base).stdout)
    after = _entries(_git(repo, "ls-files", "--stage", "-z").stdout, index=True)
    if ({p: row for p, row in before.items() if not _owns(expected, p)}
            != {p: row for p, row in after.items() if not _owns(expected, p)}):
        raise ScopePublishError("staging changed another Pages scope")
    parts = destination_parts(expected)
    prefix = "/".join(parts) + "/" if parts else ""
    wanted = {prefix + p for p in manifest["files"]} | {prefix + RECEIPT}
    actual = {p for p in after if _owns(expected, p)}
    if actual != wanted:
        raise ScopePublishError("staged file inventory differs from manifest")
    algorithm = _value(repo, "rev-parse", "--show-object-format")
    for path in wanted:
        mode, blob = after[path]
        if mode not in {"100644", "100755"} or blob != _blob(repo / path, algorithm):
            raise ScopePublishError(f"Git staging changed package bytes: {path}")


_INDEX_FILES = {"test/index.html", "test/reviews.json"}


def _state(pr):
    """Only fields that determine the published index or deletion decision."""
    head, base = pr.get("head") or {}, pr.get("base") or {}
    return (pr.get("number"), pr.get("state"), pr.get("title"),
            head.get("ref"), head.get("sha"), (head.get("repo") or {}).get("full_name"),
            base.get("ref"), (base.get("repo") or {}).get("full_name"))


def _stage_test_index(repo: Path, repository: str, get_review):
    """Stage only receipt-owned retirement and the two TEST index files.

    Compare against the current index, which may already contain an
    independently verified incoming review package.
    """
    before = _entries(_git(repo, "ls-files", "--stage", "-z").stdout, index=True)
    observed = {}

    def record(number):
        pr = get_review(number)
        observed[number] = _state(pr)
        return pr

    retired = reconcile_test(root=repo, repository=repository, get_review=record)
    _git(repo, "add", "--all", "--force", "--", "test")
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
    return retired, observed


def _test_index_current(get_review, observed):
    return all(_state(get_review(number)) == state
               for number, state in observed.items())


def _receipt(expected: dict, source_ref: str, manifest: dict, run: dict) -> dict:
    keys = {"workflow", "id", "number", "attempt", "artifact"}
    if (not isinstance(run, dict) or set(run) != keys
            or any(type(value) is not int or value < 1 for value in run.values())):
        raise ScopePublishError("invalid authenticated run identity")
    digest = hashlib.sha256(json.dumps(
        manifest, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    return {"schema": 1, "identity": expected, "source_ref": source_ref,
            "run": run, "manifest_sha256": digest}


def _require_order(repo: Path, expected: dict, receipt: dict) -> Path:
    directory = repo
    for part in destination_parts(expected):
        directory = directory / part
        if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
            raise ScopePublishError("invalid previous publication directory")
    path = directory / RECEIPT
    if path.is_symlink():
        raise ScopePublishError("invalid previous publication receipt")
    if not path.exists():
        return path
    try:
        previous = json.loads(path.read_text(encoding="utf-8"))
        old, new = previous["run"], receipt["run"]
        if (previous["schema"] != 1
                or previous["identity"]["scope"] != expected["scope"]
                or previous["identity"]["review"] != expected["review"]
                or set(old) != set(new)
                or any(type(v) is not int or v < 1 for v in old.values())):
            raise ValueError("invalid receipt")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        raise ScopePublishError("invalid previous publication receipt") from exc
    if old["workflow"] != new["workflow"]:
        raise ScopePublishError("publication workflow identity changed")
    if (old["number"] == new["number"]) != (old["id"] == new["id"]):
        raise ScopePublishError("inconsistent workflow run identity")
    if (new["number"], new["attempt"]) < (old["number"], old["attempt"]):
        raise ScopePublishError("publication run is older than the current scope")
    if (new["number"], new["attempt"]) == (old["number"], old["attempt"]) and previous != receipt:
        raise ScopePublishError("same run attempt has different package evidence")
    return path


def _push(repo: Path):
    return _git(repo, "push", "origin", "HEAD:refs/heads/gh-pages", check=False)


def publish_scope(*, origin: str, site: Path, manifest: dict, expected: dict,
                  source_ref: str, run: dict, max_attempts: int = 3, require_current=None,
                  repository: str | None = None, get_review=None) -> str:
    """Stage a complete scope, preserve sibling Git blobs and retry races.

    Origin, source_ref and expected identity come from the trusted caller,
    not the downloaded package. The existing gh-pages ref must be present.
    """
    verify_package(site, manifest, expected)
    receipt = _receipt(expected, source_ref, manifest, run)
    is_test = expected["scope"] == "test"
    if is_test and (not repository or get_review is None):
        raise ScopePublishError("TEST publication requires current PR metadata")
    if not is_test and (repository is not None or get_review is not None):
        raise ScopePublishError("TEST index is not part of a permanent publication")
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
            base = _fetch(repo, "gh-pages", "pages", tip_only=True)
            _git(repo, "checkout", "--detach", "--force", base)
            _git(repo, "clean", "-ffdx")
            if require_current is not None:
                require_current()
            _fresh(repo, expected, source_ref)
            if not (repo / ".nojekyll").is_file() or (repo / ".nojekyll").is_symlink():
                raise ScopePublishError("existing Pages tree lacks regular .nojekyll")
            receipt_path = _require_order(repo, expected, receipt)
            replace_scope(site, manifest, expected, repo)
            receipt_path.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n",
                                    encoding="utf-8")
            _git(repo, "add", "--all", "--force", "--", ".")
            _verify_index(repo, base, manifest, expected)
            observed = {}
            if is_test:
                retired, observed = _stage_test_index(repo, repository, get_review)
                if expected["review"] in retired:
                    raise ScopePublishError("cannot publish a closed TEST review")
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
            if require_current is not None:
                require_current()
            if is_test and not _test_index_current(get_review, observed):
                continue
            if _fetch(repo, "gh-pages", "pages", tip_only=True) != base:
                continue
            if unchanged.returncode == 0:
                return commit
            result = _push(repo)
            if result.returncode == 0:
                return commit
            if _fetch(repo, "gh-pages", "pages", tip_only=True) == base:
                raise ScopePublishError("Pages push failed without a competing update")
        raise ScopePublishError("Pages update did not converge within retry limit")
