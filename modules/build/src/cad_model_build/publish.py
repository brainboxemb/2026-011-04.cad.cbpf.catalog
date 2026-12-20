"""Publish permanent-lane or rolling test model output to the generated build branch."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import json
import re
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tempfile
from time import perf_counter

from .config import active_variant_ids, BuildConfigError, discover_models, load_project
from .drawing_artifacts import attach_drawing_artifacts
from .plan import plan_digest, require_completed_build, resolve_plan, source_sha as checked_out_sha
from .test_preview import MANIFEST as PREVIEW_MANIFEST, require_test_review


class PublishError(RuntimeError):
    """Build publication failed."""


def _run(command: list[str], *, cwd: Path, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        command,
        cwd=cwd,
        check=check,
        capture_output=True,
        text=True,
    )


def _remote_sha(repo: Path, ref: str) -> str | None:
    result = _run(
        ["git", "ls-remote", "--heads", "origin", f"refs/heads/{ref}"],
        cwd=repo,
    )
    line = result.stdout.strip()
    if not line:
        return None
    return line.split()[0]


def _require_fresh_source(repo: Path, source_ref: str, source_sha: str) -> None:
    actual = _remote_sha(repo, source_ref)
    if actual != source_sha:
        raise PublishError(
            f"source ref moved: {source_ref} expected {source_sha}, found {actual}"
        )


def require_regular_tree(root: Path) -> None:
    """Reject links, nested repositories and special files before copying artifacts."""
    if root.resolve() != root or not root.is_dir():
        raise PublishError(f"unsafe publication directory: {root}")
    pending = [root]
    while pending:
        for path in pending.pop().iterdir():
            if path.is_symlink() or path.name.casefold() == ".git":
                raise PublishError(f"unsafe publication entry: {path}")
            if path.is_dir():
                pending.append(path)
            elif not path.is_file():
                raise PublishError(f"unsafe publication entry: {path}")


def _generated_main_identity(repo, project):
    """Resolve the live generated ref and immutable MAIN subtree."""
    revision = _remote_sha(repo, project.build_branch)
    if not revision or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise PublishError("generated branch unavailable")
    if _run(["git", "cat-file", "-e", f"{revision}^{{commit}}"],
            cwd=repo, check=False).returncode:
        _run(["git", "fetch", "--no-tags", "--no-recurse-submodules", "origin",
              f"refs/heads/{project.build_branch}"], cwd=repo)
    tree = _run(["git", "rev-parse", "--verify",
                 f"{revision}:{project.stable_branch}"], cwd=repo).stdout.strip()
    if (not re.fullmatch(r"[0-9a-f]{40}", tree)
            or _run(["git", "cat-file", "-t", tree], cwd=repo).stdout.strip() != "tree"):
        raise PublishError("generated MAIN scope is not a Git tree")
    return {"generated_sha": revision, "scope_tree": tree}


def _verify_generated_files(repo, scope, tree):
    """Check that the temporary scope materializes exactly its Git blobs."""
    require_regular_tree(scope)
    raw = _run(["git", "ls-tree", "-r", "-z", tree], cwd=repo).stdout
    if not raw or not raw.endswith("\0"):
        raise PublishError("generated MAIN tree has no tracked files")
    tracked = set()
    for record in raw[:-1].split("\0"):
        header, separator, value = record.partition("\t")
        match = re.fullmatch(r"100644 blob ([0-9a-f]{40})", header)
        path = PurePosixPath(value)
        if (not separator or not match or path.is_absolute()
                or path.as_posix() != value or ".." in path.parts
                or "\\" in value or any(ord(char) < 32 for char in value)
                or value in tracked):
            raise PublishError("unsafe tracked generated MAIN entry")
        file = scope / path
        if not file.is_file():
            raise PublishError(f"generated MAIN file missing: {value}")
        # A Git blob ID includes the byte length and the unfiltered bytes.
        digest = hashlib.sha1(usedforsecurity=False)
        digest.update(f"blob {file.stat().st_size}\0".encode())
        with file.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != match[1]:
            raise PublishError(f"generated MAIN file differs from Git: {value}")
        tracked.add(value)
    actual = {file.relative_to(scope).as_posix()
              for file in scope.rglob("*") if file.is_file()}
    if actual != tracked:
        raise PublishError("generated MAIN checkout differs from tracked inventory")


def published_main_metadata(repo, project):
    """Read the small recorded plans before materializing any model files."""
    identity = _generated_main_identity(repo, project)
    tree = identity["scope_tree"]
    completed = json.loads(_run(["git", "show", f"{tree}:completed-build-plan.json"],
                                cwd=repo).stdout)
    report = json.loads(_run(["git", "show", f"{tree}:host-performance.json"],
                             cwd=repo).stdout)
    if not isinstance(completed, dict) or not isinstance(report, dict):
        raise PublishError("invalid generated MAIN metadata")
    return identity, completed, report


@contextmanager
def published_main_snapshot(repo, project, *, identity=None):
    """Read only the exact generated MAIN scope in a disposable worktree."""
    identity = identity if identity is not None else _generated_main_identity(repo, project)
    revision = identity["generated_sha"]
    if (not re.fullmatch(r"[0-9a-f]{40}", revision)
            or _run(["git", "rev-parse", "--verify",
                     f"{revision}:{project.stable_branch}"], cwd=repo).stdout.strip()
            != identity["scope_tree"]):
        raise PublishError("invalid generated MAIN snapshot identity")
    with tempfile.TemporaryDirectory(prefix="cad-main-reuse-") as directory:
        checkout = Path(directory) / "generated"
        _run(["git", "worktree", "add", "--detach", "--no-checkout", str(checkout),
              identity["generated_sha"]], cwd=repo)
        try:
            _run(["git", "checkout", identity["generated_sha"], "--",
                  project.stable_branch], cwd=checkout)
            scope = checkout / project.stable_branch
            _verify_generated_files(repo, scope, identity["scope_tree"])
            yield scope, identity
        finally:
            _run(["git", "worktree", "remove", "--force", str(checkout)], cwd=repo)


def require_current_main_output(repo, project, source_sha, evidence):
    """Refuse a stale source or changed MAIN output; siblings may advance."""
    if (not isinstance(evidence, dict)
            or any(not isinstance(evidence.get(key), str)
                   or not re.fullmatch(r"[0-9a-f]{40}", evidence[key])
                   for key in ("generated_sha", "scope_tree", "model_source_sha"))
            or not isinstance(evidence.get("completed_plan_sha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", evidence["completed_plan_sha256"])):
        raise PublishError("invalid reused MAIN output identity")
    if checked_out_sha(repo) != source_sha:
        raise PublishError("reused MAIN source differs from checkout")
    _require_fresh_source(repo, project.stable_branch, source_sha)
    if _run(["git", "merge-base", "--is-ancestor", evidence["model_source_sha"],
             source_sha], cwd=repo, check=False).returncode:
        raise PublishError("reused MAIN model source is not an ancestor")
    current = _generated_main_identity(repo, project)
    recorded_tree = _run(["git", "rev-parse", "--verify",
                          f"{evidence['generated_sha']}:{project.stable_branch}"],
                         cwd=repo).stdout.strip()
    if (recorded_tree != evidence["scope_tree"]
            or _run(["git", "merge-base", "--is-ancestor", evidence["generated_sha"],
                     current["generated_sha"]], cwd=repo, check=False).returncode):
        raise PublishError("reused MAIN generated revision is not valid")
    if current["scope_tree"] != evidence["scope_tree"]:
        raise PublishError("generated MAIN scope moved after reuse selection")


def _trusted_test_publisher(repo: Path, project, publisher_repo: Path | None):
    """Use a separate exact stable checkout for all rolling TEST Git writes."""
    if publisher_repo is None:
        raise PublishError("test publication requires a separate stable publisher checkout")
    publisher = publisher_repo.resolve()
    if publisher == repo or publisher.is_relative_to(repo) or repo.is_relative_to(publisher):
        raise PublishError("test publication requires a separate stable publisher checkout")
    trusted = load_project(publisher)
    routing = ("stable_branch", "development_branch", "experimental_branch",
               "build_branch", "models_root", "output_root")
    if any(getattr(project, key) != getattr(trusted, key) for key in routing):
        raise PublishError("candidate publication routing differs from stable configuration")
    def origin(path):
        return _run(["git", "remote", "get-url", "origin"], cwd=path).stdout.strip()
    if origin(repo) != origin(publisher):
        raise PublishError("candidate and publisher must use the same origin")
    for path, inputs in ((publisher, ("ci.yml", "modules/build")),
                         (repo, ("ci.yml", str(project.models_root)))):
        status = _run(["git", "status", "--porcelain", "--untracked-files=all",
                       "--", *inputs], cwd=path).stdout.strip()
        if status:
            raise PublishError(f"publication input checkout is dirty: {path}")
    require_regular_tree(repo / project.models_root)
    stable_sha = checked_out_sha(publisher)
    _require_fresh_source(publisher, trusted.stable_branch, stable_sha)
    return publisher, stable_sha


def _read_plan(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise PublishError(f"missing build plan: {path}") from exc
    except json.JSONDecodeError as exc:
        raise PublishError(f"invalid build plan: {path}: {exc}") from exc
    if not isinstance(value, dict) or value.get("schema") != 1:
        raise PublishError(f"unsupported build plan: {path}")
    if not isinstance(value.get("models"), list):
        raise PublishError(f"build plan models must be a list: {path}")
    return value


def _write_plan(path: Path, plan: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(plan, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _with_built_toolchain(row: dict, plan: dict) -> dict:
    """Retain the model's actual pins when a later build reuses its output."""
    if "built_toolchain" in row:
        return row
    pins = None
    if row.get("built_source_sha") and row["built_source_sha"] == plan.get("source_sha"):
        pins = {"forge": plan["forge"], "solidcraft": plan["solidcraft"]}
    return {**row, "built_toolchain": pins}


