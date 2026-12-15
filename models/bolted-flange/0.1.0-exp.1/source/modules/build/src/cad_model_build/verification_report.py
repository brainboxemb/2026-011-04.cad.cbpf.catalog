"""Readable results for the current resolved CAD build, from existing evidence."""
from __future__ import annotations

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
from urllib.parse import quote

from .verification_paths import load_expectations, verification_path


REPORT = "verification-report.md"


def _read(path: Path):
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _cell(value) -> str:
    return str(value).replace("|", "&#124;").replace("\n", " ")


def _seconds(value) -> str:
    return "—" if value is None else f"{value:.2f}"


def _expectations(repo, row):
    if not row.get("source"):
        return None, None, "Source path unavailable."
    try:
        path = verification_path(repo / row["source"], ".expected.yml")
        if not path.is_file():
            return None, None, "No independent expectation file."
        return load_expectations(path), path.relative_to(repo).as_posix(), None
    except (OSError, RuntimeError, ValueError) as exc:
        return None, None, f"Expectation file unavailable: {exc}"


def _source_link(repo, scope, path, source_sha):
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository) and re.fullmatch(
            r"[0-9a-f]{40}", source_sha or ""):
        return f"https://github.com/{repository}/blob/{source_sha}/{quote(path)}"
    return quote(Path(os.path.relpath(repo / path, scope)).as_posix())


def _specification(repo, row):
    if not row.get("source"):
        return None
    source = (repo / row["source"]).resolve()
    for parent in source.parents:
        if parent.name == "cbpf" and (parent.parent / "ci.yml").is_file():
            spec = parent.parent / "verify" / "verification.md"
            if spec.is_file():
                return spec.relative_to(repo.resolve()).as_posix()
            break
    return None


def _planned_parameter_checks(contract, mode):
    """Count declared requests, not commands or model-specific test edits."""
    if not contract:
        return None, None
    if mode not in ("full", "regression") or "parameters" not in contract:
        return 0, 0
    edits = contract.get("edits", [contract["edit"]] if "edit" in contract else [])
    if not isinstance(edits, list):
        return None, None
    if "assembly" not in contract:
        return len(edits), 0
    selectors = contract.get("edited_reopen", edits)
    return len(edits), len(selectors) if isinstance(selectors, list) else None


def _evidence(folder, filename, requested, *, applicable=True):
    data = _read(folder / filename) if folder is not None else None
    if data is not None:
        status = data.get("status", "recorded") if isinstance(data, dict) else "recorded"
    else:
        status = ("not recorded" if requested else
                  "not requested" if applicable else "not applicable")
    return data, status


def _geometry_summary(bodies):
    if not bodies:
        return "—", "—", "—", "—"
    volume = sum(body["volume_mm3"] for body in bodies)
    lower = [min(body["minimum"][i] for body in bodies) for i in range(3)]
    upper = [max(body["maximum"][i] for body in bodies) for i in range(3)]
    bounds = " to ".join("(" + ", ".join(f"{v:.9g}" for v in point) + ")" for point in (lower, upper))
    return len(bodies), sum(body["closed"] is True for body in bodies), f"{volume:.6f}", bounds


