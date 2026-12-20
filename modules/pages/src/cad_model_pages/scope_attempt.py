"""Retain data-only CI evidence using the existing trusted MAIN writer."""
from __future__ import annotations

import base64
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import tempfile
from urllib import error, request
from zipfile import ZipFile

from .scope_auth import AuthorizationError

MAX_ZIP = 64 * 1024 * 1024
MAX_RECORD = 900 * 1024


def read_evidence(path, artifact):
    size, digest = artifact.get("size_in_bytes"), artifact.get("digest")
    if (type(size) is not int or not 0 < size <= MAX_ZIP
            or path.stat().st_size != size
            or not isinstance(digest, str)
            or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest)):
        raise AuthorizationError("invalid CI evidence archive size or digest")
    with path.open("rb") as stream:
        if "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise AuthorizationError("CI evidence archive digest mismatch")
    found = {}
    with ZipFile(path) as archive:
        for entry in archive.infolist():
            name = PurePosixPath(entry.filename).name
            if name not in ("ci-attempt.json", "build-plan.json"):
                continue
            if name in found or entry.is_dir() or not 0 < entry.file_size <= MAX_RECORD:
                raise AuthorizationError("ambiguous or oversized CI evidence record")
            # Read bounded JSON only. Never extract paths or run candidate code.
            with archive.open(entry) as stream:
                raw = stream.read(MAX_RECORD + 1)
            if len(raw) != entry.file_size:
                raise AuthorizationError("CI evidence record length mismatch")
            value = json.loads(raw)
            if not isinstance(value, dict):
                raise AuthorizationError("invalid CI evidence record")
            found[name] = value
    return found


def collect_attempt(*, repository, run_id, attempt, get, download):
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)
            or type(run_id) is not int or run_id < 1
            or type(attempt) is not int or attempt < 1):
        raise AuthorizationError("invalid CI attempt identity")
    prefix = f"/repos/{repository}"
    run = get(f"{prefix}/actions/runs/{run_id}/attempts/{attempt}")
    workflow = get(f"{prefix}/actions/workflows/ci.yml")
    sha, ref = run.get("head_sha", ""), run.get("head_branch")
    event = run.get("event")
    if (run.get("id") != run_id or run.get("run_attempt") != attempt
            or run.get("path") != ".github/workflows/ci.yml"
            or run.get("workflow_id") != workflow.get("id")
            or run.get("status") != "completed"
            or (run.get("repository") or {}).get("full_name") != repository
            or (run.get("head_repository") or {}).get("full_name") != repository
            or event not in ("pull_request", "push", "workflow_dispatch")
            or not re.fullmatch(r"[0-9a-f]{40}", sha)
            or not isinstance(ref, str) or not ref):
        raise AuthorizationError("not an exact same-repository CI attempt")
    qualification = re.fullmatch(r"Catalog qualification ([0-9a-f]{40})",
                                 run.get("display_title", ""))
    independent = event == "workflow_dispatch" and qualification
    source = qualification[1] if independent else sha
    suffix = f"{run_id}-{attempt}"
    names = ({f"catalog-qualification-{source}-{suffix}"} if independent else
             {f"cad-performance-{suffix}"} |
             ({f"cad-verification-{source}-{suffix}"} if event == "pull_request" else set()))
    artifacts = get(f"{prefix}/actions/runs/{run_id}/artifacts?per_page=100")["artifacts"]
    found, retained = {}, []
    for name in sorted(names):
        matches = [a for a in artifacts if a.get("name") == name and a.get("expired") is False]
        if not matches:
            continue
        if len(matches) != 1:
            raise AuthorizationError("ambiguous CI attempt artifact")
        item = matches[0]
        identity = item.get("workflow_run") or {}
        if (type(item.get("id")) is not int or item["id"] < 1
                or identity.get("id") != run_id or identity.get("head_sha") != sha
                or identity.get("head_branch") != ref
                or identity.get("repository_id") != run["repository"]["id"]
                or identity.get("head_repository_id") != run["head_repository"]["id"]):
            raise AuthorizationError("CI artifact belongs to another run")
        if not 0 < item.get("size_in_bytes", 0) <= MAX_ZIP:
            raise AuthorizationError("CI evidence artifact exceeds archive limit")
        with tempfile.TemporaryDirectory(prefix="ci-attempt-") as tmp:
            path = Path(tmp) / "evidence.zip"
            download(f"{prefix}/actions/artifacts/{item['id']}/zip", output=path)
            for key, value in read_evidence(path, item).items():
                if key in found and found[key] != value:
                    raise AuthorizationError("conflicting CI attempt evidence")
                found[key] = value
        retained.append({"id": item["id"], "name": name, "digest": item["digest"]})
    capture = found.get("ci-attempt.json")
    plan = found.get("build-plan.json")
    if capture is not None and (capture.get("schema") != 1
            or capture.get("run_id") != str(run_id)
            or capture.get("run_attempt") != str(attempt)
            or capture.get("source_sha") != source or capture.get("source_ref") != ref):
        raise AuthorizationError("CI capture identity mismatch")
    if plan is not None and (plan.get("source_sha") != source or plan.get("source_ref") != ref):
        raise AuthorizationError("CI plan identity mismatch")
    return {"schema": 1, "run_id": run_id, "attempt": attempt, "source_sha": source,
            "source_ref": ref, "conclusion": run.get("conclusion"),
            "capture": capture, "plan": plan, "artifacts": retained}


def _request(repository, path, *, body=None):
    req = request.Request(f"https://api.github.com/repos/{repository}/{path}",
                          data=json.dumps(body).encode() if body is not None else None,
                          method="PUT" if body is not None else "GET",
                          headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}",
                                   "Accept": "application/vnd.github+json",
                                   "X-GitHub-Api-Version": "2022-11-28",
                                   "Content-Type": "application/json"})
    with request.urlopen(req, timeout=30) as response:
        return json.load(response)


def write_once(repository, record, *, api=_request):
    path = f"ci-history/{record['run_id']}/{record['attempt']}.json"
    raw = (json.dumps(record, sort_keys=True, indent=2) + "\n").encode()
    if len(raw) > MAX_RECORD:
        raise AuthorizationError("CI attempt record exceeds durable archive limit")
    endpoint = f"contents/{path}"
    for _ in range(3):
        try:
            old = api(repository, endpoint + "?ref=build")
        except error.HTTPError as exc:
            if exc.code != 404:
                raise
        else:
            if base64.b64decode(old["content"]) != raw:
                raise AuthorizationError("CI attempt archive is immutable")
            return path
        try:
            api(repository, endpoint, body={"branch": "build",
                "message": f"ci: retain attempt {record['run_id']}/{record['attempt']}",
                "content": base64.b64encode(raw).decode()})
            return path
        except error.HTTPError as exc:
            if exc.code not in (409, 422):
                raise
    raise AuthorizationError("CI attempt archive write did not converge")
