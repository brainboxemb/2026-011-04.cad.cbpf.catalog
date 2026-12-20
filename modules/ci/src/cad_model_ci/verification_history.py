"""Read retained CAD reports without changing build or qualification decisions."""
from __future__ import annotations

import argparse
import base64
import hashlib
from concurrent.futures import ThreadPoolExecutor
from fnmatch import fnmatchcase
from functools import partial
import json
import os
from pathlib import Path
from urllib import error
import re
import subprocess
import tempfile

from cad_model_build.plan import plan_digest, require_completed_build

from .config import load_project
from .history import _json, changed_paths
from .items import discover_models
from .promotion import git


SHA = re.compile(r"[0-9a-f]{40}")
PROFILES = ("baseline", "focused", "regression", "full")


def read_json(path):
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def run_identity(run, repository, branch, api, token):
    """Bind the plan to a permanent lane or a real same-repository PR."""
    if (run.get("path") != ".github/workflows/ci.yml"
            or run.get("status") != "completed"
            or (run.get("repository") or {}).get("full_name") != repository
            or (run.get("head_repository") or {}).get("full_name") != repository):
        return None
    ref = run.get("head_branch")
    sha = run.get("head_sha", "")
    if not SHA.fullmatch(sha):
        return None
    title = run.get("display_title", "")
    event = run.get("event")
    if event == "pull_request":
        match = re.fullmatch(r"CI ([0-9]+)/merge", title)
        if not match:
            return None
        pr = _json(f"{api}/pulls/{match[1]}", token)
        head, base = pr.get("head", {}), pr.get("base", {})
        if (head.get("ref") != ref or base.get("ref") != branch
                or (head.get("repo") or {}).get("full_name") != repository
                or (base.get("repo") or {}).get("full_name") != repository):
            return None
        return "candidate", ref, sha
    if ref != branch or event not in ("push", "workflow_dispatch"):
        return None
    match = re.fullmatch(r"Catalog qualification ([0-9a-f]{40})", title)
    if event == "workflow_dispatch" and match:
        return "independent", ref, match[1]
    if title.startswith("Publish TEST "):
        return None
    return "permanent", ref, sha


def artifact_names(run, identity, artifacts, *, allow_legacy=True):
    """Legacy names do not prove which rerun produced an archive."""
    kind, _, sha = identity
    run_id = run["id"]
    attempt = run["run_attempt"]
    bases = ([f"catalog-qualification-{sha}-{run_id}"] if kind == "independent"
             else [f"cad-performance-{run_id}"] +
             ([f"cad-verification-{sha}-{run_id}"] if kind == "candidate" else []))
    result = []
    for base in bases:
        exact = f"{base}-{attempt}"
        permitted = {exact, base} if attempt == 1 and allow_legacy else {exact}
        matches = [a for a in artifacts if a.get("name") in permitted
                   and a.get("expired") is False
                   and (a.get("workflow_run") or {}).get("id") == run_id
                   and (a.get("workflow_run") or {}).get("head_sha") == run["head_sha"]
                   and (a.get("workflow_run") or {}).get("head_branch") == run["head_branch"]
                   and (a.get("workflow_run") or {}).get("repository_id") == run["repository"]["id"]
                   and (a.get("workflow_run") or {}).get("head_repository_id") == run["repository"]["id"]]
        if len(matches) == 1:
            result.append(matches[0]["name"])
    return result


def independent_selection_matches(selection, plan):
    """Match the actual independent owner selection and verification overrides."""
    if (not isinstance(selection, dict)
            or selection.get("source_sha") != plan.get("source_sha")
            or selection.get("verification") != plan.get("verification")):
        return False
    selected = selection.get("models")
    overrides = selection.get("full_models")
    if (not isinstance(selected, list) or not isinstance(overrides, list)
            or not all(isinstance(item, str) for item in selected + overrides)):
        return False
    owners = {model["owner"] for model in plan["models"]}
    if (len(set(selected)) != len(selected) or set(selected) != owners
            or len(set(overrides)) != len(overrides) or not set(overrides) <= owners
            or (overrides and plan["verification"] != "regression")):
        return False
    targets = selection.get("targets")
    if targets is not None and (not isinstance(targets, list)
                                or not all(isinstance(item, str) for item in targets)
                                or len(set(targets)) != len(targets)
                                or set(targets) != {row["id"] for row in plan["models"]}):
        return False
    return all(model["verification"] == (
        "full" if model["owner"] in overrides else plan["verification"])
        for model in plan["models"])