def _variant(scope, repo, row, profile, *, source_sha=None, use_evidence=True):
    folder = (scope / row.get("commands", f"models/{row['id']}/solidcraft.json")).parent
    evidence_folder = folder if use_evidence else None
    mode = row.get("verification", "full")
    contract, expectation_path, note = _expectations(repo, row)
    expected = contract or {}
    specification = _specification(repo, row)
    planned_edits, planned_reopens = _planned_parameter_checks(contract, mode)
    record = (_read(folder / "verification-scope.json") or {}) if use_evidence else {}
    measured = _read(folder / "measurements.json") if use_evidence else None
    full_geometry = mode in ("full", "regression")
    parameter_file = "parameter-verification.json" if full_geometry else "parameter-baseline.json"
    params, parameter_status = _evidence(evidence_folder, parameter_file, "parameters" in expected,
                                         applicable="parameters" in expected)
    checks_requested = record.get("model_checks", mode == "focused" or
                                  (full_geometry and expected.get("model_checks", False)))
    checks, checks_status = _evidence(evidence_folder, "model-checks.json", checks_requested,
                                      applicable=bool(expected.get("model_checks") or checks_requested))
    reference, reference_status = _evidence(
        evidence_folder, "reference-comparison.json", full_geometry and "reference_step" in expected,
        applicable="reference_step" in expected)
    assembly, assembly_status = _evidence(evidence_folder, "assembly-verification.json", "assembly" in expected,
                                          applicable="assembly" in expected)
    joint_file = "joint-verification.json" if full_geometry else "joint-baseline.json"
    joint, joint_status = _evidence(evidence_folder, joint_file, "joint_motion" in expected,
                                    applicable="joint_motion" in expected)
    drawings, drawing_status = _evidence(evidence_folder, "drawing-artifacts.json", bool(row.get("drawings")),
                                         applicable=bool(row.get("drawings")))
    rpc = profile.get("direct_rpc", {})
    return {
        "id": row["id"], "mode": mode, "profile": profile, "record": record,
        "build": profile.get("status", "not recorded" if record else "not started"),
        "verification": record.get("status", "not recorded"),
        "qualification": record.get("qualification", "not recorded"),
        "expectation_path": expectation_path,
        "expectation_link": _source_link(repo, scope, expectation_path, source_sha) if expectation_path else None,
        "specification": specification,
        "specification_link": _source_link(repo, scope, specification, source_sha) if specification else None,
        "planned_edits": planned_edits, "planned_reopens": planned_reopens,
        "note": note, "contract": expected,
        "measured": measured, "params": params or {}, "checks": checks or {},
        "reference": reference or {}, "folder": evidence_folder,
        "changes": rpc.get("parameters.change", {}).get("count", 0) if "direct_rpc" in profile else None,
        "statuses": {
            parameter_file: ("Parameter verification", parameter_status),
            "model-checks.json": ("Model-specific checks", checks_status),
            "reference-comparison.json": ("Independent STEP comparison", reference_status),
            "assembly-verification.json": ("Assembly verification", assembly_status),
            joint_file: ("Joint verification", joint_status),
            "drawing-artifacts.json": ("Drawing exports", drawing_status),
        },
    }


