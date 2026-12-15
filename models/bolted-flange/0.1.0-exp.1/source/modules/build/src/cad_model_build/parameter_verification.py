"""Native parameter and saved-design regression checks for Forge snapshots."""
from __future__ import annotations

import json
from dataclasses import asdict
from math import isclose
from pathlib import Path
from time import perf_counter

from .measurements import assembly_body_expectations, verify_measurements
from .cylindrical_verification import _verify_cylindrical_walls, verify_cylindrical_walls
from .assembly_verification import observe_assembly, physical_assembly_change
from .performance import phase
from .snapshot_batch import SnapshotBatch, query as _query, reset_document


def verify_current_parameters(backend, measured: list[dict], contract: dict) -> dict:
    """Check current native baseline, without mutation or serialization tests."""
    report = {"parameters": _parameter_table(backend)}
    verify_table(report["parameters"], contract["parameters"],
                 contract.get("forbidden_parameters", []))
    _verify_state_geometry(backend, measured, contract, contract, "baseline", report)
    if "appearance" in contract:
        report["appearance"] = _verify_appearance(backend, measured, contract["appearance"])
    if "presentation" in contract:
        report["presentation"] = _verify_presentation(backend, measured, contract["presentation"])
    report["status"] = "passed"
    return report


def verify_saved_parameters(*, saved: Path, batch: SnapshotBatch, contract: dict,
                            evidence: Path, assembly_before: dict | None = None,
                            on_assembly_edit=None) -> None:
    """Open the saved design in an independent persistent verification process."""
    engine, backend = batch.session("verify")
    trace_start = len(backend.trace)
    report = {"status": "failed"}
    try:
        with phase("verify_document_reset_open"):
            reset_document(engine, backend)
            _query(backend, "doc.open", {"path": str(saved.resolve())})
        before = [asdict(body) for body in engine.measure()]
        verify_measurements(before, contract)
        report["before"] = _parameter_table(backend)
        report["before_geometry"] = before
        verify_table(report["before"], contract["parameters"],
                     contract.get("forbidden_parameters", []))
        _verify_state_geometry(backend, before, contract, contract, "before", report)
        edits = contract.get("edits", [contract["edit"]] if "edit" in contract else [])
        expected = {name: dict(row) for name, row in contract["parameters"].items()}
        if "appearance" in contract:
            report["before_appearance"] = _verify_appearance(backend, before, contract["appearance"])
        if "presentation" in contract:
            report["before_presentation"] = _verify_presentation(backend, before, contract["presentation"])
        if "assembly" in contract:
            report["before_assembly"] = observe_assembly(
                backend, before, contract["assembly"],
                tolerance_mm=contract["tolerance_mm"],
                tolerance_mm3=contract["tolerance_mm3"],
            )
            if assembly_before is not None and report["before_assembly"]["identities"] != assembly_before["identities"]:
                raise RuntimeError("Assembly occurrence identity changed after reopen")
        report["edits"] = []
        previous_assembly = report.get("before_assembly")
        for authored_edit, reopen in zip(edits, _edited_reopen_flags(contract, edits), strict=True):
            prior_table = report.get("after", report["before"])
            # Only completed edits retain their own observations. The top-level
            # fields describe the current attempt, including a failed attempt.
            for key in list(report):
                if key in ("change", "after", "requested_changes", "change_elapsed_seconds") or key.startswith("after_"):
                    del report[key]
            edit = expand_placement_edit(contract, authored_edit)
            zero_counter_issue = _zero_counter_issue(contract, edit)
            request, values = _edit_request(edit, expected)
            report["requested_changes"] = values
            started = perf_counter()
            with phase("parameter_edit"):
                changed = _query(backend, "parameters.change", request)
            report["change_elapsed_seconds"] = perf_counter() - started
            report["change"] = changed
            # Assembly contracts may observe geometry before checking counters.
            # Missing counters remain a failure unless the specific edit opts in.
            if "assembly" in contract:
                _verify_edit_request_result(changed, values, expected)
            else:
                _verify_edit_result(changed, values, expected)
            report["after"] = _parameter_table(backend)
            for name, value in values.items():
                expected[name]["value"] = value
            verify_table(report["after"], expected, contract.get("forbidden_parameters", []))
            after = [asdict(body) for body in engine.measure()]
            report["after_geometry"] = after
            try:
                verify_measurements(after, {**contract, "bodies": edit["bodies"]})
            except RuntimeError:
                before_rows, after_rows = prior_table["all"], report["after"]["all"]
                delta = {}
                for name in sorted(before_rows.keys() | after_rows.keys()):
                    previous = before_rows.get(name, {})
                    current = after_rows.get(name, {})
                    keys = ("value", "expression", "error")
                    before = {key: previous.get(key) for key in keys}
                    after_row = {key: current.get(key) for key in keys}
                    if before != after_row:
                        delta[name] = {"before": before, "after": after_row}
                print(f"Native parameter geometry mismatch delta: {json.dumps(delta)}", flush=True)
                raise
            _verify_state_geometry(backend, after, edit, contract, "after", report)
            if "appearance" in contract:
                report["after_appearance"] = _verify_appearance(backend, after, contract["appearance"])
            if "presentation" in contract:
                report["after_presentation"] = _verify_presentation(backend, after, contract["presentation"])
            if "assembly" in contract:
                # Only this edit observation is shared; never reuse across a native edit or reopen.
                faces = {} if on_assembly_edit is not None else None
                report["after_assembly"] = observe_assembly(
                    backend, after, edit.get("assembly", contract["assembly"]),
                    tolerance_mm=contract["tolerance_mm"],
                    tolerance_mm3=contract["tolerance_mm3"],
                    face_observations=faces, reuse_linked_bores=True,
                )
                if report["after_assembly"]["identities"] != report["before_assembly"]["identities"]:
                    raise RuntimeError("Assembly occurrence identity changed after parameter edit")
                observed_change = (
                    "assembly" in edit and physical_assembly_change(
                        previous_assembly, report["after_assembly"],
                        tolerance_mm=contract["tolerance_mm"],
                        tolerance_mm3=contract["tolerance_mm3"],
                    )
                )
                _verify_edit_counters(
                    changed, physical_change=bool(zero_counter_issue and observed_change),
                )
                report["after_edit_telemetry"] = {
                    "counter_discrepancy": not (changed["recomputed"] or changed.get("restored", 0)),
                    "independently_observed_physical_change": observed_change,
                    "zero_counter_issue": zero_counter_issue,
                }
                if report["after_edit_telemetry"]["counter_discrepancy"]:
                    print(f"Native edit telemetry discrepancy: {changed}", flush=True)

                if on_assembly_edit is not None:
                    on_assembly_edit(values, changed, report["after"], after,
                                     report["after_assembly"], backend, len(report["edits"]),
                                     face_observations=faces)
                previous_assembly = report["after_assembly"]
                report["after_persistence"] = "not_requested"
                if reopen:
                    # Persistence is independent of the in-memory design assertions.
                    with phase("edited_assembly_save_reopen"):
                        edit_file = evidence.with_name("assembly-edit.sc")
                        engine.save(edit_file)
                        reset_document(engine, backend)
                        _query(backend, "doc.open", {"path": str(edit_file.resolve())})
                        reopened = [asdict(body) for body in engine.measure()]
                        verify_measurements(reopened, {**contract, "bodies": edit["bodies"]})
                        verify_table(_parameter_table(backend), expected,
                                     contract.get("forbidden_parameters", []))
                        report["after_assembly_reopened"] = observe_assembly(
                            backend, reopened, edit.get("assembly", contract["assembly"]),
                            tolerance_mm=contract["tolerance_mm"],
                            tolerance_mm3=contract["tolerance_mm3"],
                        )
                        if report["after_assembly_reopened"]["identities"] != report["before_assembly"]["identities"]:
                            raise RuntimeError("Assembly occurrence identity changed after edited reopen")
                        previous_assembly = report["after_assembly_reopened"]
                        edit_file.unlink()
                    report["after_persistence"] = "passed"
            report["edits"].append({key: report[key] for key in
                ("requested_changes", "change", "change_elapsed_seconds", "after", "after_geometry", "after_holes", "after_planar_faces", "after_cylindrical_walls", "after_conical_faces", "after_presentation", "after_appearance", "after_assembly", "after_assembly_reopened", "after_persistence", "after_edit_telemetry") if key in report})
        report["status"] = "passed"
    except Exception as exc:
        report["error"] = {"type": type(exc).__name__, "message": str(exc)}
        raise
    finally:
        evidence.write_text(json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")
        evidence.with_name("reopen-session.json").write_text(
            json.dumps(list(backend.trace[trace_start:]), indent=2, default=str) + "\n", encoding="utf-8")
    print(f"Native parameter verification: passed; {len(report['edits'])} edits "
          f"(details: {evidence.name})", flush=True)


def _edited_reopen_flags(contract: dict, edits: list[dict]) -> tuple[bool, ...]:
    """Default to all legacy reopens; explicit representative selections fail closed."""
    if "edited_reopen" not in contract:
        return (True,) * len(edits)
    selectors = contract["edited_reopen"]
    if "assembly" not in contract or not isinstance(selectors, list) or not selectors:
        raise RuntimeError("edited_reopen requires a nonempty assembly edit selection")
    selected = set()
    for selector in selectors:
        if not isinstance(selector, dict) or set(selector) not in ({"name", "value"}, {"changes"}):
            raise RuntimeError("edited_reopen selector must identify an exact parameter edit")
        matches = [i for i, edit in enumerate(edits)
                   if all(key in edit and edit[key] == value for key, value in selector.items())]
        if len(matches) != 1 or matches[0] in selected:
            raise RuntimeError("edited_reopen selector must match one unique edit")
        selected.add(matches[0])
    return tuple(i in selected for i in range(len(edits)))


def expand_placement_edit(contract: dict, edit: dict) -> dict:
    """Resolve explicit assembly geometry or named changes against the baseline.

    Omitted placements/fields retain baseline expectations, not the preceding
    edit. An empty map restores the baseline. All native assertions still run.
    """
    if "placement_changes" not in edit:
        if "bodies" in edit:
            return edit
        # The same complete unordered assembly projection as for nominal
        # geometry: do not author an identical global inventory twice.
        assembly = edit.get("assembly")
        if (contract.get("unordered_bodies") is not True
                or "assembly" not in contract or not isinstance(assembly, dict)):
            raise RuntimeError("Edit requires bodies or complete unordered assembly")
        try:
            bodies = assembly_body_expectations(assembly.get("placements"))
        except ValueError as exc:
            raise RuntimeError("Invalid explicit edited assembly geometry") from exc
        return {**edit, "bodies": bodies}
    changes = edit["placement_changes"]
    if ("bodies" in edit or "assembly" in edit or "assembly" not in contract
            or not isinstance(changes, dict)):
        raise RuntimeError("Invalid compact assembly edit")
    baseline = contract["assembly"]
    placements = baseline["placements"]
    allowed = {"minimum", "maximum", "volume_mm3", "frame",
               "origin", "local_cylinder_axes"}
    try:
        baseline_bodies = assembly_body_expectations(placements, single_body=True)
    except ValueError as exc:
        raise RuntimeError("Compact edits require complete unique single-body placements") from exc
    labels = [p["label"] for p in placements]
    if baseline_bodies != contract["bodies"]:
        raise RuntimeError("Compact edit baseline body/placement mismatch")
    if not changes.keys() <= set(labels):
        raise RuntimeError("Unknown compact edit placement")
    expanded = []
    for p in placements:
        patch = changes.get(p["label"], {})
        if (not isinstance(patch, dict) or not patch.keys() <= allowed
                or ("origin" in patch and "frame" in patch)):
            raise RuntimeError("Invalid compact placement fields")
        row = {**p, **{k: v for k, v in patch.items() if k != "origin"}}
        if "origin" in patch:
            row["frame"] = {**p["frame"], "origin": patch["origin"]}
        expanded.append(row)
    result = {k: v for k, v in edit.items() if k != "placement_changes"}
    try:
        result["bodies"] = assembly_body_expectations(expanded, single_body=True)
    except ValueError as exc:
        raise RuntimeError("Invalid compact edited body geometry") from exc
    result["assembly"] = {**baseline, "placements": expanded}
    return result


def verify_table(table: dict, expected: dict, forbidden: list[str]) -> None:
    """Distinguish native user parameters from ordinary feature inputs."""
    rows = table["user"]
    if set(rows) != set(expected):
        raise RuntimeError(f"Expected user parameters {sorted(expected)}, got {sorted(rows)}")
    if set(forbidden) & set(table["all"]):
        raise RuntimeError("Unexpected named derived parameters")
    for name, wanted in expected.items():
        row = rows[name]
        if (row["unit"] != wanted["unit"] or row.get("error")
                or not isclose(row["value"], wanted["value"], rel_tol=0, abs_tol=1e-8)):
            raise RuntimeError(f"Incorrect native parameter {name}: {row}")


def _edit_request(edit: dict, expected: dict) -> tuple[dict, dict]:
    """Build one atomic edit request without accepting unknown user parameters.

    A row can change several coupled dimensions in one native recomputation.
    Preserve the existing single-parameter contract and request form.
    """
    if "changes" in edit:
        values = edit["changes"]
        if ("name" in edit or "value" in edit or not isinstance(values, dict)
                or not values):
            raise RuntimeError("Expected one nonempty atomic parameter change map")
        request = {"changes": dict(values)}
    else:
        values = {edit["name"]: edit["value"]}
        request = {"name": edit["name"], "expression": edit["value"]}
    if not set(values) <= set(expected):
        raise RuntimeError("Parameter edit names must be declared user parameters")
    return request, dict(values)


def _verify_edit_request_result(changed: dict, values: dict, expected: dict) -> None:
    if changed["errors"] or not any(values[name] != expected[name]["value"] for name in values):
        raise RuntimeError(f"Native parameter edit failed: {changed}")


def _zero_counter_issue(contract: dict, edit: dict) -> str | None:
    """Require an explicit, tracked exception on a fully specified assembly edit."""
    if "zero_counter_issue" not in edit:
        return None
    issue = edit["zero_counter_issue"]
    if ("assembly" not in contract or "assembly" not in edit
            or not isinstance(issue, str) or not issue.strip()):
        raise RuntimeError("Zero-counter exception requires an explicit assembly edit and issue reference")
    return issue


def _verify_edit_counters(changed: dict, *, physical_change: bool = False) -> None:
    recomputed, restored = changed["recomputed"], changed.get("restored", 0)
    if (type(recomputed) is not int or type(restored) is not int
            or min(recomputed, restored) < 0
            or (not (recomputed or restored) and not physical_change)):
        raise RuntimeError(f"Native parameter edit failed: {changed}")


def _verify_edit_result(changed: dict, values: dict, expected: dict) -> None:
    """Existing single-body gate remains strict; a cached restore is valid."""
    _verify_edit_request_result(changed, values, expected)
    _verify_edit_counters(changed)


def _parameter_table(backend) -> dict:
    table = {}
    for kind in ("user", "all"):
        response = _query(backend, "parameters.list", {"filter": kind})
        if response["cycles"]:
            raise RuntimeError(f"Native parameter cycles: {response['cycles']}")
        table[kind] = {row["name"]: row for row in response["parameters"]}
    return table


def _verify_state_geometry(backend, bodies: list[dict], expected: dict,
                           contract: dict, prefix: str, report: dict) -> None:
    """Share one face observation only within the current unchanged document."""
    checks = (
        ("holes", verify_hole_centers),
        ("cylindrical_walls", None),
        ("conical_faces", verify_conical_faces),
        ("planar_faces", verify_planar_faces),
    )
    if not any(key in expected for key, _ in checks):
        return
    if len(bodies) != 1:
        raise RuntimeError("Native face verification requires one body")
    tolerance = contract["tolerance_mm"]
    faces = _query(backend, "model.faces", {"body": bodies[0]["name"]})["faces"]
    for key, verify in checks:
        if key not in expected:
            continue
        if key == "cylindrical_walls":
            value = _verify_cylindrical_walls(
                backend, bodies, expected[key], tolerance, faces=faces)
        else:
            value = verify(faces, expected[key], tolerance)
        report[f"{prefix}_{key}"] = value


def verify_hole_centers(faces: list[dict], expected: dict, tolerance: float) -> list:
    """Match the cylindrical radius and XY axes to each expected hole center."""
    centers = []
    for face in faces:
        cylinder = face.get("cylinder")
        if cylinder and isclose(cylinder["radius"], expected["radius_mm"],
                                rel_tol=0, abs_tol=tolerance):
            xy = cylinder["origin"][:2]
            if not any(all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
                           for a, b in zip(xy, existing, strict=True))
                       for existing in centers):
                centers.append(xy)
    wanted = expected["centers"]
    if len(centers) != len(wanted) or any(
        not any(all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
                    for a, b in zip(point, actual, strict=True)) for actual in centers)
        for point in wanted
    ):
        raise RuntimeError(f"Expected bore centers {wanted}, got {centers}")
    return sorted(centers)