def _merge_plan(
    existing: dict | None,
    candidate: dict,
    *,
    active_ids: set[str],
    full: bool,
) -> dict:
    if full or existing is None:
        result = dict(candidate)
        result["models"] = sorted(candidate["models"], key=lambda row: row["id"])
        return result

    if existing.get("schema") != 1 or existing.get("namespace") != candidate.get("namespace"):
        raise PublishError("existing build plan is incompatible with candidate scope")

    rows = {
        row["id"]: _with_built_toolchain(row, existing)
        for row in existing.get("models", [])
        if isinstance(row, dict)
        and isinstance(row.get("id"), str)
        and row["id"] in active_ids
    }
    for row in candidate["models"]:
        rows[row["id"]] = row

    result = dict(candidate)
    result["models"] = [rows[key] for key in sorted(rows)]
    return result


def _writer_remote(repo: Path) -> str:
    """Keep the writer's lazy blob retrieval separate from ordinary origin fetches."""
    alias = "cad-build-writer"
    origin = _run(["git", "remote", "get-url", "origin"], cwd=repo).stdout.strip()
    remotes = _run(["git", "remote"], cwd=repo).stdout.splitlines()
    if alias not in remotes:
        _run(["git", "remote", "add", alias, origin], cwd=repo)
    urls = _run(["git", "remote", "get-url", "--all", alias], cwd=repo).stdout.splitlines()
    if urls != [origin]:
        raise PublishError("build writer remote does not match origin")
    return alias


