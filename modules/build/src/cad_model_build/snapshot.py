"""Adapter for the independently rebuilt Forge engine.

Native identifiers are observed during execution, not assumed replayable.
"""
from __future__ import annotations

import json
import runpy
from collections import Counter
from dataclasses import asdict
from pathlib import Path

from .measurements import verify_measurements
from .verification_paths import load_expectations, verification_path
from .drawing_artifacts import export_declared_drawings
from .model_probe import SharedAssemblyEditChecks, select_model_tests, verify_model_checks
from .assembly_verification import observe_assembly
from .performance import phase
from .parameter_verification import verify_current_parameters, verify_saved_parameters
from .snapshot_batch import SnapshotBatch, reset_document
from .reference_verification import verify_saved_reference
from .joint_verification import verify_current_joint, verify_saved_joint


def execute_model(*, source: Path, saved: Path, commands: Path,
                  batch: SnapshotBatch, verification: str = "full",
                  model_tests: dict | None = None, preview=None) -> None:
    """Compile and execute once; persist per-document neutral and wire evidence."""
    if verification not in ("baseline", "focused", "regression", "full"):
        raise ValueError("invalid native verification mode")
    scope_path = commands.with_name("verification-scope.json")
    scope = {"profile": verification, "status": "not_started",
             "qualification": "pending" if verification == "full" else "deferred"}
    _write(scope_path, scope)
    stage = "session"
    try:
        engine, backend = batch.session("build")
        trace_start = len(backend.trace)
        try:
            stage = "document_reset"
            with phase("build_document_reset"):
                document_id = reset_document(engine, backend)
            batch.models.append({"source": str(source), "document_id": document_id})
            authored_start = len(backend.trace)
            stage = "load_model"
            with phase("load_model"):
                model = engine.load_file_model(source)
                _write(commands.with_name("ir.json"), model.to_dict())
            stage = "execute_model"
            with phase("execute_model"):
                session = backend._require_session()
                call = session.call
                def observed_call(name, arguments):
                    if name != "execute" or arguments.get("command") not in (
                            "solid.pattern.rectangular", "sheet.flange"):
                        return call(name, arguments)
                    def observe():
                        return {
                            "measure": backend._payload(call("execute", {
                                "command": "inspect.measure", "params": {}})),
                            "components": backend._payload(call("execute", {
                                "command": "component.list", "params": {}})),
                            "history": backend._payload(call("execute", {
                                "command": "model.body_features", "params": {}})),
                        }
                    before = observe()
                    reply = call(name, arguments)
                    after = observe()
                    payload = backend._payload(reply)
                    print("ASSEMBLY EFFECT " + json.dumps({
                        "source": str(source), "command": arguments,
                        "response": payload, "before": before, "after": after,
                    }, default=str), flush=True)
                    return reply
                session.call = observed_call
                try:
                    result = engine.execute(model)
                    if result.simulated:
                        raise RuntimeError("Native model execution must not be simulated")
                except Exception:
                    for exchange in backend.trace[authored_start:]:
                        request = exchange.get("request", {})
                        if request.get("method") == "tools/call" and request.get("params", {}).get("name") == "execute":
                            print("ASSEMBLY REPLAY " + json.dumps({
                                "source": str(source),
                                "command": request["params"]["arguments"],
                            }, default=str), flush=True)
                    raise
                finally:
                    session.call = call
            if getattr(model, "drawings", ()):
                stage = "drawing_artifacts"
                with phase("drawing_artifacts"):
                    export_declared_drawings(engine, model, saved.parent)
            stage = "measure_save"
            with phase("measure_save"):
                measurements = engine.measure()
                engine.save(saved)
        finally:
            _write(commands.with_name("session.json"), list(backend.trace[trace_start:]))
        stage = "measurements"
        measured = [asdict(body) for body in measurements]
        _write(commands.with_name("measurements.json"), measured)
        print(f"Measured {len(measured)} bodies: {source.name} (measurements.json)", flush=True)
        if preview is not None:
            # TEST exports the nominal document, never a later edited state.
            _write(commands, _command_record(backend, authored_start))
            stage = "preview_export"
            preview()
        stage = "verification"
        observed = _verify_model(source, saved, commands, batch, backend, measured,
                                 authored_start, verification, model_tests, scope)
        if preview is None:
            _write(commands, {
                "format": "forge-dev-observed-native-commands",
                "replayable": False,
                "commands": observed,
            })
    except Exception as exc:
        scope["status"] = "failed"
        scope["failure_stage"] = stage
        scope["error"] = {"type": type(exc).__name__, "message": str(exc)}
        raise
    else:
        scope["status"] = "passed"
        if scope["qualification"] == "pending":
            scope["qualification"] = "performed"
    finally:
        _write(scope_path, scope)


