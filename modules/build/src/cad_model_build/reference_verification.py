"""Independent pinned production STEP comparison in the verification session."""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from .snapshot_batch import SnapshotBatch, query, reset_document
from .performance import phase
from .profile_verification import verify_profile_pairs
from .profile_correction import verify_historical_profile_pair, verify_corrected_profile
from .reference_occurrence_audit import ROT_TOL, audit_occurrences


def reference_bytes(source: Path, contract: dict) -> bytes:
    """Load a pinned STEP from reference/ relative to the model's ci.yml."""
    name = contract["file"]
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise RuntimeError("Reference STEP must be a model-local path")
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or path.suffix.lower() not in (".step", ".stp"):
        raise RuntimeError("Reference STEP must be a model-local path")
    if len(path.parts) < 2 or path.parts[0] != "reference":
        raise RuntimeError("Reference STEP must use the model-local reference directory")
    owner = next((parent for parent in source.resolve().parents
                  if (parent / "ci.yml").is_file()), None)
    if owner is None:
        raise RuntimeError("Reference STEP has no model owner")
    root = owner / "reference"
    target = owner / path
    if not target.resolve().is_relative_to(root):
        raise RuntimeError("Reference STEP escapes its reference directory")
    data = target.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != contract["git_blob"]:
        raise RuntimeError("Reference STEP Git blob mismatch")
    return data


def reference_translation(contract: dict) -> tuple[float, float, float]:
    """Return an explicit, finite reference-only translation in millimetres."""
    value = contract.get("translation_mm", [0, 0, 0])
    if (not isinstance(value, list) or len(value) != 3
            or any(type(axis) not in (int, float) or not math.isfinite(axis)
                   for axis in value)):
        raise RuntimeError("Reference STEP translation must be three finite numbers")
    return tuple(value)


def verify_comparison(comparison: dict, contract: dict) -> None:
    """Reject mismatched geometry, invalid comparison or excessive difference."""
    if (comparison.get("identical") is not True
            or not 0 <= comparison["deviation"]["max_mm"] <= contract["tolerance_mm"]
            or not abs(comparison["difference"]["volume_mm3"])
            <= contract["volume_tolerance_mm3"]):
        raise RuntimeError(f"Production STEP comparison failed: {comparison}")


def _same_bounds(candidate, reference, contract):
    return all(
        len(getattr(candidate, limit)) == len(getattr(reference, limit)) == 3
        and all(math.isclose(a, b, rel_tol=0, abs_tol=contract["tolerance_mm"])
                for a, b in zip(getattr(candidate, limit),
                                getattr(reference, limit), strict=True))
        for limit in ("minimum", "maximum")
    )


def _diagnostic_reference_pairs(candidates, references, contract):
    """Observe uniquely located bodies after a strict match fails.

    These pairs are only diagnostic; a volume mismatch can never pass the
    production reference gate. Do not guess among ambiguous placements.
    """
    pairs = []
    for candidate in candidates:
        matches = [r for r in references if _same_bounds(candidate, r, contract)]
        if len(matches) != 1:
            continue
        reference = matches[0]
        if sum(_same_bounds(c, reference, contract) for c in candidates) == 1:
            pairs.append((candidate, reference))
    return pairs


def match_reference_bodies(candidates, references, contract):
    """Match closed world-space solids without relying on names or import order."""
    count = contract["body_count"]
    if type(count) is not int or count < 2:
        raise RuntimeError("Multi-body reference count must be an integer >= 2")
    if len(candidates) != count or len(references) != count:
        raise RuntimeError("Production STEP body count mismatch")
    if any(not body.closed for body in (*candidates, *references)):
        raise RuntimeError("Expected closed candidate and reference bodies")
    remaining = list(references)
    pairs = []
    for candidate in candidates:
        matches = [
            reference for reference in remaining
            if math.isclose(candidate.volume_mm3, reference.volume_mm3,
                            rel_tol=0, abs_tol=contract["volume_tolerance_mm3"])
            and all(len(getattr(candidate, limit)) == len(getattr(reference, limit)) == 3
                    and all(math.isclose(a, b, rel_tol=0,
                                         abs_tol=contract["tolerance_mm"])
                            for a, b in zip(getattr(candidate, limit),
                                            getattr(reference, limit), strict=True))
                    for limit in ("minimum", "maximum"))
        ]
        if len(matches) != 1:
            raise RuntimeError(
                f"Expected one world-space STEP match for {candidate.name}, got {len(matches)}"
            )
        reference = matches[0]
        remaining.remove(reference)
        pairs.append((candidate, reference))
    return pairs


