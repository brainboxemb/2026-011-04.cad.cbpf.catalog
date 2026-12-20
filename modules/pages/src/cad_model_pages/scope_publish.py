"""Trusted entry point for static Pages publication and TEST reconciliation."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from time import monotonic, sleep

from .history import SourceInputError, require_clean_input
from .scope_archive import unpack
from .scope_attempt import collect_attempt, write_once
from .scope_auth import AuthorizationError, PERMANENT, PAGES, bind_manifest, resolve_run
from .scope_git import publish_scope
from .scope_lifecycle import sync_test_index
from .scope_package import verify_package


def _api(path, *, output=None):
    if not path.startswith("/repos/"):
        raise AuthorizationError("unexpected GitHub API path")
    args = ["gh", "api", "--hostname", "github.com", path]
    if output is None:
        return json.loads(subprocess.check_output(args))
    with output.open("xb") as stream:
        subprocess.run(args, stdout=stream, check=True)


def _require_trusted_checkout(repository: str, repo: Path):
    """A live invocation must be from the currently accepted MAIN checkout."""
    if (os.environ.get("GITHUB_REPOSITORY") != repository
            or os.environ.get("GITHUB_REF") != "refs/heads/main"):
        raise AuthorizationError("live publisher requires the MAIN workflow")
    sha = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    if sha != os.environ.get("GITHUB_SHA"):
        raise AuthorizationError("publisher checkout is not the workflow revision")
    try:
        require_clean_input(repo, sha, "ci.yml", "site", "modules/pages",
                            ".github/workflows/pages-publish.yml")
    except SourceInputError as exc:
        raise AuthorizationError(str(exc)) from exc
    ref = subprocess.check_output(
        ["git", "ls-remote", "--heads", f"https://github.com/{repository}", "refs/heads/main"],
        text=True).split()
    if ref != [sha, "refs/heads/main"]:
        raise AuthorizationError("trusted publisher revision has moved")


def wait_for_completed_permanent(*, get, repository: str, run_id: int,
                                 attempt: int, renderer: str, timeout=90,
                                 interval=2, clock=monotonic, pause=sleep):
    """Wait for the exact permanent producer's notification job to finish.

    A workflow dispatch can arrive before GitHub marks its originating run
    completed. Poll only that run. Never switch to a newer attempt or a
    different workflow. The normal artifact authorization follows this wait.
    """
    if (type(run_id) is not int or run_id < 1 or type(attempt) is not int
            or attempt < 1 or not re.fullmatch(r"[0-9a-f]{40}", renderer)):
        raise AuthorizationError("invalid permanent notification identity")
    deadline = clock() + timeout
    while True:
        run = get(f"/repos/{repository}/actions/runs/{run_id}")
        if (run.get("id") != run_id or run.get("run_attempt") != attempt
                or run.get("head_sha") != renderer or run.get("path") != PAGES
                or run.get("event") != "workflow_dispatch"
                or run.get("head_branch") not in PERMANENT
                or (run.get("repository") or {}).get("full_name") != repository
                or (run.get("head_repository") or {}).get("full_name") != repository):
            raise AuthorizationError("notification is not the exact permanent producer")
        if run.get("status") == "completed":
            return
        if run.get("status") not in {"queued", "in_progress", "waiting", "pending", "requested"}:
            raise AuthorizationError("unexpected producer run state")
        if clock() >= deadline:
            raise AuthorizationError("permanent producer did not finish within notification limit")
        pause(interval)


def publish_run(*, repository: str, run_id: int, attempt: int, renderer: str,
                execute: bool, repo: Path = Path.cwd(), get=_api, download=_api,
                wait_for_completion: bool = False):
    """Resolve and verify a single run, then optionally commit its static scope."""
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise AuthorizationError("invalid repository")
    if execute:
        _require_trusted_checkout(repository, repo)
    if wait_for_completion:
        wait_for_completed_permanent(get=get, repository=repository, run_id=run_id,
                                     attempt=attempt, renderer=renderer)
    def resolve():
        return resolve_run(get=get, repository=repository, run_id=run_id,
                           attempt=attempt, renderer=renderer)
    request = resolve()
    if request is None:
        print("No authorized static Pages package in this run", flush=True)
        return None
    def require_current():
        if resolve() != request:
            raise AuthorizationError("workflow, artifact or review changed before publication")
        if execute:
            _require_trusted_checkout(repository, repo)
    artifact = request["run"]["artifact"]
    prefix = f"/repos/{repository}"
    with tempfile.TemporaryDirectory(prefix="pages-artifact-") as tmp:
        root = Path(tmp)
        archive = root / "package.zip"
        download(f"{prefix}/actions/artifacts/{artifact}/zip", output=archive)
        unpack(archive, root / "package", digest=request["artifact_digest"],
               size=request["artifact_size"])
        package = root / "package"
        manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
        identity = bind_manifest(request, manifest)
        verify_package(package / "site", manifest, identity)
        require_current()
        if not execute:
            print(f"Verified authorized {request['scope']} package {artifact}; no writes",
                  flush=True)
            return identity
        index_options = {}
        if request["scope"] == "test":
            index_options = {"repository": repository,
                             "get_review": lambda n: get(f"{prefix}/pulls/{n}")}
        commit = publish_scope(origin=f"https://github.com/{repository}",
                               site=package / "site", manifest=manifest, expected=identity,
                               source_ref=request["source_ref"], run=request["run"],
                               require_current=require_current, **index_options)
        print(f"Published {request['scope']} at {commit}", flush=True)
        return commit


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--execute", action="store_true")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("completed-run")
    run.add_argument("--run", type=int, required=True)
    run.add_argument("--attempt", type=int, required=True)
    run.add_argument("--renderer", required=True)
    run.add_argument("--wait-for-completion", choices=("true", "false"), default="false")
    sub.add_parser("reconcile-test")
    audit = sub.add_parser("archive-ci-attempt")
    audit.add_argument("--run", type=int, required=True)
    audit.add_argument("--attempt", type=int, required=True)
    args = parser.parse_args(argv)
    if args.command == "completed-run":
        publish_run(repository=args.repository, run_id=args.run, attempt=args.attempt,
                    renderer=args.renderer, execute=args.execute, repo=args.repo,
                    wait_for_completion=args.wait_for_completion == "true")
    elif args.command == "archive-ci-attempt":
        if not args.execute:
            raise AuthorizationError("CI archive requires an explicit live invocation")
        _require_trusted_checkout(args.repository, args.repo)
        record = collect_attempt(repository=args.repository, run_id=args.run,
                                 attempt=args.attempt, get=_api, download=_api)
        _require_trusted_checkout(args.repository, args.repo)
        path = write_once(args.repository, record)
        print(f"Retained CI attempt: {path}", flush=True)
    else:
        if not args.execute:
            raise AuthorizationError("TEST reconciliation requires an explicit live invocation")
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repository):
            raise AuthorizationError("invalid repository")
        _require_trusted_checkout(args.repository, args.repo)
        commit, retired = sync_test_index(
            origin=f"https://github.com/{args.repository}", repository=args.repository,
            get_review=lambda n: _api(f"/repos/{args.repository}/pulls/{n}"))
        print(f"TEST index {commit}; retired {retired}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