def attempt_audit(run, identity, archives=()):
    """Describe every attempt, without treating a request as execution evidence."""
    captures = [read_json(p) for root in archives for p in root.rglob("ci-attempt.json")]
    plans = [read_json(p) for root in archives for p in root.rglob("build-plan.json")]
    return audit_evidence(run, identity, captures, plans)


def audit_evidence(run, identity, captures, plans):
    kind, ref, sha = identity
    record = {
        "run": run["id"], "attempt": run["run_attempt"], "date": run["run_started_at"],
        "workflow": run["conclusion"], "kind": kind, "source_ref": ref, "source_sha": sha,
        "config": None, "selection": None, "planned_targets": None, "plan_sha256": None,
    }
    if captures:
        capture = captures[0]
        if (any(item != capture for item in captures[1:]) or capture.get("schema") != 1
                or capture.get("run_id") != str(run["id"])
                or capture.get("run_attempt") != str(run["run_attempt"])
                or capture.get("source_sha") != sha or capture.get("source_ref") != ref):
            raise ValueError("CI attempt capture identity mismatch")
        config = capture.get("config")
        if not isinstance(config, dict) or set(config) != {"build.yml", "ci.yml"}:
            raise ValueError("Invalid CI configuration capture")
        for value in config.values():
            if value is None:
                continue
            if value.get("source_sha") != sha:
                raise ValueError("CI configuration source mismatch")
            if value.get("status") == "not-a-regular-file":
                continue
            if value.get("encoding") == "utf-8":
                raw = value["content"].encode("utf-8")
            elif value.get("encoding") == "base64":
                raw = base64.b64decode(value["content"], validate=True)
            else:
                raise ValueError("Invalid CI configuration encoding")
            blob = hashlib.sha1(f"blob {len(raw)}".encode() + bytes(1) + raw).hexdigest()
            if value.get("blob_sha") != blob:
                raise ValueError("CI configuration blob mismatch")
        selection = capture.get("selection")
        if selection is not None and not isinstance(selection, dict):
            raise ValueError("Invalid CI selection capture")
        record.update(config=config, selection=selection)
    if plans:
        plan = plans[0]
        if (any(item != plan for item in plans[1:]) or plan.get("source_sha") != sha
                or plan.get("source_ref") != ref):
            raise ValueError("CI audit build plan identity mismatch")
        targets = [row["id"] for row in plan["models"]]
        selection = record["selection"]
        if selection is not None and set(selection["effective_targets"]) != set(targets):
            raise ValueError("CI audit effective selection differs from plan")
        record.update(planned_targets=targets, plan_sha256=plan_digest(plan))
    return record


def durable_attempt(run, identity, api, token):
    """Recover the write-once audit record when Actions evidence is gone."""
    path = f"ci-history/{run['id']}/{run['run_attempt']}.json"
    try:
        item = _json(f"{api}/contents/{path}?ref=build", token)
    except error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise
    value = json.loads(base64.b64decode(item["content"]))
    if (value.get("schema") != 1 or value.get("run_id") != run["id"]
            or value.get("attempt") != run["run_attempt"]
            or value.get("source_sha") != identity[2] or value.get("source_ref") != identity[1]
            or value.get("conclusion") != run["conclusion"]):
        raise ValueError("Durable CI attempt identity mismatch")
    captures = [value["capture"]] if value.get("capture") is not None else []
    plans = [value["plan"]] if value.get("plan") is not None else []
    audit = audit_evidence(run, identity, captures, plans)
    audit["archive_path"] = path
    return audit