def _verify_model(source, saved, commands, batch, backend, measured,
                  authored_start, verification, model_tests, scope):
    """Check the nominal and saved design using the selected verification mode."""
    expectation = verification_path(source, ".expected.yml")
    test_path = verification_path(source, ".verify.py")
    contract = load_expectations(expectation) if expectation.is_file() else None
    has_model_checks = test_path.is_file()
    full_geometry = verification in ("full", "regression")
    run_model_checks = verification == "focused" or (full_geometry and has_model_checks)
    if (run_model_checks or has_model_checks) and contract is None:
        raise RuntimeError("Model verification needs a model contract")
    if model_tests is not None and not has_model_checks:
        raise RuntimeError("Explicit model tests require model.verify.py")
    if contract is not None:
        if contract.get("model_checks", False) and not has_model_checks:
            raise RuntimeError("Model contract requires its model-owned Python tests")
        if model_tests is not None and "assembly" in contract:
            raise RuntimeError("Explicit model test groups currently support single-body models only")

    # Resolve the selected functions once, before running any verification.
    # Baseline does not import the test file or start a verification session.
    tests = []
    namespace = {}
    selection = "not_requested"
    if run_model_checks:
        if not has_model_checks or "parameters" not in contract:
            raise RuntimeError("Focused verification needs model.verify.py and native parameters")
        namespace = runpy.run_path(str(test_path))
        tests = select_model_tests(namespace, regression=verification == "regression",
                                   model_tests=model_tests)
        selection = ("all" if model_tests is None else
                     "regression" if verification == "regression" else "model")

    shared = full_geometry and "assembly" in (contract or {}) and "REUSE_ASSEMBLY_EDITS" in namespace
    scope.update({
        "model_contract": contract is not None,
        "model_checks": run_model_checks,
        "model_test_selection": selection,
        "selected_model_tests": [name for name, _ in tests],
        "model_checks_execution": ("shared-assembly-edits" if shared else
                                   "independent" if run_model_checks else "not_requested"),
        "qualification": "pending" if verification == "full" and contract is not None else
                         "no-contract" if verification == "full" else "deferred",
        "status": "pending",
    })
    _write(commands.with_name("verification-scope.json"), scope)
    print(f"Verification: {verification}; model tests: {selection}", flush=True)
    if tests:
        print("Selected model tests: " + ", ".join(scope["selected_model_tests"]), flush=True)
    shared_checks = None
    if contract is not None:
        verify_measurements(measured, contract)
        print(f"Native geometry verified: {expectation}", flush=True)
        if "joint_motion" in contract:
            with phase("joint_baseline"):
                joint_baseline = verify_current_joint(backend, measured, contract)
                _write(commands.with_name("joint-baseline.json"), joint_baseline)
            if full_geometry:
                with phase("joint_motion"):
                    verify_saved_joint(saved=saved, batch=batch, contract=contract,
                                       baseline=joint_baseline,
                                       evidence=commands.with_name("joint-verification.json"))
        assembly_before = None
        if "assembly" in contract:
            assembly_before = observe_assembly(
                backend, measured, contract["assembly"],
                tolerance_mm=contract["tolerance_mm"],
                tolerance_mm3=contract["tolerance_mm3"],
            )
            _write(commands.with_name("assembly-verification.json"), assembly_before)
            if "parameters" not in contract:
                raise RuntimeError("Assembly contract requires explicit parameters (empty for fixed models)")
        if "parameters" in contract:
            if full_geometry:
                if shared:
                    if not assembly_before or not assembly_before.get("placement_labels"):
                        raise RuntimeError("Shared assembly checks need labelled native placements")
                    shared_checks = SharedAssemblyEditChecks(
                        tests, namespace["REUSE_ASSEMBLY_EDITS"], contract,
                        assembly_before["placement_labels"], commands.with_name("model-checks.json"),
                        verification=verification)
                extra = {"on_assembly_edit": shared_checks.observe} if shared_checks else {}
                try:
                    with phase("parameter_verification"):
                        verify_saved_parameters(saved=saved, batch=batch, contract=contract,
                                                evidence=commands.with_name("parameter-verification.json"),
                                                assembly_before=assembly_before, **extra)
                    if shared_checks:
                        shared_checks.finish()
                finally:
                    if shared_checks:
                        shared_checks.write()
            else:
                with phase("baseline_parameter_verification"):
                    _write(commands.with_name("parameter-baseline.json"),
                           verify_current_parameters(backend, measured, contract))
        if run_model_checks and shared_checks is None:
            with phase("focused_model_checks"):
                verify_model_checks(saved=saved, batch=batch, contract=contract,
                                    assembly_before=assembly_before,
                                    evidence=commands.with_name("model-checks.json"),
                                    tests=tests, test_selection=selection,
                                    verification=verification)
        if full_geometry and "reference_step" in contract:
            with phase("reference_verification"):
                verify_saved_reference(saved=saved, source=source, batch=batch,
                                       contract=contract["reference_step"],
                                       evidence=commands.with_name("reference-comparison.json"))
    evidence = list(backend.trace[authored_start:])
    observed = [
        entry["request"]["params"]["arguments"]
        for entry in evidence
        if entry.get("request", {}).get("method") == "tools/call"
        and entry["request"]["params"].get("name") == "execute"
    ]
    if contract is not None and "native_commands" in contract:
        counts = Counter(entry["command"] for entry in observed)
        for name, count in contract["native_commands"].items():
            if counts[name] != count:
                raise RuntimeError(f"Expected {count} native {name}, got {counts[name]}")
        print(f"Native command counts verified: {len(contract['native_commands'])} assertions", flush=True)
    return observed


def _command_record(backend, authored_start):
    """Record the generated commands before any TEST verification can fail."""
    return {
        "format": "forge-dev-observed-native-commands",
        "replayable": False,
        "commands": [
            entry["request"]["params"]["arguments"]
            for entry in backend.trace[authored_start:]
            if entry.get("request", {}).get("method") == "tools/call"
            and entry["request"]["params"].get("name") == "execute"
        ],
    }


def _write(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, default=str) + "\n", encoding="utf-8")