def verify_planar_faces(faces: list[dict], expected: list[dict], tolerance: float) -> list:
    """Compare axis-normal face coordinates including multiplicity.

    The explicit interval excludes exterior walls. The contract is useful
    for repeated rectangular through openings whose volume alone cannot
    distinguish their positions.
    """
    observed = []
    for group in expected:
        axis = {"x": 0, "y": 1, "z": 2}[group["axis"]]
        low, high = group["interval_mm"]
        coords = sorted(
            face["point"][axis]
            for face in faces
            if face.get("plane_normal") is not None
            and isclose(abs(face["plane_normal"][axis]), 1,
                        rel_tol=0, abs_tol=tolerance)
            and low + tolerance < face["point"][axis] < high - tolerance
        )
        wanted = sorted(group["coordinates_mm"])
        if len(coords) != len(wanted) or any(
            not isclose(a, b, rel_tol=0, abs_tol=tolerance)
            for a, b in zip(coords, wanted)
        ):
            raise RuntimeError(
                f"Expected internal {group['axis']} face coordinates {wanted}, got {coords}"
            )
        observed.append({"axis": group["axis"], "coordinates_mm": coords})
    return observed


def verify_conical_faces(faces: list[dict], expected: list[dict],
                         tolerance: float) -> list:
    """Match cone apex, signed opening axis, half-angle and trimmed area."""
    observed = []
    for wanted in expected:
        matches = [
            face for face in faces if (cone := face.get("cone"))
            and all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
                    for a, b in zip(cone["apex"], wanted["apex_mm"], strict=True))
            and all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
                    for a, b in zip(cone["axis"], wanted["axis"], strict=True))
            and isclose(cone["half_angle_deg"], wanted["half_angle_deg"],
                        rel_tol=0, abs_tol=tolerance)
        ]
        area = sum(face["area"] for face in matches)
        if not matches or not isclose(area, wanted["area_mm2"],
                                      rel_tol=1e-7, abs_tol=0.01):
            raise RuntimeError(f"Expected conical surface {wanted}, got area {area}")
        observed.append({**wanted, "area_mm2": area})
    return observed