def _verify_historical_signature(row, correction, contract):
    """Require the exact documented original body identities."""
    if not isinstance(correction.get("provenance"), str) or not correction["provenance"]:
        raise RuntimeError("Reference correction requires source provenance")
    for role, volume_key in (("candidate", "corrected_volume_mm3"),
                             ("reference", "historical_volume_mm3")):
        body = row[role]
        if (not body["closed"]
                or not math.isclose(body["volume_mm3"], correction[volume_key],
                                    rel_tol=0, abs_tol=contract["volume_tolerance_mm3"])
                or any(not math.isclose(a, b, rel_tol=0, abs_tol=contract["tolerance_mm"])
                       for limit in ("minimum", "maximum")
                       for a, b in zip(body[limit], correction[limit], strict=True))):
            raise RuntimeError("Historical correction body signature mismatch")


def _verify_historical_correction(row, correction, contract):
    """Require the exact documented original defect, not an arbitrary mismatch."""
    _verify_historical_signature(row, correction, contract)
    comparison = row["comparison"]
    # This contract covers a documented missing subtraction in an old export.
    # Require exactly the original missing material, never accept additions.
    if (comparison.get("identical") is not False
            or not math.isclose(comparison["deviation"]["max_mm"],
                                correction["historical_deviation_mm"], rel_tol=0,
                                abs_tol=contract["tolerance_mm"])
            or not math.isclose(comparison["difference"]["volume_mm3"],
                                correction["historical_volume_mm3"] - correction["corrected_volume_mm3"],
                                rel_tol=0, abs_tol=contract["volume_tolerance_mm3"])
            or comparison["only_in_a"]["regions"] != 0
            or comparison["only_in_b"]["regions"] != correction["missing_cut_regions"]
            or comparison.get("unlisted_regions") != 0
            or comparison["a"]["faces"] != correction["corrected_faces"]
            or comparison["b"]["faces"] != correction["historical_faces"]):
        raise RuntimeError("Historical STEP discrepancy does not match the documented missing cut")


def _compare_source_correction(engine, backend, source, target, row, correction, contract):
    """Strictly compare the one corrected body against independent pinned STEP."""
    if "profiles" in correction:
        _verify_historical_signature(row, correction, contract)
        if (row.get("verification") != "independent-profile-correction"
                or row.get("correction_profile", {}).get("status") != "passed"):
            raise RuntimeError("Historical profile correction proof is missing")
    else:
        _verify_historical_correction(row, correction, contract)
    data = reference_bytes(source, correction)
    target.write_bytes(data)
    before = {body.name: body for body in engine.measure()}
    with phase("reference_import"):
        imported = query(backend, "file.insert_step", {
            "path": str(target.resolve()), "name": "SourceCorrection", "link": False,
        })
    if imported["content_sha256"] != hashlib.sha256(data).hexdigest():
        raise RuntimeError("Native correction import digest mismatch")
    after = {body.name: body for body in engine.measure()}
    if len(after) != len(before) + 1 or any(after.get(name) != body for name, body in before.items()):
        raise RuntimeError("Source correction changed the original body inventory")
    (reference,) = [body for name, body in after.items() if name not in before]
    candidate = before[row["candidate"]["name"]]
    if (not reference.closed or not _same_bounds(candidate, reference, contract)
            or not math.isclose(candidate.volume_mm3, reference.volume_mm3, rel_tol=0,
                                abs_tol=contract["volume_tolerance_mm3"])):
        raise RuntimeError("Independent source correction body mismatch")
    if "profiles" in correction:
        with phase("reference_profile_correction"):
            proof = verify_corrected_profile(backend, asdict(reference), correction, contract)
        return {"status": "passed", "git_blob": correction["git_blob"],
                "provenance": correction["provenance"], "reference": asdict(reference),
                "candidate": asdict(candidate), "verification": "independent-profile",
                "profile_verification": proof}
    with phase("reference_compare"):
        comparison = query(backend, "inspect.compare", {
            "a": candidate.name, "b": reference.name,
            "tolerance": contract["tolerance_mm"], "spacing": contract["spacing_mm"],
            "measure_regions": False,
        })
    verify_comparison(comparison, contract)
    return {"status": "passed", "git_blob": correction["git_blob"],
            "provenance": correction["provenance"], "reference": asdict(reference),
            "candidate": asdict(candidate), "comparison": comparison}


