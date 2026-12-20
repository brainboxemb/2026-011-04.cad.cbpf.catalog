"""Reuse successful full CAD evidence with exact promotion provenance."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


from cad_model_build.native import pull_runtime
from cad_model_build.plan import plan_digest, require_completed_build
from cad_model_build.publish import (published_main_metadata, published_main_snapshot,
                                     require_current_main_output)
from cad_model_build.verification_paths import load_expectations, verification_path

from .history import _json
from .items import discover_models
from .promotion_inputs import check_published_main_inputs, unchanged_cad_inputs


RECEIPT = "promotion-qualification.json"
BUNDLE = "promotion-evidence"
DEV_BUNDLE = "dev-qualification-evidence"
CANDIDATE_BUNDLE = "dev-candidate-evidence"
DEV_REUSED = "reused-dev-qualification"
STABLE_REUSED = "retained-promotion/reused-promotion-evidence"
ORIGIN = "qualification-origin.json"
EVIDENCE_FILES = ("verification-scope.json", "measurements.json",
                  "assembly-verification.json", "parameter-verification.json",
                  "model-checks.json", "reference-comparison.json",
                  "joint-baseline.json", "joint-verification.json")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def receipt(project, source_sha, tree_sha, pr_number, modules, models):
    return {
        "schema": 1,
        "source_sha": source_sha,
        "source_tree": tree_sha,
        "pull_request": pr_number,
        "verification": "full",
        "cbpf_pin": project.forge.version,
        "cbpf_snapshot": project.forge.snapshot,
        "modules": sorted(item.id for item in modules),
        "models": sorted(item.id for item in models),
    }


def write_receipt(repo, project, branch, selection, modules, models, *, reused_dev=None):
    """Emit a receipt only after the complete stable promotion PR succeeded."""
    if (os.environ.get("GITHUB_EVENT_NAME") != "pull_request"
            or branch != project.development_branch
            or os.environ.get("GITHUB_BASE_REF") != project.stable_branch):
        return
    required_profile = "baseline" if reused_dev is not None else "full"
    if (selection.verification != required_profile or selection.modules is not None
            or selection.models is not None or selection.targets is not None
            or set(selection.tasks) != {"test", "build"}):
        raise RuntimeError("Stable promotion requires full catalog qualification")
    match = re.fullmatch(r"refs/pull/([0-9]+)/merge", os.environ.get("GITHUB_REF", ""))
    if not match:
        raise RuntimeError("Stable promotion requires an identifiable pull request")
    data = receipt(project, git(repo, "rev-parse", "HEAD"),
                   git(repo, "rev-parse", "HEAD^{tree}"), int(match[1]), modules, models)
    path = repo / project.output_root / RECEIPT
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    if reused_dev is None:
        stage_bundle(repo, project, data)
    else:
        retain_reused_dev_bundle(repo, project, data, reused_dev)


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _expected_variants(repo, project, owners):
    """Derive exact variant/source/qualification identities from checked-out configs."""
    inventory = {}
    observed_owners = set()
    for model in discover_models(repo, project):
        if model.id not in owners:
            continue
        observed_owners.add(model.id)
        for variant in model.variants:
            source = (model.root / variant.source).relative_to(repo).as_posix()
            groups = ({key: list(names) for key, names in model.verification.items()}
                      if model.verification is not None else None)
            inventory[variant.id] = (model.id, source, variant.qualification_only,
                                     model.root.relative_to(repo).as_posix(), groups)
    if observed_owners != set(owners):
        raise ValueError("Promotion owner configuration mismatch")
    return inventory


def _independent_receipt_matches(observed, expected):
    """Primary promotion retests every module; extended proof must cover every model."""
    if not isinstance(observed, dict):
        return False
    modules = observed.get("modules")
    return (isinstance(modules, list)
            and all(isinstance(module, str) for module in modules)
            and modules == sorted(set(modules))
            and set(modules) <= set(expected["modules"])
            and observed == {**expected, "pull_request": None, "modules": modules})


def _origin_matches(repo, origin, expected):
    """Check original DEV receipt identity and any permitted source changes."""
    if not isinstance(origin, dict):
        return False
    observed = origin.get("receipt")
    if (not isinstance(observed, dict)
            or any(type(origin.get(k)) is not int or origin[k] < 1
                   for k in ("run_id", "run_attempt"))):
        return False
    kind = origin.get("kind")
    if kind == "exact-dev-full-qualification":
        return _independent_receipt_matches(observed, expected)
    if kind != "unchanged-cad-inputs-dev-full-qualification":
        return False
    prior, target = observed.get("source_sha"), expected.get("source_sha")
    if (not all(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}", value)
                for value in (prior, target))
            or prior == target or not unchanged_cad_inputs(repo, prior, target)):
        return False
    try:
        prior_tree = git(repo, "rev-parse", f"{prior}^{{tree}}")
        target_tree = git(repo, "rev-parse", f"{target}^{{tree}}")
    except (OSError, subprocess.SubprocessError):
        return False
    return (target_tree == expected.get("source_tree")
            and _independent_receipt_matches(
                observed, {**expected, "source_sha": prior, "source_tree": prior_tree}))


def _validate_joint_evidence(model_dir, motion, measurements):
    """Retain the actual complete saved-motion proof, not only nominal bodies."""
    baseline = _read_json(model_dir / "joint-baseline.json")
    report = _read_json(model_dir / "joint-verification.json")
    if not isinstance(baseline, dict) or not isinstance(report, dict):
        raise ValueError("Invalid joint qualification reports")
    identity = baseline.get("identity")
    if (not isinstance(identity, list) or len(identity) != 5
            or report.get("identity") != identity
            or report.get("status") != "passed"
            or baseline.get("geometry") != measurements):
        raise ValueError("Incomplete joint baseline or qualification")

    def complete_observation(observation, state):
        return (isinstance(observation, dict)
                and observation.get("identity") == identity
                and all(isinstance(observation.get(key), dict)
                        for key in ("joint", "fixed", "moving"))
                and isinstance(observation.get("geometry"), list)
                and len(observation["geometry"]) == len(state["bodies"]))

    if (not complete_observation(baseline, motion["initial"])
            or not complete_observation(report.get("initial_reopened"), motion["initial"])):
        raise ValueError("Incomplete initial joint observation")
    states = report.get("states")
    expected = motion["states"]
    if not isinstance(states, list) or len(states) != len(expected):
        raise ValueError("Incomplete joint motion states")
    for index, (row, state) in enumerate(zip(states, expected, strict=True)):
        if (not isinstance(row, dict) or row.get("status") != "passed"
                or any(row.get(key) != state[key] for key in ("requested_deg", "value_deg"))
                or not isinstance(row.get("drive"), dict)
                or not complete_observation(row.get("observation"), state)
                or ("reopened" in row) != (index == motion["reopen_after"])
                or (index == motion["reopen_after"]
                    and not complete_observation(row.get("reopened"), state))):
            raise ValueError(f"Incomplete joint motion evidence at state {index}")


def validate_bundle(repo, bundle, expected, project, *, namespace=None):
    """Check that the receipt is accompanied by its full model evidence."""
    if _read_json(bundle / RECEIPT) != expected:
        raise ValueError("Promotion receipt mismatch")
    namespace = namespace or project.stable_branch
    proof_source = expected["source_sha"]
    if (bundle / ORIGIN).exists():
        if namespace != project.stable_branch or expected.get("pull_request") is None:
            raise ValueError("Unexpected qualification origin")
        origin = _read_json(bundle / ORIGIN)
        if not _origin_matches(repo, origin, expected):
            raise ValueError("Invalid independent qualification origin")
        proof_source = origin["receipt"]["source_sha"]
        namespace = project.development_branch
    plan = _read_json(bundle / "build-plan.json")
    if (plan.get("namespace") != namespace
            or plan.get("source_sha") != proof_source
            or plan.get("verification") != "full"
            or plan.get("forge", {}).get("version") != expected["cbpf_pin"]
            or plan.get("forge", {}).get("snapshot") != expected["cbpf_snapshot"]
            or plan.get("forge", {}).get("repository") != project.forge.repository):
        raise ValueError("Promotion build plan mismatch")
    runtime = {"image": project.solidcraft.image, "version": project.solidcraft.version}
    if project.solidcraft.allowed_paths:
        runtime["allowed_paths"] = list(project.solidcraft.allowed_paths)
    if plan.get("solidcraft") != runtime:
        raise ValueError("Promotion runtime configuration mismatch")
    rows = plan["models"]
    ids = [row["id"] for row in rows]
    inventory = _expected_variants(repo, project, expected["models"])
    if (not rows or len(set(ids)) != len(ids) or set(ids) != set(inventory)
            or any((row["owner"], row["source"], row.get("qualification_only", False),
                    row["root"], row.get("model_tests")) != inventory[row["id"]] for row in rows)):
        raise ValueError("Promotion model inventory mismatch")
    if {entry.name for entry in (bundle / "models").iterdir()} != set(ids):
        raise ValueError("Unexpected promotion model evidence directories")
    for row in rows:
        model_id = row["id"]
        if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", model_id)
                or row.get("verification") != "full"
                or row.get("built_source_sha") != proof_source):
            raise ValueError("Invalid promotion model evidence identity")
        source = (repo / row["source"]).resolve()
        if not source.is_relative_to(repo.resolve()) or not source.is_file():
            raise ValueError("Promotion model source mismatch")
        owner = (repo / row["root"]).resolve()
        cbpf = owner / "cbpf"
        if not source.is_relative_to(cbpf):
            raise ValueError("Promotion source is outside the owner CBPF directory")
        try:
            expectation = verification_path(source, ".expected.yml")
            model_checks = verification_path(source, ".verify.py").is_file()
            contract = load_expectations(expectation) if expectation.is_file() else {}
        except RuntimeError as exc:
            raise ValueError(f"Invalid promotion verification contract: {model_id}: {exc}") from exc
        if contract.get("model_checks", False) and not model_checks:
            raise ValueError("Promotion model contract requires its Python tests")
        model_dir = bundle / "models" / model_id
        scope = _read_json(model_dir / "verification-scope.json")
        if (scope.get("profile") != "full" or scope.get("status") != "passed"
                or scope.get("model_contract") != expectation.is_file()
                or scope.get("qualification") != ("performed" if expectation.is_file() else "no-contract")):
            raise ValueError("Promotion model verification scope mismatch")
        measurements = _read_json(model_dir / "measurements.json")
        # A readable JSON file is not necessarily a complete native report.
        # These are the fields written by snapshot.py and observe_assembly().
        if (not isinstance(measurements, list)
                or any(not isinstance(body, dict)
                       or not {"name", "closed", "volume_mm3", "minimum", "maximum"} <= body.keys()
                       for body in measurements)
                or (expectation.is_file()
                    and len(measurements) != len(contract["bodies"]))):
            raise ValueError(f"Incomplete native measurements: {model_id}")
        if "assembly" in contract:
            assembly = _read_json(model_dir / "assembly-verification.json")
            if (not isinstance(assembly, dict)
                    or not {"identities", "components", "mass", "placement_labels",
                            "interference", "appearances", "cylinder_axes", "body_geometry"} <= assembly.keys()
                    or not isinstance(assembly["mass"], dict)
                    or not isinstance(assembly["mass"].get("occurrences"), list)
                    or assembly["body_geometry"] != measurements):
                raise ValueError(f"Incomplete native assembly evidence: {model_id}")
        if "joint_motion" in contract:
            _validate_joint_evidence(model_dir, contract["joint_motion"], measurements)
        required = []
        if "parameters" in contract:
            required.append("parameter-verification.json")
        groups = inventory[model_id][4]
        if model_checks:
            _validate_model_checks(scope, _read_json(model_dir / "model-checks.json"), groups, contract)
            required.append("model-checks.json")
        elif (groups is not None or scope.get("model_checks") is not False
              or scope.get("model_test_selection") != "not_requested"
              or scope.get("selected_model_tests") != []
              or scope.get("model_checks_execution") != "not_requested"):
            raise ValueError("Unexpected promotion model checks scope")
        if "reference_step" in contract:
            required.append("reference-comparison.json")
        for filename in required:
            if _read_json(model_dir / filename).get("status") != "passed":
                raise ValueError(f"Unsuccessful promotion evidence: {model_id}/{filename}")
    # Reuse the same exact host completion check as the candidate publisher.
    # This is additional to, not a replacement for, full model qualification.
    require_completed_build(bundle, plan)


def _validate_model_checks(scope, report, groups, contract):
    """Match the complete selected test inventory to the actual passed results."""
    if scope.get("model_checks") is not True:
        raise ValueError("Promotion model checks missing")
    if report.get("profile") == "regression" or report.get("test_selection") == "regression":
        raise ValueError("Reduced regression tests cannot qualify a release")
    group = "model" if groups is not None else "all"
    names = scope.get("selected_model_tests")
    execution = scope.get("model_checks_execution")
    if (not isinstance(names, list) or not names
            or not all(isinstance(name, str) and name.startswith("test_") for name in names)
            or len(set(names)) != len(names)
            or (groups is not None and names != groups["model"])
            or scope.get("model_test_selection") != group
            or report.get("test_selection") != group
            or report.get("selected_tests") != names
            or execution not in ("independent", "shared-assembly-edits")
            or report.get("profile") != "full"
            or report.get("model_checks_execution") != execution):
        raise ValueError("Incomplete or inconsistent promotion model test selection")
    tests = report.get("tests")
    if (not isinstance(tests, list) or len(tests) != len(names)
            or any(not isinstance(test, dict) or not isinstance(test.get("name"), str)
                   or test.get("status") != "passed" or not isinstance(test.get("edits"), list)
                   or not _has_model_observation(test, execution, contract) for test in tests)):
        raise ValueError("Incomplete or unsuccessful promotion model test results")
    actual = [test["name"] for test in tests]
    if (actual != names if execution == "independent" else sorted(actual) != sorted(names)):
        raise ValueError("Promotion model test result inventory mismatch")


def _has_model_observation(test, execution, contract):
    """Retain edit witnesses; permit explicit nominal witnesses for fixed models."""
    nominal = test.get("nominal", [])
    if not isinstance(nominal, list):
        return False
    if nominal:
        if execution != "independent" or contract.get("parameters") != {}:
            return False
        for observation in nominal:
            if not isinstance(observation, dict):
                return False
            table = observation.get("parameters")
            geometry = observation.get("geometry")
            if (not isinstance(table, dict) or table.get("user") != {}
                    or not isinstance(table.get("all"), dict)
                    or set(contract.get("forbidden_parameters", [])) & set(table["all"])
                    or not isinstance(geometry, list) or not geometry
                    or type(observation.get("body_count")) is not int
                    or observation["body_count"] != len(geometry)
                    or len(geometry) != len(contract["bodies"])
                    or not all(isinstance(body, dict) and body.get("closed") is True
                               and isinstance(body.get("name"), str)
                               for body in geometry)
                    or not isinstance(observation.get("checks"), list)):
                return False
    return bool(test["edits"] or nominal)


def stage_bundle(repo, project, expected):
    """Copy the successful full evidence into one attempt-scoped artifact."""
    output = repo / project.output_root
    _copy_bundle(repo, project, expected, output / BUNDLE)


def _copy_bundle(repo, project, expected, bundle, *, namespace=None):
    namespace = namespace or project.stable_branch
    scope = repo / project.output_root / namespace
    bundle.mkdir(parents=True, exist_ok=False)
    (bundle / RECEIPT).write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    shutil.copy2(scope / "build-plan.json", bundle / "build-plan.json")
    for model_dir in (scope / "models").iterdir():
        if not model_dir.is_dir():
            continue
        dest = bundle / "models" / model_dir.name
        dest.mkdir(parents=True, exist_ok=False)
        for filename in EVIDENCE_FILES:
            source = model_dir / filename
            if source.is_file():
                shutil.copy2(source, dest / filename)
    for filename in ("performance.json", "host-performance.json", "native-batch-sessions.json"):
        if (scope / filename).is_file():
            shutil.copy2(scope / filename, bundle / filename)
    validate_bundle(repo, bundle, expected, project, namespace=namespace)


def retain_full_publication(repo, project, branch, selection, modules, models):
    """Archive fresh full stable evidence, including non-public qualification cases."""
    if (branch != project.stable_branch or selection.verification != "full"
            or selection.targets is not None
            or os.environ.get("GITHUB_EVENT_NAME") not in {"push", "workflow_dispatch"}):
        return
    if not project.forge.snapshot:
        return
    data = receipt(project, git(repo, "rev-parse", "HEAD"),
                   git(repo, "rev-parse", "HEAD^{tree}"), None, modules, models)
    _copy_bundle(repo, project, data,
                 repo / project.output_root / project.stable_branch / "qualification")



def retain_dev_qualification(repo, project, branch, selection, modules, models):
    """Make complete, successful independent DEV evidence reusable by promotion."""
    if (branch != project.development_branch or not project.forge.snapshot
            or selection.verification != "full" or selection.targets is not None
            or set(selection.tasks) != {"test", "build"}):
        return
    # An impacted build-module change may cover all models while selecting
    # only its own module tests. Promotion retests every module independently.
    active = {m.id for m in discover_models(repo, project) if m.process}
    if not active or {m.id for m in models} != active:
        return
    data = receipt(project, git(repo, "rev-parse", "HEAD"),
                   git(repo, "rev-parse", "HEAD^{tree}"), None, modules, models)
    _copy_bundle(repo, project, data, repo / project.output_root / DEV_BUNDLE,
                 namespace=project.development_branch)



def retain_full_dev_candidate(repo, project, branch, selection, modules, models, namespace):
    """Archive real full PR evidence; not yet a substitute for independent DEV qualification."""
    if (not project.forge.snapshot or selection.verification != "full"
            or selection.targets is not None
            or branch in (project.stable_branch, project.development_branch)
            or os.environ.get("GITHUB_EVENT_NAME") != "pull_request"
            or os.environ.get("GITHUB_BASE_REF") != project.development_branch
            or namespace not in (project.development_branch, "test")
            or "build" not in selection.tasks):
        return
    if {m.id for m in models} != {m.id for m in discover_models(repo, project) if m.process}:
        return
    repository = os.environ.get("GITHUB_REPOSITORY")
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    match = re.fullmatch(r"refs/pull/([0-9]+)/merge", os.environ.get("GITHUB_REF", ""))
    if not repository or not event_path or not match:
        return
    event = _read_json(Path(event_path))
    pr = event["pull_request"]
    source = git(repo, "rev-parse", "HEAD")
    if (pr["head"]["repo"]["full_name"] != repository
            or pr["base"]["repo"]["full_name"] != repository
            or pr["head"]["ref"] != branch
            or pr["base"]["ref"] != project.development_branch
            or pr["head"]["sha"] != source
            or pr["number"] != int(match[1])):
        return
    data = receipt(project, source, git(repo, "rev-parse", "HEAD^{tree}"),
                   int(match[1]), modules, models)
    _copy_bundle(repo, project, data, repo / project.output_root / CANDIDATE_BUNDLE,
                 namespace=namespace)


def _same_repository_promotion(repository, project, source):
    """Only allow independent evidence to lower the same-repository promotion profile."""
    if (os.environ.get("GITHUB_EVENT_NAME") != "pull_request"
            or os.environ.get("GITHUB_HEAD_REF") != project.development_branch
            or os.environ.get("GITHUB_BASE_REF") != project.stable_branch):
        return False
    event = _read_json(Path(os.environ["GITHUB_EVENT_PATH"]))
    pr = event["pull_request"]
    return (pr["head"]["repo"]["full_name"] == repository
            and pr["base"]["repo"]["full_name"] == repository
            and pr["head"]["ref"] == project.development_branch
            and pr["base"]["ref"] == project.stable_branch
            and pr["head"]["sha"] == source)


def _download_dev_bundle(repository, run, repo, project, expected):
    name = f"dev-full-qualification-{expected['source_sha']}-{run['id']}-{run['run_attempt']}"
    destination = repo / project.output_root / DEV_REUSED
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as directory:
        staged = Path(directory) / "bundle"
        subprocess.run(["gh", "run", "download", str(run["id"]), "--repo", repository,
                        "--name", name, "--dir", str(staged)], check=True,
                       capture_output=True, text=True)
        observed = _read_json(staged / RECEIPT)
        if not _independent_receipt_matches(observed, expected):
            raise ValueError("Independent qualification receipt mismatch")
        validate_bundle(repo, staged, observed, project, namespace=project.development_branch)
        if (staged / ORIGIN).exists() or destination.exists():
            raise ValueError("Invalid independent qualification staging")
        staged.rename(destination)
        return observed


def reusable_dev_qualification(repo, project, modules, models):
    """Prefer exact DEV evidence; consider earlier sources with unchanged inputs."""
    token = os.environ.get("GH_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if not token or not repository:
        return None, "missing-history-context"
    try:
        source = git(repo, "rev-parse", "HEAD")
        if not _same_repository_promotion(repository, project, source):
            return None, "not-exact-same-repository-promotion"
        expected = receipt(project, source, git(repo, "rev-parse", "HEAD^{tree}"),
                           None, modules, models)
        url = (f"https://api.github.com/repos/{repository}/actions/workflows/ci.yml/runs"
               f"?branch={project.development_branch}&event=workflow_dispatch"
               "&status=success&per_page=100")
        runs = _json(url, token).get("workflow_runs", [])
        # Preserve API order within each group; never prefer an earlier source
        # over a complete exact result.
        runs = sorted(runs, key=lambda run:
                      run.get("display_title") != f"Catalog qualification {source}")
        for run in runs:
            if (run.get("event") != "workflow_dispatch"
                    or run.get("head_branch") != project.development_branch
                    or run.get("head_repository", {}).get("full_name") != repository
                    or run.get("path") != ".github/workflows/ci.yml"
                    or run.get("status") != "completed"
                    or run.get("conclusion") != "success"
                    or any(type(run.get(k)) is not int or run[k] < 1
                           for k in ("id", "run_attempt"))):
                continue
            kind = "exact-dev-full-qualification"
            candidate = expected
            if run.get("display_title") != f"Catalog qualification {source}":
                match = re.fullmatch(r"Catalog qualification ([0-9a-f]{40})",
                                     str(run.get("display_title", "")))
                if not match or not unchanged_cad_inputs(repo, match[1], source):
                    continue
                try:
                    tree = git(repo, "rev-parse", f"{match[1]}^{{tree}}")
                except (OSError, subprocess.SubprocessError):
                    continue
                candidate = {**expected, "source_sha": match[1], "source_tree": tree}
                kind = "unchanged-cad-inputs-dev-full-qualification"
            try:
                observed = _download_dev_bundle(repository, run, repo, project, candidate)
            except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
                continue
            return {"kind": kind, "receipt": observed,
                    "run_id": run["id"], "run_attempt": run["run_attempt"]}, kind
        return None, "no-complete-exact-dev-evidence"
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
        return None, "dev-qualification-evidence-unavailable"


def retain_reused_dev_bundle(repo, project, expected, origin):
    """After the primary promotion succeeds, bind the original full proof to its PR."""
    output = repo / project.output_root
    source = output / DEV_REUSED
    if not _origin_matches(repo, origin, expected):
        raise ValueError("Independent receipt differs from promotion")
    validate_bundle(repo, source, origin["receipt"], project,
                    namespace=project.development_branch)
    destination = output / BUNDLE
    shutil.copytree(source, destination)
    (destination / RECEIPT).write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    (destination / ORIGIN).write_text(json.dumps(origin, indent=2) + "\n", encoding="utf-8")
    validate_bundle(repo, destination, expected, project)


def _download_receipt(repository, run_id, run_attempt, source_sha, repo, project, expected):
    artifact = f"stable-promotion-{source_sha}-{run_id}-{run_attempt}"
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run(["gh", "run", "download", str(run_id), "--repo", repository,
                        "--name", artifact, "--dir", directory], check=True,
                       capture_output=True, text=True)
        bundle = Path(directory)
        validate_bundle(repo, bundle, expected, project)
        # The CAD pipeline replaces its namespace before execution. Stage
        # outside that namespace until the new baseline completes.
        destination = repo / project.output_root / STABLE_REUSED
        # Stage atomically so a failed copy cannot contaminate the full fallback.
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=destination.parent) as staging:
            staged = Path(staging) / "bundle"
            shutil.copytree(bundle, staged)
            if destination.exists():
                raise ValueError("Promotion evidence destination already exists")
            staged.rename(destination)
        return _read_json(bundle / RECEIPT)


def retain_reused_promotion(repo, project, reused):
    """Install validated full evidence only after the stable baseline succeeds."""
    expected = reused["receipt"]
    source_sha = reused["stable_source_sha"]
    if (git(repo, "rev-parse", "HEAD") != source_sha
            or git(repo, "rev-parse", "HEAD^{tree}") != expected["source_tree"]):
        raise ValueError("Stable publication source changed after evidence selection")
    output = repo / project.output_root
    scope = output / project.stable_branch
    plan = _read_json(scope / "build-plan.json")
    if (plan.get("namespace") != project.stable_branch
            or plan.get("source_sha") != source_sha
            or plan.get("verification") != "baseline"):
        raise ValueError("Reused promotion requires a completed stable baseline")
    require_completed_build(scope, plan)
    staged = output / STABLE_REUSED
    destination = scope / "qualification"
    validate_bundle(repo, staged, expected, project)
    if destination.exists() or destination.is_symlink():
        raise ValueError("Promotion evidence destination already exists")
    staged.rename(destination)


def reusable_main_output(repo, project, models, reused):
    """Consider existing MAIN files only with already validated promotion proof."""
    try:
        if (reused["stable_source_sha"] != git(repo, "rev-parse", "HEAD")
                or reused["receipt"]["source_tree"] != git(repo, "rev-parse", "HEAD^{tree}")):
            return None, "published-main-source-mismatch"
        if git(repo, "status", "--porcelain", "--untracked-files=all"):
            return None, "published-main-dirty-source"
        identity, metadata, report = published_main_metadata(repo, project)
        if not unchanged_cad_inputs(repo, metadata.get("source_sha"), reused["stable_source_sha"]):
            return None, "published-main-inputs-changed-or-unavailable"
        staged = repo / project.output_root / STABLE_REUSED
        previous_image = report.get("runtime_image")
        full_image = _read_json(staged / "host-performance.json").get("runtime_image")
        if (not isinstance(previous_image, dict) or not previous_image.get("repo_digests")
                or previous_image != full_image):
            return None, "published-main-runtime-evidence-mismatch"
        # Only a plausible unchanged source and matching recorded runtime
        # justify reading the model files. The full check still runs on
        # the same immutable tree before any skip can be selected.
        with published_main_snapshot(repo, project, identity=identity) as (scope, observed):
            completed, reason = check_published_main_inputs(repo, scope, project, models)
            if completed is None:
                return None, reason
            if (completed != metadata or observed != identity
                    or _read_json(scope / "host-performance.json") != report):
                return None, "published-main-metadata-mismatch"
            evidence = {**identity, "model_source_sha": completed["source_sha"],
                        "completed_plan_sha256": plan_digest(completed)}
        actual_image = pull_runtime(repo, project.solidcraft.image)
        if previous_image != actual_image:
            return None, "published-main-runtime-changed"
        evidence["runtime_image"] = actual_image
        require_current_main_output(repo, project, reused["stable_source_sha"], evidence)
        return evidence, "complete-unchanged-main-output"
    except (OSError, ValueError, KeyError, TypeError, AttributeError,
            RuntimeError, subprocess.SubprocessError):
        return None, "published-main-evidence-unavailable"


def retain_reused_main_output(repo, project, reused, evidence):
    """Recheck full proof and freshness after all software tests pass."""
    if (git(repo, "rev-parse", "HEAD") != reused["stable_source_sha"]
            or git(repo, "rev-parse", "HEAD^{tree}") != reused["receipt"]["source_tree"]):
        raise ValueError("Stable publication source changed after evidence selection")
    if git(repo, "status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Stable source checkout changed during tests")
    staged = repo / project.output_root / STABLE_REUSED
    validate_bundle(repo, staged, reused["receipt"], project)
    if _read_json(staged / "host-performance.json").get("runtime_image") != evidence["runtime_image"]:
        raise ValueError("Retained promotion runtime differs from reused MAIN output")
    require_current_main_output(repo, project, reused["stable_source_sha"], evidence)
    if (repo / project.output_root / project.stable_branch / "build-plan.json").exists():
        raise ValueError("Reused MAIN output must not have a new build plan")


def reusable_promotion(repo, project, modules, models):
    """Return exact promotion provenance, or a conservative full-run reason."""
    token = os.environ.get("GH_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if not token or not repository:
        return None, "missing-history-context"
    try:
        target = git(repo, "rev-parse", "HEAD")
        parents = git(repo, "show", "-s", "--format=%P", target).split()
        if len(parents) != 2:
            return None, "not-a-two-parent-promotion"
        source = parents[1]
        tree = git(repo, "rev-parse", "HEAD^{tree}")
        if git(repo, "rev-parse", f"{source}^{{tree}}") != tree:
            return None, "merged-tree-differs-from-qualified-source"
        api = f"https://api.github.com/repos/{repository}"
        prs = _json(f"{api}/commits/{target}/pulls", token)
        matching = [
            pr for pr in prs
            if (pr.get("merged_at") and pr.get("merge_commit_sha") == target
                and pr.get("base", {}).get("ref") == project.stable_branch
                and pr.get("base", {}).get("repo", {}).get("full_name") == repository
                and pr.get("head", {}).get("ref") == project.development_branch
                and pr.get("head", {}).get("sha") == source
                and pr.get("head", {}).get("repo", {}).get("full_name") == repository)
        ]
        if len(matching) != 1:
            return None, "no-exact-merged-promotion"
        pr_number = matching[0]["number"]
        expected = receipt(project, source, tree, pr_number, modules, models)
        url = (f"{api}/actions/workflows/ci.yml/runs?event=pull_request"
               f"&head_sha={source}&status=success&per_page=100")
        for run in _json(url, token).get("workflow_runs", []):
            if (run.get("event") != "pull_request"
                    or run.get("head_sha") != source
                    or run.get("head_branch") != project.development_branch
                    or run.get("head_repository", {}).get("full_name") != repository
                    or run.get("path") != ".github/workflows/ci.yml"
                    or run.get("display_title") != f"CI {pr_number}/merge"
                    or run.get("status") != "completed"
                    or run.get("conclusion") != "success"):
                continue
            try:
                observed = _download_receipt(repository, run["id"], run["run_attempt"], source,
                                             repo, project, expected)
            except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
                continue
            if observed == expected:
                return {"receipt": observed, "run_id": run["id"],
                        "run_attempt": run["run_attempt"], "stable_source_sha": target}, "exact-promotion-receipt"
        return None, "no-successful-matching-receipt"
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
        return None, "promotion-evidence-unavailable"
