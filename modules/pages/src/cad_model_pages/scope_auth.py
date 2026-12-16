"""Authorize one static Pages package using trusted GitHub API metadata."""
from __future__ import annotations

import re

from .scope_package import destination_parts


class AuthorizationError(RuntimeError):
    """The completed run cannot authorize the requested Pages update."""


PERMANENT = {"main", "dev", "exp"}
PAGES = ".github/workflows/pages.yml"
CI = ".github/workflows/ci.yml"


def _positive(value):
    return type(value) is int and value > 0


def _repo(value, name, repo_id):
    return (isinstance(value, dict) and value.get("full_name") == name
            and value.get("id") == repo_id)


def _login(value, owner):
    return (isinstance(value, dict) and isinstance(value.get("login"), str)
            and value["login"].casefold() == owner.casefold())


def _inventory(data, key):
    rows = data.get(key)
    if (not isinstance(rows, list) or data.get("total_count") != len(rows)
            or any(not isinstance(row, dict) for row in rows)):
        raise AuthorizationError(f"incomplete {key} inventory")
    return rows


def resolve_run(*, get, repository: str, run_id: int, attempt: int,
                renderer: str) -> dict | None:
    """Derive the route from the exact trusted workflow_run event.

    get is a trusted JSON API client. None means no static package was requested.
    The package cannot choose a scope, review number or renderer.
    """
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)
            or not _positive(run_id) or not _positive(attempt)
            or not re.fullmatch(r"[0-9a-f]{40}", renderer)):
        raise AuthorizationError("invalid event identity")
    prefix = f"/repos/{repository}"
    run = get(f"{prefix}/actions/runs/{run_id}")
    path = run.get("path")
    if path not in {PAGES, CI}:
        raise AuthorizationError("unexpected workflow")
    workflow = get(f"{prefix}/actions/workflows/{path.rsplit('/', 1)[1]}")
    repo_id = (run.get("repository") or {}).get("id")
    branch = run.get("head_branch")
    if (not _positive(repo_id)
            or not _repo(run.get("repository"), repository, repo_id)
            or not _repo(run.get("head_repository"), repository, repo_id)
            or workflow.get("path") != path or not _positive(workflow.get("id"))
            or run.get("workflow_id") != workflow["id"]
            or run.get("id") != run_id or run.get("run_attempt") != attempt
            or run.get("head_sha") != renderer or run.get("status") != "completed"
            or not _positive(run.get("run_number"))
            or not isinstance(branch, str) or not branch
            or "\r" in branch or "\n" in branch):
        raise AuthorizationError("not the exact same-repository completed run")
    if path == PAGES:
        if run.get("event") != "workflow_dispatch" or branch not in PERMANENT:
            return None
        scope = branch
        pattern = re.compile(rf"cad-pages-v1-{scope}-{run_id}-{attempt}")
        job_name = "pages-render"
    else:
        if run.get("event") != "pull_request" or branch in PERMANENT:
            return None
        scope = "test"
        pattern = re.compile(rf"cad-pages-v1-test-pr-([1-9][0-9]*)-{run_id}-{attempt}")
        job_name = "pages-review"
    artifacts = _inventory(
        get(f"{prefix}/actions/runs/{run_id}/artifacts?per_page=100"), "artifacts")
    candidates = [(row, match) for row in artifacts
                  if (match := pattern.fullmatch(str(row.get("name", ""))))]
    if not candidates:
        return None
    if len(candidates) != 1:
        raise AuthorizationError("ambiguous static artifacts")
    artifact, match = candidates[0]
    review = int(match[1]) if scope == "test" else None
    if run.get("conclusion") not in ({"success", "failure"} if review else {"success"}):
        raise AuthorizationError("workflow did not finish in a publishable state")
    if review is not None:
        owner = repository.split("/", 1)[0]
        pr = get(f"{prefix}/pulls/{review}")
        head, base = pr.get("head") or {}, pr.get("base") or {}
        if (pr.get("number") != review or pr.get("state") != "open"
                or head.get("ref") != branch or head.get("sha") != renderer
                or not _repo(head.get("repo"), repository, repo_id)
                or base.get("ref") != "dev"
                or not _repo(base.get("repo"), repository, repo_id)
                or not _login(pr.get("user"), owner)
                or not _login(run.get("actor"), owner)
                or not _login(run.get("triggering_actor"), owner)):
            raise AuthorizationError("TEST requires a current owner-authorized DEV review")
        if run.get("pull_requests") and not any(
                row.get("number") == review for row in run["pull_requests"]):
            raise AuthorizationError("run belongs to another review")
    origin = artifact.get("workflow_run") or {}
    if (artifact.get("expired") is not False
            or not _positive(artifact.get("id"))
            or not _positive(artifact.get("size_in_bytes"))
            or not isinstance(artifact.get("digest"), str)
            or not re.fullmatch(r"sha256:[0-9a-f]{64}", artifact["digest"])
            or origin.get("id") != run_id or origin.get("head_sha") != renderer
            or origin.get("head_branch") != branch
            or origin.get("repository_id") != repo_id
            or origin.get("head_repository_id") != repo_id):
        raise AuthorizationError("artifact origin does not match the run")
    jobs = _inventory(get(
        f"{prefix}/actions/runs/{run_id}/attempts/{attempt}/jobs?per_page=100"), "jobs")
    matching = [job for job in jobs if job.get("name") == job_name]
    if len(matching) != 1:
        raise AuthorizationError("missing or ambiguous Pages producer")
    job = matching[0]
    if (job.get("run_id") != run_id or job.get("run_attempt") != attempt
            or job.get("head_sha") != renderer or job.get("status") != "completed"
            or job.get("conclusion") != "success"):
        raise AuthorizationError("Pages producer did not pass")
    uploads = [step for step in job.get("steps", [])
               if step.get("name") == "Upload static Pages package"]
    if (len(uploads) != 1 or uploads[0].get("status") != "completed"
            or uploads[0].get("conclusion") != "success"):
        raise AuthorizationError("static package upload did not pass")
    return {"scope": scope, "review": review, "source_ref": branch,
            "renderer": renderer, "artifact_digest": artifact["digest"],
            "artifact_size": artifact["size_in_bytes"], "run": {
                "workflow": workflow["id"], "id": run_id, "number": run["run_number"],
                "attempt": attempt, "artifact": artifact["id"],
            }}


def bind_manifest(request: dict, manifest: dict) -> dict:
    """Bind the untrusted file manifest to the independently authorized route."""
    if (not isinstance(manifest, dict) or set(manifest) != {"schema", "identity", "files"}
            or type(manifest["schema"]) is not int or manifest["schema"] != 1):
        raise AuthorizationError("unsupported static package schema")
    identity = manifest["identity"]
    destination_parts(identity)
    if any(identity[key] != request[key] for key in ("scope", "review", "renderer")):
        raise AuthorizationError("package route or renderer differs from the authorized run")
    if identity["scope"] == "test" and identity["build"] is not None:
        raise AuthorizationError("TEST must carry self-contained review output")
    return identity