def _pose_error_bound(group, candidates):
    """Conservative bound for observed relative transform roundoff (mm)."""
    radius = 0.0
    for member in group["members"]:
        body = candidates[member["candidate"]]
        origin = member["candidate_frame"]["origin"]
        radius = max(radius, math.sqrt(sum(
            max(abs(low - o), abs(high - o)) ** 2
            for low, high, o in zip(body.minimum, body.maximum, origin, strict=True))))
    return (math.sqrt(3) * group["max_position_delta_mm"]
            + 3 * group["max_rotation_delta"] * radius
            + 12 * ROT_TOL * radius)



def _correction_reuse_guard(candidates, references, pairs, contract, report):
    """Prove strict independent matching for every non-correction body.

    The known historical discrepancy must be uniquely identified by its exact
    independent signature. A diagnostic bounds match alone never grants
    linked-definition reuse. The historical body itself must remain direct.
    """
    correction = contract["source_correction"]
    count = contract["body_count"]
    if ("matching_error" not in report or len(pairs) != count or count < 3
            or len({c.name for c, _ in pairs}) != count
            or len({r.name for _, r in pairs}) != count):
        return None

    def signature(body, volume_key):
        return (body.closed
                and math.isclose(body.volume_mm3, correction[volume_key],
                                 rel_tol=0, abs_tol=contract["volume_tolerance_mm3"])
                and all(math.isclose(a, b, rel_tol=0, abs_tol=contract["tolerance_mm"])
                        for limit in ("minimum", "maximum")
                        for a, b in zip(getattr(body, limit), correction[limit], strict=True)))
    try:
        known = [(c, r) for c, r in pairs
                 if signature(c, "corrected_volume_mm3")
                 and signature(r, "historical_volume_mm3")]
        if len(known) != 1:
            return None
        candidate, reference = known[0]
        if math.isclose(candidate.volume_mm3, reference.volume_mm3,
                        rel_tol=0, abs_tol=contract["volume_tolerance_mm3"]):
            return None
        strict_pairs = match_reference_bodies(
            [c for c in candidates if c.name != candidate.name],
            [r for r in references if r.name != reference.name],
            {**contract, "body_count": count - 1},
        )
        expected = {(c.name, r.name) for c, r in pairs
                    if c.name != candidate.name}
        if {(c.name, r.name) for c, r in strict_pairs} != expected:
            return None
        return candidate.name, reference.name
    except (RuntimeError, ValueError, TypeError, KeyError):
        return None