def _variant_details(scope, item):
    lines = [f"### {item['id']}", "",
             f"Build: **{item['build']}**. Verification: **{item['verification']}**. "
             f"Profile: **{item['mode']}**. Coverage: **{item['qualification']}**.", ""]
    if item["specification"]:
        lines += [f"[Verification specification]({item['specification_link']}): "
                  f"`{item['specification']}`.", ""]
    if item["expectation_path"]:
        lines += [f"Independent expectations: [`{item['expectation_path']}`]({item['expectation_link']}).", ""]
    if item["note"]:
        lines += [_cell(item["note"]), ""]
    contract = item["contract"]
    if contract or item["measured"] is not None:
        wanted = _geometry_summary(contract.get("bodies"))
        observed = _geometry_summary(item["measured"])
        lines += ["Nominal geometry (aggregate overview; individual body checks remain authoritative).", "",
                  "| Quantity | Expected | Observed |", "|---|---:|---:|"]
        for label, exp, obs in zip(("Bodies", "Closed bodies", "Volume (mm³)", "Bounds (mm)"),
                                   wanted, observed, strict=True):
            lines.append(f"| {label} | {exp} | {obs} |")
        if contract:
            lines += ["", f"Individual body limits: {contract['tolerance_mm']} mm; "
                      f"{contract['tolerance_mm3']} mm³.", ""]
    lines += ["", "| Verification evidence | Result |", "|---|---|"]
    nominal = ("passed" if contract and item["verification"] == "passed" else
               "not confirmed" if contract else "no contract")
    measurement_path = item["folder"] / "measurements.json" if item["folder"] is not None else None
    measurement_label = (f"[Nominal geometry]({measurement_path.relative_to(scope).as_posix()})"
                         if measurement_path is not None and measurement_path.is_file() else "Nominal geometry")
    lines.append(f"| {measurement_label} | {nominal} |")
    for filename, (title, status) in item["statuses"].items():
        path = item["folder"] / filename if item["folder"] is not None else None
        label = (f"[{title}]({path.relative_to(scope).as_posix()})"
                 if path is not None and path.is_file() else title)
        lines.append(f"| {label} | {_cell(status)} |")
    edits = item["params"].get("edits", [])
    reopens = sum(edit.get("after_persistence") == "passed" for edit in edits)
    if edits or item["params"].get("status"):
        lines += ["", f"Declared parameter sequence: {len(edits)} completed edits; edited reopens passed: {reopens}."]
    planned_edits, planned_reopens = item["planned_edits"], item["planned_reopens"]
    if planned_edits is not None:
        lines += ["", f"Declared edits: {len(edits)} completed / {planned_edits} planned."]
    if planned_reopens is not None:
        lines += [f"Edited assembly reopens: {reopens} passed / {planned_reopens} planned."]
    tests = item["checks"].get("tests", [])
    selected = item["record"].get("selected_model_tests")
    if isinstance(selected, list):
        passed = sum(test.get("status") == "passed" for test in tests)
        lines += ["", f"Model-specific tests: {passed} passed / {len(selected)} selected; "
                  f"{len(tests)} recorded."]
    if tests:
        lines += ["", f"Model-specific checks: {len(tests)} recorded tests, "
                  f"{sum(len(test.get('edits', [])) for test in tests)} recorded edits. "
                  "These can share transactions with the declared parameter sequence."]
    for test in tests:
        lines.append(f"- {_cell(test['name'])}: **{_cell(test.get('status', 'not recorded'))}**; "
                     f"{len(test.get('edits', []))} recorded edits.")
    lines += _parameter_change_details(item["params"], item["checks"])
    reference = item["reference"]
    comparisons = [reference.get("comparison")] + [p.get("comparison") for p in reference.get("pairs", [])]
    comparisons = [c for c in comparisons if isinstance(c, dict)]
    if comparisons:
        distance = [c["deviation"]["max_mm"] for c in comparisons if "max_mm" in c.get("deviation", {})]
        volume = [abs(c["difference"]["volume_mm3"]) for c in comparisons
                  if "volume_mm3" in c.get("difference", {})]
        limits = contract.get("reference_step", {})
        lines += ["", "Recorded STEP comparison results (available comparisons only):",
                  f"- Maximum sampled distance: {max(distance) if distance else '—'} mm; "
                  f"limit {limits.get('tolerance_mm', '—')} mm.",
                  f"- Maximum absolute volume difference: {max(volume) if volume else '—'} mm³; "
                  f"limit {limits.get('volume_tolerance_mm3', '—')} mm³."]
    failure = item["record"].get("error")
    if failure:
        lines += ["", f"Failure: {_cell(item['record'].get('failure_stage', 'unknown'))} — "
                  f"{_cell(failure.get('type', ''))}: {_cell(failure.get('message', ''))}"]
    phases = item["profile"].get("phases", {})
    rpc = item["profile"].get("direct_rpc", {})
    if phases:
        lines += ["", "| CAD phase | Calls | Failed | Total (s) |", "|---|---:|---:|---:|"]
        for name, phase in sorted(phases.items(), key=lambda p: -p[1]["elapsed_seconds"]):
            lines.append(f"| {name} | {phase['count']} | {phase['failures']} | "
                         f"{_seconds(phase['elapsed_seconds'])} |")
    if rpc:
        lines += ["", "Direct RPC timings cover catalog-issued SolidCraft calls only. "
                  "Individual commands inside model generation (execute_model) are not measured here.", "",
                  "| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |",
                  "|---|---:|---:|---:|"]
        for name, operation in sorted(rpc.items(), key=lambda p: -p[1]["elapsed_seconds"])[:5]:
            count, elapsed = operation["count"], operation["elapsed_seconds"]
            lines.append(f"| {name} | {count} | {_seconds(elapsed)} | "
                         f"{_seconds(elapsed / count if count else None)} |")
    return lines + [""]


