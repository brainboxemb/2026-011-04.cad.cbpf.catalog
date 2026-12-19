"""Prepare an experimental package from immutable MAIN output and full proof.

The command is read-only with respect to Git refs. Production publication is
not enabled by this candidate.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import re
import tempfile

from cad_model_build.config import load_project
from cad_model_build.plan import plan_digest
from cad_model_build.publish import published_main_snapshot, validate_complete_main_scope
from cad_model_build.release import (
    GitSnapshot, ReleaseError, _git, dependency_closure, stage_package, write_package,
)

from .items import discover_models, discover_modules
from .promotion import EVIDENCE_FILES, ORIGIN, RECEIPT, receipt, validate_bundle


@contextmanager
def exact_source(snapshot: GitSnapshot):
    """Provide the original source identity and unfiltered tracked model files."""
    with tempfile.TemporaryDirectory(prefix="cad-release-source-") as tmp:
        checkout = Path(tmp).resolve() / "source"
        _git(snapshot.repo, "worktree", "add", "--detach", "--no-checkout",
             str(checkout), snapshot.revision)
        try:
            snapshot.copy("ci.yml", checkout / "ci.yml")
            project = load_project(checkout)
            for path in snapshot.below(project.models_root.as_posix()):
                snapshot.copy(path, checkout / path)
            for path in snapshot.below(project.modules_root.as_posix()):
                if path.endswith("/ci.yml"):
                    snapshot.copy(path, checkout / path)
            yield checkout, project
        finally:
            _git(snapshot.repo, "worktree", "remove", "--force", str(checkout))


def _read(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ReleaseError(f"invalid evidence object: {path.name}")
    return value


def _tree(repo, sha):
    return _git(repo, "rev-parse", f"{sha}^{{tree}}").decode().strip()


def _promotion_receipt(repo, source_sha, scope, project, modules, models):
    """Bind the baseline output to a full proof of the identical promoted tree."""
    decision = _read(scope / "stable-publication-verification.json")
    reused = decision.get("reused")
    if (decision.get("verification") != "baseline"
            or decision.get("reason") != "exact-promotion-receipt"
            or decision.get("reused_publication") is not None
            or not isinstance(reused, dict)
            or reused.get("stable_source_sha") != source_sha
            or any(type(reused.get(k)) is not int or reused[k] < 1
                   for k in ("run_id", "run_attempt"))):
        raise ReleaseError("baseline output has no supported exact full promotion proof")
    observed = reused.get("receipt")
    if not isinstance(observed, dict):
        raise ReleaseError("missing full promotion receipt")
    promoted = observed.get("source_sha")
    pr = observed.get("pull_request")
    if (not isinstance(promoted, str) or not re.fullmatch(r"[0-9a-f]{40}", promoted)
            or type(pr) is not int or pr < 1):
        raise ReleaseError("invalid promotion receipt identity")
    parents = _git(repo, "show", "-s", "--format=%P", source_sha).decode().split()
    tree = _tree(repo, source_sha)
    if len(parents) != 2 or parents[1] != promoted or _tree(repo, promoted) != tree:
        raise ReleaseError("full promotion source tree differs from built MAIN source")
    expected = receipt(project, promoted, tree, pr, modules, models)
    if observed != expected:
        raise ReleaseError("full promotion receipt differs from source inventory")
    return expected, {"run_id": reused["run_id"], "run_attempt": reused["run_attempt"]}


def full_proof(repo, scope, project, models, completed):
    """Validate existing promotion evidence; never relabel a baseline build as full."""
    modules = discover_modules(repo, project)
    active = tuple(model for model in models if model.process)
    sha = completed["source_sha"]
    mode = completed["verification"]
    if mode == "baseline":
        expected, origin = _promotion_receipt(repo, sha, scope, project, modules, active)
    elif mode == "full":
        expected = receipt(project, sha, _tree(repo, sha), None, modules, active)
        origin = None
    else:
        raise ReleaseError("unsupported build verification")
    bundle = scope / "qualification"
    validate_bundle(repo, bundle, expected, project)
    built = _read(scope / "host-performance.json")
    verified = _read(bundle / "host-performance.json")
    runtime = built.get("runtime_image")
    qualification_runtime = verified.get("runtime_image")
    if (not isinstance(runtime, dict) or not isinstance(qualification_runtime, dict)
            or not isinstance(runtime.get("id"), str)
            or not re.fullmatch(r"sha256:[0-9a-f]{64}", runtime["id"])
            or qualification_runtime.get("id") != runtime["id"]):
        raise ReleaseError("build and full proof runtime image identities differ")
    return expected, origin, runtime, _read(bundle / "build-plan.json")


def evidence_paths(scope, proof_plan, owners):
    """Keep original plans and selected public/private verification evidence."""
    names = {"build-plan.json", "completed-build-plan.json", "host-performance.json"}
    for optional in ("verification-report.md", "performance.json",
                     "native-batch-sessions.json", "stable-publication-verification.json"):
        if (scope / optional).is_file():
            names.add(optional)
    names.update(f"qualification/{name}" for name in
                 (RECEIPT, "build-plan.json", "host-performance.json"))
    if (scope / "qualification" / ORIGIN).is_file():
        names.add(f"qualification/{ORIGIN}")
    for row in proof_plan["models"]:
        if row["owner"] not in owners:
            continue
        model_dir = scope / "qualification/models" / row["id"]
        for name in EVIDENCE_FILES:
            if (model_dir / name).is_file():
                names.add(f"qualification/models/{row['id']}/{name}")
    return names


def _release_owner(models, release_id, selection):
    """Resolve the selected product without confusing its ID with source ownership."""
    if selection == "family":
        matches = [model for model in models if model.id == release_id]
    elif selection == "target":
        matches = [model for model in models
                   if any(v.id == release_id and not v.qualification_only
                          for v in model.variants)]
    else:
        raise ReleaseError("invalid release selection")
    if len(matches) != 1 or not matches[0].process:
        raise ReleaseError(f"unknown or inactive public release {selection}: {release_id}")
    return matches[0]


def _execution_owners(owner, closure):
    """Retain generated inputs required by the existing build dependency contract."""
    by_id = {model.id: model for model in closure}
    seen = set()
    pending = [owner.id]
    while pending:
        item = pending.pop()
        if item in seen:
            continue
        seen.add(item)
        model = by_id[item]
        pending.extend(model.dependencies if model.execution_dependencies is None
                       else model.execution_dependencies)
    return seen - {owner.id}


def _package_inputs(source, build, source_repo, scope, project, owner_id, selection):
    models = discover_models(source_repo, project)
    completed = validate_complete_main_scope(source_repo, scope, project, models)
    if completed["source_sha"] != source.revision:
        raise ReleaseError("completed build differs from requested source commit")
    proof, origin, runtime, proof_plan = full_proof(source_repo, scope, project, models, completed)
    owner = _release_owner(models, owner_id, selection)
    closure = dependency_closure(owner.id, models)
    if any(not model.process for model in closure):
        raise ReleaseError("release includes a parked owner")
    owners = {model.id for model in closure}
    public = _read(scope / "build-plan.json")
    if selection == "target":
        execution = _execution_owners(owner, closure)
        rows = [row for row in public["models"]
                if row["id"] == owner_id or row["owner"] in execution]
        expected_ids = {owner_id} | {
            variant.id for model in closure if model.id in execution
            for variant in model.variants if not variant.qualification_only}
    else:
        rows = [row for row in public["models"] if row["owner"] in owners]
        expected_ids = {variant.id for model in closure for variant in model.variants
                        if not variant.qualification_only}
    if not rows or {row["id"] for row in rows} != expected_ids:
        raise ReleaseError("missing public variant in release dependency closure")
    selected_proof = [row for row in proof_plan["models"] if row["owner"] in owners]
    private = sorted(row["id"] for row in selected_proof if row.get("qualification_only", False))
    meta = {
        "release_scope": selection,
        "source_owner": owner.id,
        **({"release_target": owner_id} if selection == "target" else {}),
        "build_verification": completed["verification"],
        "qualification_verification": "full",
        "qualification_source_commit": proof_plan["source_sha"],
        "promotion_receipt_source_commit": proof["source_sha"],
        "promotion_origin": origin,
        "completed_plan_sha256": plan_digest(completed),
        "qualification_plan_sha256": plan_digest(proof_plan),
        "runtime_image": runtime,
        "toolchain": {key: completed[key] for key in ("forge", "solidcraft")},
        "internal_qualification_cases": private,
        "execution_dependencies": {
            model.id: list(model.dependencies if model.execution_dependencies is None
                           else model.execution_dependencies) for model in closure},
    }
    return closure, rows, evidence_paths(scope, proof_plan, owners), meta


def assemble_main_release(*, repo: Path, source_sha: str, build_sha: str,
                          owner_id: str, version: str, output: Path,
                          channel: str = "experimental", selection: str = "family") -> Path:
    """Prepare a package from an exact completed MAIN publication and full proof."""
    repo = repo.resolve()
    source = GitSnapshot(repo, source_sha)
    build = GitSnapshot(repo, build_sha)
    with exact_source(source) as (source_repo, project):
        tree = _git(repo, "rev-parse", "--verify",
                    f"{build_sha}:{project.stable_branch}").decode().strip()
        identity = {"generated_sha": build_sha, "scope_tree": tree}
        with published_main_snapshot(repo, project, identity=identity) as (scope, _):
            models, rows, paths, metadata = _package_inputs(
                source, build, source_repo, scope, project, owner_id, selection)
            def writer(package):
                write_package(package=package, source=source, build=build,
                              source_repo=source_repo, project=project, models=models,
                              owner_id=owner_id, version=version, public_rows=rows,
                              evidence_paths=paths, metadata=metadata, channel=channel)
            return stage_package(repo=repo, output=output, owner_id=owner_id,
                                 version=version, writer=writer, channel=channel)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--build-sha", required=True)
    parser.add_argument("--owner", required=True, help="Release target or family ID")
    parser.add_argument("--selection", choices=("target", "family"), default="family")
    parser.add_argument("--version", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    print(assemble_main_release(repo=args.repo, source_sha=args.source_sha,
                                build_sha=args.build_sha, owner_id=args.owner,
                                version=args.version, output=args.output,
                                selection=args.selection))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