def _verify_multi_reference(engine, backend, candidates, contract, report, *,
                            source=None, correction_target=None):
    """Require every physical body; optional linked-definition prototype."""
    count = contract["body_count"]
    if type(count) is not int or count < 2 or len(candidates) != count:
        raise RuntimeError("Unexpected candidate body count")
    names = {body.name for body in candidates}
    if len(names) != count:
        raise RuntimeError("Candidate body names are not unique")
    bodies = engine.measure()
    if len(bodies) != 2 * count or len({body.name for body in bodies}) != len(bodies):
        raise RuntimeError("Unexpected imported STEP body inventory")
    current = {body.name: body for body in bodies}
    if any(current.get(body.name) != body for body in candidates):
        raise RuntimeError("STEP import changed a candidate body")
    references = [body for body in bodies if body.name not in names]
    if any(not body.closed for body in (*candidates, *references)):
        raise RuntimeError("Expected closed candidate and reference bodies")
    report["body_count"] = count
    report["pairs"] = []
    try:
        pairs = match_reference_bodies(candidates, references, contract)
    except RuntimeError as error:
        # Keep the gate strict, but expose every independently identified
        # body and comparison rather than hiding later evidence.
        report["matching_error"] = str(error)
        report["candidate_inventory"] = [asdict(body) for body in candidates]
        report["reference_inventory"] = [asdict(body) for body in references]
        pairs = _diagnostic_reference_pairs(candidates, references, contract)
    reuse = contract.get("reuse_linked_definitions", False)
    audit_only = contract.get("audit_linked_definitions", False)
    if type(reuse) is not bool or type(audit_only) is not bool:
        raise RuntimeError("Linked definition flags must be boolean")
    if reuse and audit_only:
        raise RuntimeError("Linked reuse cannot replace audit-only checks")
    rows = {(c.name, r.name): {"candidate": asdict(c), "reference": asdict(r)}
            for c, r in pairs}
    report["pairs"] = list(rows.values())
    failures = []
    groups = []
    audit = None
    correction_key = None
    if reuse and "source_correction" in contract:
        correction_key = _correction_reuse_guard(candidates, references, pairs, contract, report)
        report["correction_reuse_guard"] = {
            "status": "proved" if correction_key else "fallback",
            "direct_correction_pair": list(correction_key) if correction_key else None,
        }
    if reuse or audit_only:
        try:
            audit = audit_occurrences(
                list(rows), query(backend, "component.list", {}),
                query(backend, "assembly.mass_properties", {"every_placement": True}),
            )
            report["occurrence_audit"] = audit
        except (ValueError, KeyError, TypeError, RuntimeError) as exc:
            audit = None
            report["occurrence_audit"] = {
                "status": "unsupported", "error": f"{type(exc).__name__}: {exc}"}

    # A model-owned independent profile proves these physical pairs directly.
    # Do not silently fall back to a passing sampled result on a profile mismatch.
    with phase("reference_profile"):
        profile_keys = verify_profile_pairs(
            backend, rows, contract.get("profile_prisms", []),
            volume_tolerance=contract["volume_tolerance_mm3"],
        )
    if correction_key in profile_keys:
        raise RuntimeError("Historical correction must remain a direct comparison")

    # A fully proved profile group needs no representative STEP comparison.
    # Preserve the global one-to-one guard, even for profile-covered groups.
    if (reuse and audit is not None
            and ("matching_error" not in report or correction_key)
            and all(g["one_to_one"] and (
                g["eligible_for_review"] or all(
                    (m["candidate"], m["reference"]) in profile_keys
                    for m in g["members"]))
                for g in audit["groups"])):
        proposed = audit["groups"]
        if correction_key:
            correction_groups = [g for g in proposed
                if any((member["candidate"], member["reference"]) == correction_key
                       for member in g["members"])]
            if (len(correction_groups) == 1
                    and correction_groups[0]["member_count"] == 1):
                groups = proposed
            else:
                report["correction_reuse_guard"]["status"] = "fallback-non-singleton"
        elif "source_correction" not in contract:
            groups = proposed

    correction = contract.get("source_correction")
    profile_correction = correction is not None and "profiles" in correction
    if profile_correction and correction_key is None:
        raise RuntimeError("Historical profile correction requires a unique proved discrepancy")

    def compare(key):
        row = rows[key]
        if profile_correction and key == correction_key:
            _verify_historical_signature(row, correction, contract)
            with phase("reference_profile_correction"):
                row["correction_profile"] = verify_historical_profile_pair(
                    backend, row, correction, contract)
            row.update(status="failed", verification="independent-profile-correction")
            failures.append(key[0])
            return None
        with phase("reference_compare"):
            comparison = query(backend, "inspect.compare", {
                "a": key[0], "b": key[1],
                "tolerance": contract["tolerance_mm"], "spacing": contract["spacing_mm"],
                "measure_regions": False,
            })
        row["comparison"] = comparison
        row["verification"] = "direct"
        try:
            verify_comparison(comparison, contract)
        except RuntimeError:
            row["status"] = "failed"
            failures.append(key[0])
        else:
            row["status"] = "passed"
        return comparison

    if not groups:
        for key in rows:
            if key not in profile_keys:
                compare(key)
    else:
        candidate_by_name = {c.name: c for c in candidates}
        for group in groups:
            keys = [(m["candidate"], m["reference"]) for m in group["members"]
                    if (m["candidate"], m["reference"]) not in profile_keys]
            if not keys:
                continue
            first = keys[0]
            comparison = compare(first)
            bound = _pose_error_bound(group, candidate_by_name)
            if (rows[first]["status"] != "passed"
                    or comparison["deviation"]["max_mm"] + bound >= contract["tolerance_mm"]):
                for key in keys[1:]:
                    compare(key)
                continue
            for key in keys[1:]:
                rows[key].update(status="passed", verification="linked-definition",
                    comparison_reused_from={
                        "candidate": first[0], "reference": first[1],
                        "candidate_definition": group["candidate_definition"],
                        "reference_definition": group["reference_definition"],
                        "representative_max_deviation_mm": comparison["deviation"]["max_mm"],
                        "pose_error_bound_mm": bound,
                    })
    required = "independent-profile-correction" if profile_correction else "direct"
    if correction_key and rows[correction_key].get("verification") != required:
        raise RuntimeError("Historical correction must remain a direct comparison")
    if any(row.get("verification") not in {"direct", "linked-definition", "independent-profile", "independent-profile-correction"}
           for row in rows.values()):
        raise RuntimeError("Unverified physical reference pair")
    report["direct_comparisons"] = sum(row["verification"] == "direct" for row in rows.values())
    report["profile_comparisons"] = len(profile_keys)
    report["correction_profile_comparisons"] = int(profile_correction)
    report["linked_occurrences"] = sum(row["verification"] == "linked-definition" for row in rows.values())
    report["comparison_mode"] = ("profile-and-step" if profile_keys else
                                 "linked-definitions" if report["linked_occurrences"]
                                 else "physical-bodies")
    report["passed_pairs"] = sum(row["status"] == "passed" for row in report["pairs"])
    correction = contract.get("source_correction")
    if correction is not None:
        # Keep the original result visible and require one, and only one,
        # exact historical defect with a separate strict independent match.
        report["historical_status"] = "failed" if "matching_error" in report or failures else "passed"
        if (source is None or correction_target is None
                or len(pairs) != count or len(failures) != 1
                or report["passed_pairs"] != count - 1
                or "matching_error" not in report):
            raise RuntimeError("Expected exactly one documented historical reference correction")
        (row,) = [row for row in report["pairs"] if row["status"] == "failed"]
        report["source_correction"] = _compare_source_correction(
            engine, backend, source, correction_target, row, correction, contract)
        report["accepted_pairs"] = count
        report["status"] = "passed"
        return
    if "matching_error" in report or failures:
        raise RuntimeError(
            f"Production STEP reference gate failed: {report['passed_pairs']}/{count} "
            f"comparisons passed; matching={report.get('matching_error')}; "
            f"failed bodies={failures}"
        )
    report["status"] = "passed"