def _verify_presentation(backend, bodies: list[dict], expected: dict) -> dict:
    """Inspect saved final-body material, appearance and physical mass."""
    if len(bodies) != 1:
        raise RuntimeError("Presentation verification requires one body")
    body = bodies[0]
    response = _query(backend, "assembly.mass_properties", {"every_placement": True})
    observed = [item for occurrence in response["occurrences"]
                for item in occurrence["bodies"]]
    if len(observed) != 1 or observed[0]["name"] != body["name"]:
        raise RuntimeError("Unexpected native material body identity")
    definition = _query(backend, "material.inspect", {"material": expected["material"]})
    appearance = _query(backend, "appearance.list", {"body": body["name"]})
    look = appearance["body"]["appearance"]
    verify_presentation(body, observed[0], definition, look, expected)
    return {"body": observed[0], "definition": definition, "appearance": look}


def verify_presentation(body: dict, measured: dict, definition: dict,
                        appearance: dict, expected: dict) -> None:
    """Check independent mass from geometric volume, definition and actual display."""
    density = expected["density_g_cm3"]
    if (measured.get("material") != expected["material"]
            or definition.get("name") != expected["material"]
            or not isclose(definition["density_g_cm3"], density, rel_tol=0, abs_tol=1e-9)
            or not isclose(measured["volume_mm3"], body["volume_mm3"], rel_tol=0, abs_tol=0.01)
            or not isclose(measured["mass_kg"], body["volume_mm3"] * density / 1e6,
                           rel_tol=1e-7, abs_tol=1e-9)
            or str(appearance.get("color")).upper() != expected["color"].upper()):
        raise RuntimeError(f"Native material/mass/appearance mismatch: {measured}, {definition}, {appearance}")


def _verify_appearance(backend, bodies: list[dict], expected: dict) -> dict:
    """Verify saved display color without assigning a physical material."""
    if len(bodies) != 1:
        raise RuntimeError("Appearance verification requires one body")
    response = _query(backend, "appearance.list", {"body": bodies[0]["name"]})
    appearance = response["body"]["appearance"]
    verify_appearance(appearance, expected)
    return appearance


def verify_appearance(appearance: dict, expected: dict) -> None:
    """Reject missing or different display color independently of material."""
    if not isinstance(appearance, dict) or str(appearance.get("color")).upper() != expected["color"].upper():
        raise RuntimeError(f"Native appearance mismatch: {appearance}")
