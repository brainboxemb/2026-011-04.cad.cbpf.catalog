"""Produce a self-contained TEST website using the exact candidate renderer."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile

from .build import build
from .history import git_head, restore_source_history
from .scope_package import RECEIPT, destination_parts, make_package
from .verify import PagesVerificationError


def _read_plan(scope: Path) -> dict:
    plan = json.loads((scope / "build-plan.json").read_text(encoding="utf-8"))
    if (not isinstance(plan, dict) or plan.get("schema") != 1
            or not isinstance(plan.get("models"), list)
            or plan.get("publication_previews", True) is not True):
        raise PagesVerificationError("invalid review CAD plan")
    return plan


def _rows(plan):
    result = {}
    for row in plan["models"]:
        variant = row.get("id")
        if (not isinstance(variant, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", variant)
                or variant in result):
            raise PagesVerificationError("invalid or duplicate review variant")
        result[variant] = row
    return result


def _pins(row, plan):
    if "built_toolchain" not in row:
        row = {**row, "built_toolchain": (
            {"forge": plan["forge"], "solidcraft": plan["solidcraft"]}
            if row.get("built_source_sha") == plan.get("source_sha") else None)}
    return row


def _copy_declared(scope: Path, target: Path, row: dict) -> None:
    """Copy only files exposed by the review, not unrelated CAD evidence."""
    names = [row["commands"], *row["native"].values()]
    names.extend(item["path"] for item in row.get("snapshots", []))
    for drawing in row.get("drawings", []):
        names.extend(drawing.get(key) for key in ("path", "preview", "inspect"))
    for name in set(filter(None, names)):
        path = PurePosixPath(name)
        if (path.is_absolute() or path.as_posix() != name or "\\" in name
                or ".." in path.parts or path.parts[:2] != ("models", row["id"])
                or len(path.parts) < 3):
            raise PagesVerificationError("review artifact is outside its variant")
        source = scope / path
        if not source.is_file() or source.resolve() != source or not source.stat().st_size:
            raise PagesVerificationError(f"missing or unsafe review artifact: {name}")
        destination = target / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)


def prepare_review(*, candidate: Path, target: Path, results: dict, run: dict,
                   baseline: Path | None = None, previous: Path | None = None,
                   reuse: dict | None = None, renderer: str | None = None) -> dict:
    """Select public candidate variants, preserving prior preview provenance.

    A failed build can retain the same review's prior artifacts or an accepted
    DEV variant. A newly added variant without a usable preview stays unavailable.
    Unrelated catalog models are not copied into the review package.
    """
    candidate, target = candidate.resolve(), target.resolve()
    plan = _read_plan(candidate)
    if (plan.get("namespace") != "test" or "review_run" in plan
            or set(run) != {"id", "number", "attempt"}
            or any(type(v) is not int or v < 1 for v in run.values())):
        raise PagesVerificationError("invalid exact TEST candidate identity")
    if reuse is not None and (not renderer or reuse.get("source_sha") != plan["source_sha"]
                              or any(result.get("build_status") != "passed"
                                     or result.get("verification_status") != "passed"
                                     for result in results.values())):
        raise PagesVerificationError("invalid reused review evidence")
    selected = _rows(plan)
    if set(results) != set(selected):
        raise PagesVerificationError("review results do not cover the candidate plan")
    origins = []
    for scope, namespace in ((previous, "test"), (baseline, "dev")):
        if scope is None:
            continue
        scope = scope.resolve()
        if not (scope / "build-plan.json").is_file():
            continue
        old = _read_plan(scope)
        if old.get("namespace") != namespace:
            raise PagesVerificationError("invalid preview baseline namespace")
        if namespace == "test" and old.get("source_ref") != plan["source_ref"]:
            raise PagesVerificationError("previous preview belongs to another review branch")
        origins.append((scope, old, _rows(old)))
    target.mkdir(parents=True)
    public = []
    for variant, row in sorted(selected.items()):
        if row.get("qualification_only", False):
            continue
        result = results[variant]
        if result.get("build_status") == "passed":
            preview, origin, item = ("reused" if reuse else "current"), candidate, _pins(row, plan)
        else:
            preview, origin, item = "unavailable", None, {
                **row, "commands": None, "native": {key: None for key in row["native"]},
                "snapshots": [], "drawings": [], "built_source_sha": None,
                "built_toolchain": None}
            for scope, old, old_rows in origins:
                prior = old_rows.get(variant)
                if (prior and prior.get("commands") and prior.get("built_source_sha")
                        and not prior.get("qualification_only", False)
                        and prior.get("owner") == row.get("owner")):
                    preview, origin, item = "stale", scope, _pins(prior, old)
                    break
        if origin is not None:
            _copy_declared(origin, target, item)
        public.append({**item, "review": {**result, "preview": preview,
                                         "source_sha": renderer if reuse else plan["source_sha"],
                                         **({"reused_from": reuse} if reuse else {})}})
    if not public:
        raise PagesVerificationError("no public model variants in review")
    output = {**plan, "models": public, "review_run": run,
              **({"source_sha": renderer} if reuse else {})}
    (target / "build-plan.json").write_text(json.dumps(
        output, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    return output


def _candidate_results(repo, candidate, plan, renderer):
    from cad_model_build.publish import PublishError, require_regular_tree
    from cad_model_build.test_preview import REUSE, require_reused_review, require_test_review

    try:
        require_regular_tree(candidate.absolute())
    except PublishError as exc:
        raise PagesVerificationError(str(exc)) from exc

    if git_head(repo) != renderer:
        raise PagesVerificationError("TEST requires its exact source renderer")
    if (candidate / REUSE).is_file():
        restore_source_history(repo, renderer)
        return require_reused_review(repo, candidate, plan, renderer)
    if plan.get("source_sha") != renderer:
        raise PagesVerificationError("TEST requires its exact source renderer")
    return require_test_review(candidate, plan), None


def render_review(*, repo: Path, candidate: Path, destination: Path, review: int,
                  renderer: str, run: dict, base_url: str,
                  source_repository: str, baseline: Path | None = None,
                  previous: Path | None = None) -> dict:
    # The candidate build module owns the exact export/verification evidence.
    # This producer runs with read-only credentials, never in the publisher.
    repo, candidate, destination = repo.resolve(), candidate.absolute(), destination.resolve()
    if (type(review) is not int or review < 1 or git_head(repo) != renderer
            or destination.exists() or repo.is_relative_to(destination)
            or (destination.is_relative_to(repo) and not destination.is_relative_to(repo / "build"))
            or candidate.is_relative_to(destination) or destination.is_relative_to(candidate)):
        raise PagesVerificationError("invalid review destination or source")
    plan = _read_plan(candidate)
    results, reuse = _candidate_results(repo, candidate, plan, renderer)
    if reuse is not None and (reuse["review"] != review or reuse["run"]["id"] == run["id"]):
        raise PagesVerificationError("original CAD belongs to a different TEST review")
    restore_source_history(repo, renderer)
    if previous is not None and (previous / "build-plan.json").is_file():
        receipt = json.loads((previous.parent / RECEIPT).read_text(encoding="utf-8"))
        identity = receipt["identity"]
        old = _read_plan(previous)
        if (receipt.get("schema") != 1
                or destination_parts(identity) != ("test", f"pr-{review}")
                or receipt.get("source_ref") != plan["source_ref"]
                or old.get("source_sha") != identity["source"]
                or hashlib.sha256((previous / "build-plan.json").read_bytes()).hexdigest()
                    != identity["plan_sha256"]):
            raise PagesVerificationError("previous TEST package has different review evidence")
    destination.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix="pages-review-") as tmp:
        staged = Path(tmp) / "test"
        prepare_review(candidate=candidate, target=staged, results=results, run=run,
                       baseline=baseline, previous=previous, reuse=reuse, renderer=renderer)
        site = destination / "site"
        build(source_root=repo, renderer_root=repo, build_scope=staged, destination=site,
              base_url=base_url.rstrip("/") + f"/test/pr-{review}/", source_ref=renderer,
              source_repository=source_repository, review_package=True)
        shutil.copytree(staged, site / "cad")
        identity = {"scope": "test", "review": review, "source": renderer,
                    "renderer": renderer, "build": None,
                    "plan_sha256": hashlib.sha256((staged / "build-plan.json").read_bytes()).hexdigest()}
    manifest = make_package(site, identity)
    (destination / "manifest.json").write_text(json.dumps(
        manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"TEST PR {review}: {len(manifest['files'])} static files; exact source {renderer}",
          flush=True)
    return manifest


def needs_fallback(plan: dict, results: dict) -> bool:
    """Only public variants without a current preview require old CAD files."""
    selected = _rows(plan)
    if set(results) != set(selected):
        raise PagesVerificationError("review results do not cover the candidate plan")
    return any(not row.get("qualification_only", False)
               and results[variant].get("build_status") != "passed"
               for variant, row in selected.items())


def fallback_main(argv=None):
    """Emit the GitHub output from independently validated candidate evidence."""
    parser = argparse.ArgumentParser(description="Determine whether TEST needs earlier CAD files.")
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--renderer", required=True)
    args = parser.parse_args(argv)
    plan = _read_plan(args.candidate)
    results, _ = _candidate_results(Path.cwd(), args.candidate, plan, args.renderer)
    print("required=" + str(needs_fallback(plan, results)).lower())
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--review", type=int, required=True)
    parser.add_argument("--renderer", required=True)
    parser.add_argument("--run-id", type=int, required=True)
    parser.add_argument("--run-number", type=int, required=True)
    parser.add_argument("--run-attempt", type=int, required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--source-repository", required=True)
    args = parser.parse_args(argv)
    render_review(repo=args.repo, candidate=args.candidate, destination=args.destination,
                  review=args.review, renderer=args.renderer,
                  run={"id": args.run_id, "number": args.run_number, "attempt": args.run_attempt},
                  base_url=args.base_url, source_repository=args.source_repository,
                  baseline=args.baseline, previous=args.previous)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