def collect_records(run, identity, branch, archives):
    """Combine the existing plan, completion and per-variant evidence files."""
    kind, ref, sha = identity
    plans = [p for root in archives for p in root.rglob("build-plan.json")]
    if not plans:
        return []
    plan = read_json(plans[0])
    if any(read_json(p) != plan for p in plans[1:]):
        raise ValueError("Conflicting build plans")
    if (plan.get("source_sha") != sha or plan.get("source_ref") != ref
            or plan.get("namespace") not in
            ((branch, "test") if kind == "candidate" else (branch,))):
        raise ValueError("Build plan does not match run identity")
    if kind == "independent" and plan.get("publication_previews") is not False:
        raise ValueError("Independent qualification plan has publication previews")

    # A legacy performance archive may have its common directory stripped
    # by upload-artifact. Bind it by the host report's exact plan digest,
    # not by a guessed directory name.
    folders = {p.parent for p in plans}
    hosts = [p for root in archives for p in root.rglob("host-performance.json")]
    for path in hosts:
        value = read_json(path)
        if value.get("source_sha") == sha and value.get("plan_sha256") == plan_digest(plan):
            folders.add(path.parent)

    def evidence(relative):
        found = [read_json(folder / relative) for folder in folders
                 if (folder / relative).is_file()]
        if not found:
            return {}
        if any(value != found[0] for value in found[1:]):
            raise ValueError(f"Conflicting build evidence: {relative}")
        return found[0]

    host = evidence("host-performance.json")
    if host and (host.get("source_sha") != sha or host.get("plan_sha256") != plan_digest(plan)):
        raise ValueError("Host completion does not match build plan")
    complete = False
    if host and host.get("status") == "passed":
        for folder in folders:
            if read_json(folder / "host-performance.json") == host:
                require_completed_build(folder, plan)
                complete = True
                break

    independent_selection = False
    if kind == "independent":
        selections = [read_json(p) for root in archives
                      for p in root.rglob("qualification-selection.json")]
        independent_selection = (len(selections) == 1
                                 and independent_selection_matches(selections[0], plan))

    performance = evidence("performance.json")
    if performance and performance.get("source_sha") != sha:
        raise ValueError("Performance does not match source")
    profiles = {item["id"]: item for item in performance.get("models", [])}
    provenance = {
        "forge": plan.get("forge") or {},
        "solidcraft": plan.get("solidcraft") or {},
        "runtime_image": host.get("runtime_image") or {},
        "plan_sha256": plan_digest(plan),
    }
    rows = []
    seen = set()
    for model in plan["models"]:
        variant = model["id"]
        profile = model["verification"]
        if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", variant)
                or variant in seen or model.get("built_source_sha") != sha
                or profile not in PROFILES):
            raise ValueError("Invalid model evidence identity")
        seen.add(variant)
        scope = evidence(f"models/{variant}/verification-scope.json")
        if scope and scope.get("profile") != profile:
            raise ValueError("Variant verification profile mismatch")
        measurement = evidence(f"models/{variant}/measurements.json")
        timing = profiles.get(variant, {})
        full = (complete and run.get("conclusion") == "success"
                and profile == "full" and scope.get("status") == "passed"
                and scope.get("qualification") == "performed"
                and scope.get("model_contract") is True
                and isinstance(measurement, list) and bool(measurement))
        rows.append({
            "variant": variant, "owner": model["owner"], "profile": profile,
            "source_sha": sha, "source_ref": ref, "kind": kind,
            "run": run["id"], "attempt": run["run_attempt"],
            "date": run["run_started_at"], "workflow": run["conclusion"],
            "result": scope.get("status", "not recorded"),
            "coverage": scope.get("qualification", "not recorded"),
            "seconds": timing.get("elapsed_seconds"), "full": full,
            "independent_full": full and kind == "independent" and independent_selection,
            **provenance,
        })
    return rows


def latest_records(records):
    """A later limited or failed attempt cannot replace successful full evidence."""
    groups = {}
    for row in sorted(records, key=lambda x: (x["date"], x["run"], x["attempt"]), reverse=True):
        group = groups.setdefault(row["variant"], {"latest": row, "profiles": {}})
        group["profiles"].setdefault(row["profile"], row)
        if row["full"]:
            group.setdefault("full", row)
        if row["independent_full"]:
            group.setdefault("independent", row)
    return groups