def _prepare_worktree(
    repo: Path, branch: str, target: Path, scopes: tuple[str, ...],
) -> bool:
    """Fetch the current tip and materialize only the requested build scopes.

    Keep the local promisor remote available for missing blobs. Its filter
    must not change ordinary origin fetches or the historical MAIN proof.
    A plus refspec refreshes only the local tracking ref; push is never forced.
    """
    if not scopes or any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", scope)
                         for scope in scopes):
        raise PublishError("invalid build writer scope")
    alias = _writer_remote(repo)
    started = perf_counter()
    tracking = f"refs/remotes/{alias}/{branch}"
    fetch = _run(
        [
            "git", "fetch", "--depth=1", "--no-tags",
            "--no-recurse-submodules", "--refmap=", "--filter=blob:none",
            alias, f"+refs/heads/{branch}:{tracking}",
        ],
        cwd=repo,
        check=False,
    )
    exists = fetch.returncode == 0
    if not exists and _remote_sha(repo, branch) is not None:
        raise PublishError(f"could not fetch existing generated branch {branch!r}")
    if "filtering not recognized" in fetch.stderr.lower():
        print("Build Git server ignored the requested blob filter", flush=True)
    mode = "current tip (blob:none requested)" if exists else "confirmed absent"
    print(f"Build Git fetch: {branch}; {mode}; "
          f"{perf_counter() - started:.2f} s", flush=True)
    started = perf_counter()
    if exists:
        _run(
            ["git", "worktree", "add", "--detach", "--no-checkout",
             str(target), tracking],
            cwd=repo,
        )
        _run(["git", "sparse-checkout", "set", "--cone", "--", *scopes], cwd=target)
        _run(["git", "reset", "--hard", "HEAD"], cwd=target)
    else:
        _run(["git", "worktree", "add", "--detach", str(target), "HEAD"], cwd=repo)
        _run(["git", "switch", "--orphan", branch], cwd=target)
        _run(["git", "rm", "-rf", "."], cwd=target, check=False)
        for child in target.iterdir():
            if child.name != ".git":
                if child.is_dir():
                    shutil.rmtree(child)
                else:
                    child.unlink()
    _run(["git", "config", "user.name", "github-actions[bot]"], cwd=target)
    _run(
        [
            "git", "config", "user.email",
            "41898282+github-actions[bot]@users.noreply.github.com",
        ],
        cwd=target,
    )
    print(f"Build Git worktree: {branch}; scopes: {', '.join(scopes)}; "
          f"{perf_counter() - started:.2f} s", flush=True)
    return exists

def _copy_model(candidate_scope: Path, published_scope: Path, model_id: str) -> None:
    source = candidate_scope / "models" / model_id
    if not source.is_dir():
        raise PublishError(f"missing candidate model output: {source}")
    target = published_scope / "models" / model_id
    if target.exists():
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target)