def verify_saved_reference(*, saved: Path, source: Path, batch: SnapshotBatch,
                           contract: dict, evidence: Path) -> None:
    """Compare the default saved body in an isolated reopened native document."""
    if "source_correction" in contract and "body_count" not in contract:
        raise RuntimeError("Source correction requires an explicit multi-body reference")
    if "profile_prisms" in contract and "body_count" not in contract:
        profiles = contract["profile_prisms"]
        if not isinstance(profiles, list) or len(profiles) != 1:
            raise RuntimeError("Single-body reference requires exactly one independent profile")
    data = reference_bytes(source, contract)
    translation = reference_translation(contract)
    engine, backend = batch.session("verify")
    trace_start = len(backend.trace)
    report = {"status": "failed", "reference_git_blob": contract["git_blob"],
              "reference_translation_mm": translation}
    try:
        with phase("reference_document_reset_open"):
            reset_document(engine, backend)
            query(backend, "doc.open", {"path": str(saved.resolve())})
        candidates = engine.measure()
        multi = "body_count" in contract
        if multi and any(translation):
            raise RuntimeError("Multi-body STEP comparison requires original world coordinates")
        if not multi:
            (candidate,) = candidates
            if not candidate.closed:
                raise RuntimeError("Expected a closed candidate")
        with TemporaryDirectory(prefix="reference-", dir=batch.workspace) as tmp:
            target = Path(tmp) / "production-reference.step"
            target.write_bytes(data)
            with phase("reference_import"):
                imported = query(backend, "file.insert_step", {
                    "path": str(target.resolve()), "name": "ProductionReference", "link": False,
                })
            if imported["content_sha256"] != hashlib.sha256(data).hexdigest():
                raise RuntimeError("Native reference import digest mismatch")
            if multi:
                _verify_multi_reference(
                    engine, backend, candidates, contract, report, source=source,
                    correction_target=Path(tmp) / "source-correction.step",
                )
            else:
                bodies = engine.measure()
                if len(bodies) != 2:
                    raise RuntimeError("Expected one candidate and one reference body")
                (reference,) = [body for body in bodies if body.name != candidate.name]
                if not reference.closed:
                    raise RuntimeError("Expected a closed reference")
                if not abs(candidate.volume_mm3 - reference.volume_mm3) <= contract["volume_tolerance_mm3"]:
                    raise RuntimeError("Production STEP volume mismatch")
                if any(translation):
                    query(backend, "solid.move", {
                        "bodies": [reference.name], "translate": list(translation),
                    })
                    moved = engine.measure()
                    if len(moved) != 2 or candidate not in moved:
                        raise RuntimeError("Reference translation changed the candidate")
                    (reference,) = [body for body in moved if body.name != candidate.name]
                    if not reference.closed or not abs(candidate.volume_mm3 - reference.volume_mm3) <= contract["volume_tolerance_mm3"]:
                        raise RuntimeError("Translated reference volume mismatch")
                report.update(candidate=asdict(candidate), reference=asdict(reference))
                if "profile_prisms" in contract:
                    key = (candidate.name, reference.name)
                    row = {"candidate": report["candidate"], "reference": report["reference"]}
                    report["pairs"] = [row]
                    with phase("reference_profile"):
                        verified = verify_profile_pairs(
                            backend, {key: row}, contract["profile_prisms"],
                            volume_tolerance=contract["volume_tolerance_mm3"])
                    if verified != {key}:
                        raise RuntimeError("Single-body independent profile not verified")
                    report.update(comparison_mode="independent-profile", direct_comparisons=0,
                                  profile_comparisons=1, passed_pairs=1)
                else:
                    with phase("reference_compare"):
                        comparison = query(backend, "inspect.compare", {
                            "a": candidate.name, "b": reference.name,
                            "tolerance": contract["tolerance_mm"], "spacing": contract["spacing_mm"],
                            "measure_regions": False,
                        })
                    report["comparison"] = comparison
                    verify_comparison(comparison, contract)
                report["status"] = "passed"
    finally:
        evidence.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        evidence.with_name("reference-comparison-session.json").write_text(
            json.dumps(list(backend.trace[trace_start:]), indent=2, default=str) + "\n",
            encoding="utf-8")
        print(f"Native production STEP comparison: {report['status']} "
              f"(details: {evidence.name})", flush=True)