def relevant_change(paths, owner, owners, repo):
    """Use declared source watches and transitive dependencies conservatively."""
    pending = [owner]
    visited = set()
    watches = []
    while pending:
        model = pending.pop()
        if model.id in visited:
            continue
        visited.add(model.id)
        watches.extend(model.watch)
        watches.append(model.root.relative_to(repo).as_posix() + "/**")
        pending.extend(owners[dep] for dep in model.dependencies)
    for path in paths:
        if path == "build.yml" or path.startswith("docs/"):
            continue
        if not path.startswith("models/"):
            return True
        if any(fnmatchcase(path, pattern) for pattern in watches):
            return True
    return False


def currency(repo, owner, owners, row, target, cache):
    if not row:
        return "unknown"
    sha = row["source_sha"]
    if sha == target:
        return "exact revision"
    if sha not in cache:
        cache[sha] = changed_paths(repo, sha, target)
    paths = cache[sha]
    if paths is None:
        return "unknown (history unavailable or non-ancestor)"
    return "stale" if relevant_change(paths, owner, owners, repo) else "declared inputs unchanged"


def render(repo, models, records, target, repository, branch, window, notes, *, audits=None):
    groups = latest_records(records)
    owners = {model.id: model for model in models}
    cache = {}

    def run_link(row):
        url = f"https://github.com/{repository}/actions/runs/{row['run']}/attempts/{row['attempt']}"
        return f"[{row['date'][:10]} #{row['run']}.{row['attempt']}]({url})"

    def link(row):
        if not row:
            return "—"
        seconds = "—" if row["seconds"] is None else f"{row['seconds']:.2f} s"
        return (f"{run_link(row)} "
                f"{row['kind']}, {row['profile']}, {row['result']} "
                f"(CI {row['workflow']}), {seconds}, `{row['source_sha'][:8]}`")

    def cell(value):
        return str(value).replace("|", "&#124;").replace("\n", " ")

    def code(value):
        return f"`{cell(value)}`" if value else "unknown"

    displayed = {}
    profile_rows = []
    lines = ["# Catalog verification overview", "",
             f"Lane: `{branch}`; target revision: `{target}`.",
             f"Search window: {window} recent workflow records; "
             f"{len(records)} variant results recovered.", "",
             "Only retained, identifiable evidence is shown. Unknown does not mean failed. "
             "A full candidate is not an independent DEV qualification. "
             "This overview does not authorize promotion.", "",
             "| Variant | Selection | Latest recorded attempt | Latest successful full run | "
             "Latest independent full qualification | Full-run currency |",
             "|---|---|---|---|---|---|"]
    for owner in sorted(models, key=lambda item: item.id):
        for variant in sorted(owner.variants, key=lambda item: item.id):
            group = groups.get(variant.id, {})
            selection = "active" if owner.process else "parked"
            if variant.qualification_only:
                selection += ", qualification only"
            lines.append(f"| {variant.id} | {selection} | {link(group.get('latest'))} | "
                         f"{link(group.get('full'))} | {link(group.get('independent'))} | "
                         f"{currency(repo, owner, owners, group.get('full'), target, cache)} |")
            per_profile = group.get("profiles", {})
            profile_rows.append(f"| {variant.id} | " + " | ".join(
                link(per_profile.get(profile)) for profile in PROFILES) + " |")
            for row in (group.get("latest"), group.get("full"),
                        group.get("independent"), *per_profile.values()):
                if row is not None:
                    displayed[(row["run"], row["attempt"])] = row
    lines += ["", "## Latest recorded attempt by verification profile", "",
              "Each cell shows the latest recorded attempt for that profile, whether or not it passed. "
              "A missing record is not a failed test.", "",
              "| Variant | Baseline | Focused | Regression | Full |",
              "|---|---|---|---|---|", *profile_rows,
              "", "## Run provenance", "",
              "The table identifies the exact plan and configured toolchain for each displayed run. "
              "The observed runtime digest comes from its host report, not from the configured image tag.", "",
              "| Run / attempt | Started (UTC) | Source ref / SHA | CBPF snapshot / SHA | "
              "SolidCraft version / configured image | Observed runtime digest | Plan SHA-256 |",
              "|---|---|---|---|---|---|---|"]
    for row in sorted(displayed.values(), key=lambda x: (x["date"], x["run"], x["attempt"]), reverse=True):
        forge, solidcraft = row.get("forge", {}), row.get("solidcraft", {})
        digests = row.get("runtime_image", {}).get("repo_digests") or []
        observed = ", ".join(code(digest) for digest in digests) if digests else "unknown"
        lines.append(f"| {run_link(row)} | {cell(row['date'])} | "
                     f"{code(row['source_ref'])} / {code(row['source_sha'])} | "
                     f"{code(forge.get('snapshot'))} / {code(forge.get('version'))} | "
                     f"{code(solidcraft.get('version'))} / {code(solidcraft.get('image'))} | "
                     f"{observed} | {code(row.get('plan_sha256'))} |")
    if audits is not None:
        lines += ["", "## CI attempt configuration history", "",
                  "The request and resolved selection are not evidence of completed execution. "
                  "See the attempt and its original artifact for the observed results.", "",
                  "| Run / attempt | Result | Exact source | Configuration | Request / reason | "
                  "Requested targets | Effective targets | Tasks / profile | Resolved plan |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for audit in sorted(audits, key=lambda x: (x["date"], x["run"], x["attempt"]), reverse=True):
            sha = audit["source_sha"]
            config = audit["config"]
            selection = audit["selection"] or {}
            request_sha = selection.get("request_source_sha") or sha
            links = []
            for name in ("build.yml", "ci.yml"):
                revision = request_sha if name == "build.yml" else sha
                value = config.get(name) if config is not None else None
                if config is not None and value is None:
                    links.append(f"{name}: absent")
                else:
                    url = f"https://github.com/{repository}/blob/{revision}/{name}"
                    label = f"[{name}]({url})"
                    if value and value.get("blob_sha"):
                        label += f" ({code(value['blob_sha'][:12])})"
                    elif config is None:
                        label += " (capture unavailable)"
                    else:
                        label += " (not regular)"
                    links.append(label)
            if audit.get("archive_path"):
                links.append(f"[retained audit](https://github.com/{repository}/blob/build/{audit['archive_path']})")
            def ids(values):
                if values is None:
                    return "unknown"
                return ", ".join(code(value) for value in values) if values else "none"
            requested = selection.get("requested_targets")
            requested_label = (ids(requested) if requested is not None else
                               "owner/default" if selection else "unknown")
            reason = (f"{selection.get('request_status')}: {selection.get('reason')}"
                      if selection else "selection not recorded")
            if selection.get("execution_route"):
                reason += f" ({selection['execution_route']})"
            if selection.get("review_pr"):
                reason += f" (PR #{selection['review_pr']})"
            plan = audit["planned_targets"]
            lines.append(f"| {run_link(audit)} | {cell(audit['workflow'])} | "
                         f"{code(audit['source_ref'])} / {code(sha)} | {'; '.join(links)} | "
                         f"{cell(reason)} | {requested_label} | "
                         f"{ids(selection.get('effective_targets'))} | "
                         f"{ids(selection.get('tasks'))} / {code(selection.get('verification'))} | "
                         f"{ids(plan)}; {code(audit['plan_sha256'])} |")
    lines += ["", "## History limits", "",
              "Currency uses the current declared dependency and watch inventory and Git ancestry. "
              "A non-ancestor candidate, including a squash-merged PR, may remain unknown. "
              "The overview is not an exhaustive historical archive."]
    if notes:
        lines += ["", *[f"- {note}" for note in notes]]
    return "\n".join(lines) + "\n"


def read_attempt(run, number, api, token):
    """Use that attempt's own conclusion and timestamps, not the latest rerun."""
    if number == run["run_attempt"]:
        return run
    attempt = _json(f"{api}/actions/runs/{run['id']}/attempts/{number}", token)
    fields = ("id", "head_sha", "head_branch", "event", "path", "display_title")
    if (attempt.get("run_attempt") != number
            or any(attempt.get(field) != run.get(field) for field in fields)
            or any((attempt.get(field) or {}).get("id") != (run.get(field) or {}).get("id")
                   for field in ("repository", "head_repository"))):
        raise ValueError("Earlier workflow attempt identity mismatch")
    return attempt


def retrieve_run(run, repository, branch, token, *, include_audit=False):
    api = f"https://api.github.com/repos/{repository}"
    records, notes, audits = [], [], []
    artifacts = None
    current = run["run_attempt"]
    for number in range(current, 0, -1):
        label = f"Run {run['id']}, attempt {number}"
        audit = None
        try:
            attempt = read_attempt(run, number, api, token)
            identity = run_identity(attempt, repository, branch, api, token)
            if identity is None:
                continue
            if include_audit:
                audit = attempt_audit(attempt, identity)
            if artifacts is None:
                artifacts = _json(
                    f"{api}/actions/runs/{run['id']}/artifacts?per_page=100", token)["artifacts"]
            names = artifact_names(attempt, identity, artifacts, allow_legacy=current == 1)
            if not names:
                if include_audit:
                    audit = durable_attempt(attempt, identity, api, token) or audit
                notes.append(f"{label}: no identifiable retained artifact.")
                continue
            with tempfile.TemporaryDirectory() as tmp:
                archives = []
                for i, name in enumerate(names):
                    folder = Path(tmp) / str(i)
                    subprocess.run(["gh", "run", "download", str(run["id"]), "--repo", repository,
                                    "--name", name, "--dir", str(folder)], check=True,
                                   capture_output=True, text=True)
                    archives.append(folder)
                result = collect_records(attempt, identity, branch, archives)
                records.extend(result)
                if include_audit:
                    audit = attempt_audit(attempt, identity, archives)
                if not result:
                    notes.append(f"{label}: no resolved CAD build plan.")
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
            notes.append(f"{label}: evidence unavailable ({type(exc).__name__}).")
        finally:
            if audit is not None:
                audits.append(audit)
    return (records, notes, audits) if include_audit else (records, notes)


def retrieve_runs(runs, repository, branch, token, *, workers=4, include_audit=False):
    """Retrieve independent runs concurrently; preserve the input order."""
    if not 1 <= workers <= 4:
        raise ValueError("workers must be between 1 and 4")
    retrieve_one = partial(retrieve_run, repository=repository, branch=branch, token=token,
                           include_audit=include_audit)
    records, notes, audits = [], [], []

    def add(result):
        records.extend(result[0])
        notes.extend(result[1])
        if include_audit:
            audits.extend(result[2])

    if workers == 1:
        for result in map(retrieve_one, runs):
            add(result)
    else:
        with ThreadPoolExecutor(max_workers=workers) as executor:
            for result in executor.map(retrieve_one, runs):
                add(result)
    if include_audit:
        return records, len(runs), notes, audits
    return records, len(runs), notes


def retrieve(repository, branch, token, limit, *, workers=4, include_audit=False):
    api = f"https://api.github.com/repos/{repository}"
    # One bounded page includes work-branch candidates as well as permanent runs.
    runs = _json(f"{api}/actions/workflows/ci.yml/runs?per_page={limit}", token)["workflow_runs"]
    return retrieve_runs(runs, repository, branch, token, workers=workers, include_audit=include_audit)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branch", required=True, help="Permanent source lane to inspect")
    parser.add_argument("--limit", type=int, default=30, help="Recent workflow records (1–100)")
    args = parser.parse_args(argv)
    repo = Path.cwd().resolve()
    project = load_project(repo)
    if args.branch not in (project.development_branch, project.stable_branch):
        parser.error("Choose the development or stable source lane")
    if not 1 <= args.limit <= 100:
        parser.error("--limit must be between 1 and 100")
    if git(repo, "status", "--porcelain", "--untracked-files=no"):
        parser.error("Use a clean checkout of the intended source revision")
    if git(repo, "rev-parse", "--abbrev-ref", "HEAD") != args.branch:
        parser.error("Check out the requested source lane")
    repository = os.environ.get("GITHUB_REPOSITORY") or git(repo, "remote", "get-url", "origin")
    repository = re.sub(r"^(?:https://github.com/|git@github.com:)", "", repository).removesuffix(".git")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        parser.error("GITHUB_REPOSITORY must identify the GitHub repository")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        token = subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    os.environ["GH_TOKEN"] = token
    target = git(repo, "rev-parse", "HEAD")
    records, window, notes, audits = retrieve(repository, args.branch, token, args.limit,
                                               include_audit=True)
    report = render(repo, discover_models(repo, project), records, target,
                    repository, args.branch, window, notes, audits=audits)
    output = repo / project.output_root / f"verification-history-{args.branch}.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