def _publication_plan(candidate: dict, candidate_scope: Path,
                      active_ids: set[str], namespace: str) -> tuple[dict, list[str]]:
    """Exclude non-public qualification cases while retaining the CI plan intact."""
    if candidate.get("namespace") != namespace or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", namespace):
        raise PublishError("candidate plan namespace does not match publication scope")
    public = []
    private = []
    seen = set()
    for row in candidate["models"]:
        if not isinstance(row, dict):
            raise PublishError("invalid candidate model row")
        model_id = row.get("id")
        if (not isinstance(model_id, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", model_id)
                or model_id in seen):
            raise PublishError("invalid or duplicate candidate model id")
        seen.add(model_id)
        qualification = row.get("qualification_only", False)
        if type(qualification) is not bool:
            raise PublishError("invalid qualification-only marker")
        if qualification:
            private.append(model_id)
        else:
            if model_id not in active_ids:
                raise PublishError(f"candidate model is not active: {model_id}")
            public.append(_with_built_toolchain(row, candidate))
    model_root = candidate_scope / "models"
    entries = list(model_root.iterdir()) if model_root.is_dir() else []
    if (model_root.is_symlink() or any(not child.is_dir() or child.is_symlink() for child in entries)
            or seen != {child.name for child in entries}):
        raise PublishError("candidate model directories do not match build plan")
    return {**candidate, "models": public}, private


def _require_model_artifact(scope: Path, model_id: str, value: str) -> None:
    """Check a declared file without allowing a path outside its model."""
    if not isinstance(value, str) or "\\" in value:
        raise PublishError("invalid published artifact path")
    path = PurePosixPath(value)
    if (path.as_posix() != value or path.is_absolute()
            or ".." in path.parts or path.parts[:2] != ("models", model_id)
            or len(path.parts) < 3):
        raise PublishError("invalid published artifact path")
    file = scope / path
    if not file.is_file() or file.stat().st_size == 0:
        raise PublishError(f"missing published artifact: {value}")


def validate_complete_main_scope(repo, scope, project, models):
    """Return the original completed plan for a complete MAIN publication.

    This checks the published files against current model configuration.
    The caller must separately prove unchanged Git inputs, trusted generated
    revision, runtime identity and independent full design evidence.
    """
    require_regular_tree(scope)
    completed = _read_plan(scope / "completed-build-plan.json")
    public = _read_plan(scope / "build-plan.json")
    branch = project.stable_branch
    previous = completed.get("source_sha")
    mode = completed.get("verification")
    if (scope.name != branch or completed.get("namespace") != branch
            or completed.get("source_ref") != branch
            or not isinstance(previous, str) or not re.fullmatch(r"[0-9a-f]{40}", previous)
            or mode not in ("baseline", "full")
            or completed.get("publication_previews", True) is not True):
        raise PublishError("not a complete MAIN publication plan")
    _require_completed_build(scope, completed)
    active = tuple(model.id for model in models if model.process)
    if not active:
        raise PublishError("no active models for MAIN publication")
    expected = resolve_plan(repo=repo, project=project, models=models,
                            selected_ids=active, namespace=branch,
                            source_ref=branch, verification=mode)
    expected["source_sha"] = previous
    for row in expected["models"]:
        row["built_source_sha"] = previous

    # Drawing exports are appended after CAD execution, so compare the
    # configured fields first, then rebuild the public drawing declarations
    # from their retained manifests. Private test artifacts are not published.
    without_drawings = [{**row, "drawings": []} for row in completed["models"]]
    if {**completed, "models": without_drawings} != expected:
        raise PublishError("completed MAIN plan differs from active configuration")
    original_public = [row for row in completed["models"]
                       if not row.get("qualification_only", False)]
    expected_public = {**completed, "models": sorted(
        [_with_built_toolchain(row, completed) for row in original_public],
        key=lambda row: row["id"])}
    if public != expected_public:
        raise PublishError("public MAIN plan differs from completed plan")
    model_root = scope / "models"
    entries = list(model_root.iterdir()) if model_root.is_dir() else []
    ids = {row["id"] for row in original_public}
    if not ids or any(not item.is_dir() for item in entries) or {item.name for item in entries} != ids:
        raise PublishError("published MAIN model inventory differs from plan")

    drawing_plan = {"models": [{**row, "drawings": []} for row in original_public]}
    try:
        attach_drawing_artifacts(scope, drawing_plan)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        raise PublishError("invalid published drawing artifacts") from exc
    for row, observed in zip(original_public, drawing_plan["models"], strict=True):
        if row.get("drawings") != observed["drawings"]:
            raise PublishError("published drawing manifest differs from completed plan")
        paths = [row["commands"], *[v for v in row["native"].values() if v is not None]]
        paths.extend(item["path"] for item in row["snapshots"])
        for drawing in row["drawings"]:
            paths.extend(drawing[key] for key in ("path", "preview", "inspect"))
        for path in paths:
            _require_model_artifact(scope, row["id"], path)
    return completed


def _update_scope(
    *,
    worktree: Path,
    candidate_scope: Path,
    candidate_plan: dict,
    active_ids: set[str],
    namespace: str,
    full: bool,
) -> None:
    candidate_plan, private = _publication_plan(candidate_plan, candidate_scope, active_ids, namespace)
    published_scope = worktree / namespace
    existing_plan_path = published_scope / "build-plan.json"
    existing_plan = _read_plan(existing_plan_path) if existing_plan_path.is_file() else None

    if full:
        if {row["id"] for row in candidate_plan["models"]} != active_ids:
            raise PublishError("full publication must contain every active public model")
        if published_scope.exists():
            shutil.rmtree(published_scope)
        shutil.copytree(candidate_scope, published_scope)
        _copy_completed_plan(candidate_scope, published_scope)
        for case in private:
            case_path = published_scope / "models" / case
            if case_path.is_dir():
                shutil.rmtree(case_path)
        _write_plan(
            published_scope / "build-plan.json",
            _merge_plan(None, candidate_plan, active_ids=active_ids, full=True),
        )
        return

    merged = _merge_plan(existing_plan, candidate_plan, active_ids=active_ids, full=False)
    if "selected_targets" in candidate_plan:
        # A reviewed subset must not silently create an incomplete DEV inventory.
        if {row["id"] for row in merged["models"]} != active_ids:
            raise PublishError("partial target publication lacks active model output")
        rebuilt = {row["id"] for row in candidate_plan["models"]}
        for row in merged["models"]:
            if row["id"] in rebuilt:
                continue
            paths = [row["commands"], *[v for v in row["native"].values() if v is not None]]
            paths.extend(item["path"] for item in row["snapshots"])
            for drawing in row["drawings"]:
                paths.extend(drawing[key] for key in ("path", "preview", "inspect"))
            for path in paths:
                _require_model_artifact(published_scope, row["id"], path)
    published_models = published_scope / "models"
    if published_models.is_dir():
        for child in tuple(published_models.iterdir()):
            if child.is_dir() and child.name not in active_ids:
                shutil.rmtree(child)
    for row in candidate_plan["models"]:
        _copy_model(candidate_scope, published_scope, row["id"])
    _copy_run_reports(candidate_scope, published_scope)
    _write_plan(existing_plan_path, merged)


def _copy_completed_plan(candidate_scope: Path, published_scope: Path) -> None:
    """Keep the original executed plan, before public filtering or merging."""
    shutil.copy2(candidate_scope / "build-plan.json",
                 published_scope / "completed-build-plan.json")


def _copy_run_reports(candidate_scope: Path, published_scope: Path) -> None:
    """Retain the current candidate run, never stale run-level reports from the baseline."""
    published_scope.mkdir(parents=True, exist_ok=True)
    _copy_completed_plan(candidate_scope, published_scope)
    for name in ("host-performance.json", "performance.json", "native-batch-sessions.json"):
        target = published_scope / name
        target.unlink(missing_ok=True)
        source = candidate_scope / name
        if source.is_file():
            shutil.copy2(source, target)


def _update_test_scope(
    *,
    worktree: Path,
    candidate_scope: Path,
    candidate_plan: dict,
    active_ids: set[str],
    baseline_namespace: str,
    results: dict | None = None,
) -> None:
    """Materialize one complete rolling review scope from dev plus candidate."""
    if results is not None:
        _update_preview_scope(worktree, candidate_scope, candidate_plan,
                              active_ids, baseline_namespace, results)
        return

    candidate_plan, _ = _publication_plan(candidate_plan, candidate_scope, active_ids, "test")
    if baseline_namespace == "test" or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", baseline_namespace):
        raise PublishError("invalid rolling test baseline namespace")
    baseline_scope = worktree / baseline_namespace
    baseline_plan_path = baseline_scope / "build-plan.json"
    if not baseline_plan_path.is_file():
        raise PublishError(
            f"rolling test output requires durable {baseline_namespace!r} baseline"
        )

    require_regular_tree(baseline_scope)
    baseline_plan = _read_plan(baseline_plan_path)
    if baseline_plan.get("namespace") != baseline_namespace:
        raise PublishError("rolling test baseline namespace is invalid")

    baseline_ids = {row["id"] for row in baseline_plan["models"]
                    if isinstance(row, dict) and isinstance(row.get("id"), str)}
    if not baseline_ids <= active_ids:
        raise PublishError("rolling TEST cannot remove existing DEV public models")
    rows = {
        row["id"]: _with_built_toolchain(row, baseline_plan)
        for row in baseline_plan["models"]
        if isinstance(row, dict) and isinstance(row.get("id"), str) and row["id"] in active_ids
    }
    candidate_ids = {row["id"] for row in candidate_plan["models"]}
    rows.update((row["id"], row) for row in candidate_plan["models"])
    if set(rows) != active_ids:
        raise PublishError("rolling test output must contain every active public model")
    for model_id in active_ids - candidate_ids:
        if not (baseline_scope / "models" / model_id).is_dir():
            raise PublishError(f"missing rolling baseline model: {model_id}")

    published_scope = worktree / "test"
    if published_scope.exists():
        shutil.rmtree(published_scope)
    published_scope.mkdir(parents=True)
    for model_id in sorted(active_ids):
        origin = candidate_scope if model_id in candidate_ids else baseline_scope
        _copy_model(origin, published_scope, model_id)
    _copy_run_reports(candidate_scope, published_scope)
    _write_plan(published_scope / "build-plan.json",
                {**candidate_plan, "models": [rows[key] for key in sorted(rows)]})


def _update_preview_scope(worktree, candidate_scope, plan, active_ids,
                          baseline_namespace, results):
    """Overlay generated previews; retain old artifacts for failed builds."""
    if baseline_namespace == "test" or not re.fullmatch(
            r"[A-Za-z0-9][A-Za-z0-9._-]*", baseline_namespace):
        raise PublishError("invalid rolling test baseline namespace")
    baseline = worktree / baseline_namespace
    require_regular_tree(baseline)
    baseline_plan = _read_plan(baseline / "build-plan.json")
    if baseline_plan.get("namespace") != baseline_namespace:
        raise PublishError("rolling test baseline namespace is invalid")
    rows = {row["id"]: _with_built_toolchain(row, baseline_plan)
            for row in baseline_plan["models"]}
    if not set(rows) <= active_ids:
        raise PublishError("rolling TEST cannot remove existing DEV public models")
    origins = {model_id: baseline for model_id in rows}
    previous = worktree / "test"
    previous_rows = {}
    if (previous / "build-plan.json").is_file():
        require_regular_tree(previous)
        old_plan = _read_plan(previous / "build-plan.json")
        if old_plan.get("namespace") != "test":
            raise PublishError("invalid previous TEST scope")
        if old_plan.get("source_ref") == plan["source_ref"]:
            previous_rows = {row["id"]: _with_built_toolchain(row, old_plan)
                             for row in old_plan["models"] if row.get("commands")}
    selected = set()
    for row in plan["models"]:
        model_id = row["id"]
        if row.get("qualification_only", False):
            continue
        if model_id in selected or model_id not in active_ids:
            raise PublishError("invalid public TEST model selection")
        selected.add(model_id)
        result = results[model_id]
        if result["build_status"] == "passed":
            rows[model_id] = _with_built_toolchain(row, plan)
            origins[model_id] = candidate_scope
            preview = "current"
        else:
            if model_id in previous_rows:
                rows[model_id] = previous_rows[model_id]
                origins[model_id] = previous
            if model_id in rows:
                preview = "stale"
            else:
                rows[model_id] = {
                    **row, "commands": None, "built_source_sha": None,
                    "built_toolchain": None, "drawings": [], "snapshots": [],
                    "native": {key: None for key in row["native"]},
                }
                preview = "unavailable"
        rows[model_id] = {**rows[model_id], "review": {
            **result, "preview": preview, "source_sha": plan["source_sha"],
        }}
    if set(rows) != active_ids:
        raise PublishError("rolling TEST must describe every active public model")
    # Copy before replacing the old scope, including any last usable preview.
    with tempfile.TemporaryDirectory(prefix="cad-test-preview-", dir=worktree) as tmp:
        target = Path(tmp) / "test"
        target.mkdir()
        for model_id, origin in sorted(origins.items()):
            _copy_model(origin, target, model_id)
        _copy_run_reports(candidate_scope, target)
        shutil.copy2(candidate_scope / PREVIEW_MANIFEST, target / PREVIEW_MANIFEST)
        _write_plan(target / "build-plan.json",
                    {**plan, "models": [rows[key] for key in sorted(rows)]})
        if previous.exists():
            shutil.rmtree(previous)
        shutil.move(str(target), str(previous))


def _require_completed_build(candidate_scope: Path, plan: dict) -> None:
    """Apply the shared completion contract before any publication write."""
    try:
        require_completed_build(candidate_scope, plan)
    except ValueError as exc:
        raise PublishError(str(exc)) from exc


def _review_identity(value: dict) -> tuple[int, int, int]:
    if (not isinstance(value, dict) or set(value) != {"id", "number", "attempt"}
            or any(type(v) is not int or v < 1 for v in value.values())):
        raise PublishError("rolling test publication needs a valid workflow run identity")
    return value["number"], value["attempt"], value["id"]


def _review_replaces(worktree: Path, candidate: dict, review: dict) -> bool:
    """Compare review runs after each fetch, including a rejected push retry."""
    path = worktree / "test/build-plan.json"
    if not path.exists():
        return True
    previous = _read_plan(path)
    if "review_run" not in previous:
        return True  # First ordered publication replaces legacy review output.
    old = previous["review_run"]
    if (not isinstance(old, dict)
            or not isinstance(old.get("candidate_plan_sha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", old["candidate_plan_sha256"])):
        raise PublishError("invalid published review run identity")
    number, attempt, run_id = _review_identity(
        {key: value for key, value in review.items() if key != "candidate_plan_sha256"})
    old_number, old_attempt, old_id = _review_identity(
        {key: value for key, value in old.items() if key != "candidate_plan_sha256"})
    if (number == old_number) != (run_id == old_id):
        raise PublishError("inconsistent workflow run identity")
    if (number, attempt) < (old_number, old_attempt):
        raise PublishError("rolling test candidate is older than the published review")
    if number == old_number:
        if any(previous.get(key) != candidate.get(key) for key in ("source_ref", "source_sha")):
            raise PublishError("review retry has a different source")
        if attempt == old_attempt:
            if old != review:
                raise PublishError("review attempt has a different build plan")
            return False
    return True


def publish(
    *,
    repo: Path,
    namespace: str,
    source_ref: str,
    source_sha: str,
    full: bool = False,
    attempts: int = 3,
    review_run: dict | None = None,
    publisher_repo: Path | None = None,
) -> str | None:
    repo = repo.resolve()
    if namespace == "test" and (repo / "ci.yml").is_symlink():
        raise PublishError("unsafe candidate configuration")
    project = load_project(repo)
    permanent = {
        project.stable_branch,
        project.development_branch,
    }
    experimental = project.experimental_branch
    if experimental in (source_ref, namespace):
        if source_ref != experimental or namespace != experimental or not full:
            raise PublishError("EXP publication requires matching EXP source and full scope replacement")
        if publisher_repo is not None or review_run is not None:
            raise PublishError("EXP publication cannot use rolling review authorization")
    publication_repo, stable_sha = repo, None
    if namespace == "test":
        if source_ref in permanent:
            raise PublishError("test output must come from a temporary source branch")
        if not full:
            raise PublishError("test output must replace the complete test scope")
        _review_identity(review_run)
        publication_repo, stable_sha = _trusted_test_publisher(repo, project, publisher_repo)
    else:
        if publisher_repo is not None:
            raise PublishError("separate publisher checkout is only valid for test publication")
        if review_run is not None:
            raise PublishError("workflow review identity is only valid for test publication")
        if namespace not in permanent | {experimental}:
            raise BuildConfigError(f"cannot publish namespace {namespace!r}")
        if source_ref != namespace:
            raise PublishError(
                f"source ref {source_ref!r} must match build namespace {namespace!r}"
            )

    candidate_scope = repo / project.output_root / namespace
    require_regular_tree(candidate_scope)
    candidate_plan = _read_plan(candidate_scope / "build-plan.json")
    if candidate_plan.get("publication_previews", True) is not True:
        raise PublishError("Independent qualification output cannot be published")
    if candidate_plan.get("namespace") != namespace:
        raise PublishError("candidate plan namespace does not match publication scope")
    if candidate_plan.get("source_sha") != source_sha:
        raise PublishError("candidate plan source SHA does not match publication source")
    if candidate_plan.get("source_ref") != source_ref:
        raise PublishError("candidate plan source ref does not match publication source")
    if not candidate_plan["models"]:
        return None

    def require_fresh_inputs():
        if stable_sha is not None:
            _require_fresh_source(publication_repo, project.stable_branch, stable_sha)
        _require_fresh_source(publication_repo, source_ref, source_sha)

    require_fresh_inputs()
    if checked_out_sha(repo) != source_sha:
        raise PublishError("candidate source does not match the checked-out source")
    results = None
    if namespace == "test" and (candidate_scope / PREVIEW_MANIFEST).is_file():
        try:
            results = require_test_review(candidate_scope, candidate_plan)
        except (OSError, ValueError) as exc:
            raise PublishError(str(exc)) from exc
    else:
        _require_completed_build(candidate_scope, candidate_plan)
    if namespace == "test":
        if "review_run" in candidate_plan:
            raise PublishError("candidate plan must not contain published review metadata")
        review_run = {**review_run, "candidate_plan_sha256": plan_digest(candidate_plan)}
    owners = discover_models(repo, project)
    if namespace == experimental:
        if sum(owner.process for owner in owners) != 1:
            raise PublishError("EXP publication requires exactly one active owner")
        if candidate_plan.get("verification") not in {"full", "regression"}:
            raise PublishError("EXP publication requires full or regression verification")
    active_ids = active_variant_ids(owners)

    for attempt in range(1, attempts + 1):
        with tempfile.TemporaryDirectory(prefix="cad-build-publish-") as tmp:
            worktree = Path(tmp) / "build-branch"
            try:
                scopes = ((project.development_branch, namespace)
                          if namespace == "test" else (namespace,))
                _prepare_worktree(publication_repo, project.build_branch, worktree, scopes)
                if namespace == "test":
                    if not _review_replaces(worktree, candidate_plan, review_run):
                        require_fresh_inputs()
                        return _run(["git", "rev-parse", "HEAD"], cwd=worktree).stdout.strip()
                    _update_test_scope(
                        worktree=worktree,
                        candidate_scope=candidate_scope,
                        candidate_plan={**candidate_plan, "review_run": review_run},
                        active_ids=active_ids,
                        baseline_namespace=project.development_branch,
                        results=results,
                    )
                else:
                    _update_scope(
                        worktree=worktree,
                        candidate_scope=candidate_scope,
                        candidate_plan=candidate_plan,
                        active_ids=active_ids,
                        namespace=namespace,
                        full=full,
                    )
                _run(["git", "add", namespace], cwd=worktree)
                diff = _run(
                    ["git", "diff", "--cached", "--quiet"],
                    cwd=worktree,
                    check=False,
                )
                if diff.returncode not in (0, 1):
                    raise PublishError("cannot inspect staged build scope")
                if diff.returncode == 0:
                    require_fresh_inputs()
                    return _run(["git", "rev-parse", "HEAD"], cwd=worktree).stdout.strip()

                _run(
                    ["git", "commit", "-m", f"build: {namespace} {source_sha}"],
                    cwd=worktree,
                )
                commit = _run(["git", "rev-parse", "HEAD"], cwd=worktree).stdout.strip()
                require_fresh_inputs()
                push_started = perf_counter()
                pushed = _run(
                    [
                        "git",
                        "push",
                        "origin",
                        f"HEAD:refs/heads/{project.build_branch}",
                    ],
                    cwd=worktree,
                    check=False,
                )
                print(f"Build Git push: {namespace}; attempt {attempt}; "
                      f"{perf_counter() - push_started:.2f} s; "
                      f"{'accepted' if pushed.returncode == 0 else 'rejected'}",
                      flush=True)
                if pushed.returncode == 0:
                    return commit
            finally:
                _run(
                    ["git", "worktree", "remove", "--force", str(worktree)],
                    cwd=publication_repo,
                    check=False,
                )
                _run(["git", "worktree", "prune"], cwd=publication_repo, check=False)

        if attempt == attempts:
            raise PublishError(
                f"could not update {project.build_branch!r} after {attempts} attempts"
            )

    raise AssertionError("unreachable")


def publish_permanent(*, repo: Path, namespace: str, source_ref: str,
                      source_sha: str) -> str | None:
    """Publish a permanent build if this CI run actually produced a plan."""
    project = load_project(repo)
    if namespace not in (project.stable_branch, project.development_branch,
                         project.experimental_branch) or source_ref != namespace:
        raise PublishError("permanent publication needs a matching permanent source")
    output = repo / project.output_root
    scope = output / namespace
    plan = scope / "build-plan.json"
    stable = namespace == project.stable_branch
    decision = output / "stable-publication-verification.json"
    if stable and decision.is_file():
        try:
            data = json.loads(decision.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("invalid stable decision")
        except (OSError, ValueError) as exc:
            raise PublishError("invalid stable publication decision") from exc
        reused_output = data.get("reused_publication")
        if data.get("verification") == "reuse-pending":
            raise PublishError("MAIN output reuse has not completed software tests")
        if data.get("verification") == "reused" or reused_output is not None:
            # There is no newly executed plan on this route. Keep the durable
            # model source and files intact, including their previous proof.
            try:
                reused = data["reused"]
                proof = json.loads((output / "retained-promotion/reused-promotion-evidence/promotion-qualification.json")
                                   .read_text(encoding="utf-8"))
                if (data.get("verification") != "reused" or plan.exists()
                        or plan.is_symlink() or reused["stable_source_sha"] != source_sha
                        or not isinstance(reused["receipt"], dict) or proof != reused["receipt"]):
                    raise ValueError("reused output lacks matching promotion proof")
            except (OSError, ValueError, TypeError, KeyError) as exc:
                raise PublishError("stable output reuse requires matching retained promotion evidence") from exc
            require_current_main_output(repo, project, source_sha, reused_output)
            return None
    if not plan.is_file() or not plan.stat().st_size:
        return None
    if stable and decision.is_file():
        # CI owns the full proof validation. The publisher must not record
        # successful reuse when the validated archive has gone missing.
        try:
            data = json.loads(decision.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("invalid stable decision")
            reused = data.get("reused")
            if data.get("verification") == "baseline" or reused is not None:
                proof = json.loads((scope / "qualification/promotion-qualification.json")
                                   .read_text(encoding="utf-8"))
                if (data.get("verification") != "baseline"
                        or not isinstance(reused, dict)
                        or reused.get("stable_source_sha") != source_sha
                        or not isinstance(reused.get("receipt"), dict)
                        or proof != reused["receipt"]):
                    raise ValueError("stable decision does not match retained proof")
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise PublishError("stable publication requires matching retained promotion evidence") from exc
        shutil.copy2(decision, scope / decision.name)
    return publish(repo=repo, namespace=namespace, source_ref=source_ref,
                   source_sha=source_sha, full=stable or namespace == project.experimental_branch)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--namespace", required=True)
    parser.add_argument("--source-ref", required=True)
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--publisher-repo", type=Path,
                        help="separate exact stable checkout for rolling TEST writes")
    parser.add_argument("--review-run-id", type=int)
    parser.add_argument("--review-run-number", type=int)
    parser.add_argument("--review-run-attempt", type=int)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--full", action="store_true")
    mode.add_argument("--permanent", action="store_true")
    args = parser.parse_args(argv)

    kwargs = dict(repo=args.repo, namespace=args.namespace,
                  source_ref=args.source_ref, source_sha=args.source_sha)
    review_run = {"id": args.review_run_id, "number": args.review_run_number,
                  "attempt": args.review_run_attempt}
    if all(value is None for value in review_run.values()):
        review_run = None
    if args.permanent and (review_run is not None or args.publisher_repo is not None):
        parser.error("review identity and publisher checkout are only valid for test publication")
    commit = (publish_permanent(**kwargs) if args.permanent
              else publish(**kwargs, full=args.full, review_run=review_run,
                           publisher_repo=args.publisher_repo))
    if commit is None:
        print("No materialized model output; build branch unchanged")
    else:
        print(f"Build commit: {commit}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