def _parameter_change_details(params, checks):
    """Render returned parameter-change commands, without duplicating shared edits."""
    rows = []
    for edit in params.get("edits", []):
        if "requested_changes" in edit and "change" in edit:
            rows.append(("Declared sequence", edit["requested_changes"], edit["change"],
                         edit.get("change_elapsed_seconds")))
    for test in checks.get("tests", []):
        for edit in test.get("edits", []):
            if "parameter_evidence" in edit or "native_response" not in edit:
                continue
            if "parameter" in edit and "value" in edit:
                requested = {edit["parameter"]: edit["value"]}
            elif "changes" in edit:
                requested = edit["changes"]
            else:
                # A configuration transition is not a parameters.change call.
                continue
            rows.append((test["name"], requested, edit["native_response"],
                         edit.get("change_elapsed_seconds")))
    if not rows:
        return []
    lines = ["", "Returned parameter-change commands (elapsed command time, not total verification).",
             "Feature counts are reported by SolidCraft; zero does not prove that geometry was unchanged.",
             "", "| Sequence or test | Requested values | Seconds | Recomputed | Restored |",
             "|---|---|---:|---:|---:|"]
    for source, values, response, elapsed in rows:
        requested = ", ".join(f"{name}={value}" for name, value in values.items())
        lines.append(f"| {_cell(source)} | {_cell(requested)} | {_seconds(elapsed)} | "
                     f"{response.get('recomputed', '—')} | {response.get('restored', '—')} |")
    return lines


def render_report(repo: Path, scope: Path, plan: dict, host: dict | None = None) -> str:
    """Summarize the current attempt; never promote it into historical evidence."""
    host = host or {}
    performance = _read(scope / "performance.json") or {}
    identity_matches = not performance or performance.get("source_sha") == plan.get("source_sha")
    profiles = {row["id"]: row for row in performance.get("models", [])} if identity_matches else {}
    lines = ["# CAD build verification report", "",
             f"Recorded: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
             f"Source: `{plan.get('source_ref', 'unknown')}` / `{plan.get('source_sha', 'unknown')}`",
             f"CBPF: `{plan.get('forge', {}).get('version', 'unknown')}` "
             f"({plan.get('forge', {}).get('snapshot', 'unknown')})",
             f"SolidCraft: {plan.get('solidcraft', {}).get('version', 'unknown')}",
             f"Build result: **{host.get('status', 'not started')}**",
             f"Total build pipeline: {_seconds(host.get('elapsed_seconds'))} s",
             f"CAD build and verification: {_seconds(performance.get('elapsed_seconds') if identity_matches else None)} s", ""]
    run = os.environ.get("GITHUB_RUN_ID")
    if run:
        lines += [f"GitHub Actions run {run}, attempt {os.environ.get('GITHUB_RUN_ATTEMPT', 'unknown')}.", ""]
    if not identity_matches:
        lines += ["**Evidence identity mismatch.** Model evidence and performance results are not used.", ""]
    if host.get("failure"):
        lines += [f"Pipeline failure: {_cell(host['failure']['stage'])} "
                  f"({_cell(host['failure']['type'])}).", ""]
    lines += ["This report covers only the selected variants in this attempt. "
              "A previous run or an unselected model is not current qualification. "
              "Phase and RPC durations are inclusive and can overlap.", ""]
    items = [_variant(scope, repo, row, profiles.get(row["id"], {}),
                      source_sha=plan.get("source_sha"), use_evidence=identity_matches)
             for row in plan.get("models", [])]
    if not items:
        lines += ["No CAD models selected.", ""]
        return "\n".join(lines)
    lines += ["## Results by model variant", "",
              "| Variant | Profile | Build | Verification | Coverage | Recorded parameter-change calls | Seconds |",
              "|---|---|---|---|---|---:|---:|"]
    for item in items:
        lines.append(f"| {item['id']} | {item['mode']} | {item['build']} | {item['verification']} | "
                     f"{item['qualification']} | {item['changes'] if item['changes'] is not None else '—'} | "
                     f"{_seconds(item['profile'].get('elapsed_seconds'))} |")
    lines += [""]
    for item in items:
        lines += _variant_details(scope, item)
    return "\n".join(lines) + "\n"


def write_report(repo: Path, scope: Path, plan: dict, host: dict | None = None) -> Path:
    scope.mkdir(parents=True, exist_ok=True)
    target = scope / REPORT
    target.write_text(render_report(repo, scope, plan, host), encoding="utf-8")
    return target
