"""Installed geometry, length edits and stored exploded presentation."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING

from cad_model_build.assembly_verification import observe_assembly
from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_installed_length_and_exploded_view(model: NativeModelProbe) -> None:
    """Edit the assembly, verify physical overlaps and reopen the saved view."""
    for length, state in zip((68, 64), model.edit_sequence((
        ("pcb_length_mm", 68), ("pcb_length_mm", 64),
    )), strict=True):
        measured = [part.body for part in state.parts.values()]
        report = _observe(model, measured, length)
        _check_exploded(model, report)
        if length == 68:
            with TemporaryDirectory(prefix="busprint-assembly-", dir=model.saved.parent) as tmp:
                path = Path(tmp) / "edited.sc"
                model.engine.save(path)
                reset_document(model.engine, model.backend)
                query(model.backend, "doc.open", {"path": str(path.resolve())})
                reopened = _observe(model, [asdict(b) for b in model.engine.measure()], length)
                assert reopened["placement_labels"] == report["placement_labels"]
                _check_exploded(model, reopened)
                model.edits[-1]["checks"].append({
                    "kind": "edited_reopen", "pcb_length_mm": length,
                    "placements": len(reopened["placement_labels"]),
                })


def _observe(model: NativeModelProbe, measured: list, length: float) -> dict:
    contract = deepcopy(model.contract["assembly"])
    delta = (length - 64) / 2
    # Independently adjust the nominal reference contract. PCB and wood
    # lengths change; clamps and fasteners translate; RJ45 stations remain fixed.
    for p in contract["placements"]:
        name = p["label"]
        if name in ("Base", "PCB reference", "Wood reference"):
            p["minimum"][0] -= delta
            p["maximum"][0] += delta
            area = {"Base": 25 * 2, "PCB reference": 25 * 1.65,
                    "Wood reference": 55 * 12}[name]
            p["volume_mm3"] += 2 * delta * area
        elif "RJ45 reference" not in name:
            shift = -delta if name.startswith("Left") else delta
            p["frame"]["origin"][0] += shift
            p["minimum"][0] += shift
            p["maximum"][0] += shift
    # The original reference overlaps retain their nominal volumes.
    report = observe_assembly(model.backend, measured, contract,
                              tolerance_mm=model.contract["tolerance_mm"],
                              tolerance_mm3=model.contract["tolerance_mm3"])
    model.edits[-1]["checks"].append({
        "kind": "installed_geometry", "pcb_length_mm": length,
        "placements": len(report["placement_labels"]),
        "interference": report["interference"],
    })
    return report


def _check_exploded(model: NativeModelProbe, report: dict) -> None:
    backend = model.backend
    views = query(backend, "explode.list", {})["views"]
    (view,) = views
    assert view["name"] == "Exploded"
    # Resolve exact physical occurrence identities from the verified labels.
    by_path = {tuple(row["path"]): row for row in report["mass"]["occurrences"]
               if row["bodies"]}
    moves, expected = {}, {}
    for label, identity in report["placement_labels"].items():
        row = by_path[tuple(identity["path"])]
        offset = (0 if label == "Wood reference" else
                  12.5 if label == "Base" else
                  37.5 if "reference" in label else
                  62.5 if label.endswith("clamp") else
                  100 if label.endswith("washer") else 150)
        if offset:
            moves[row["occurrence"]] = [0, 0, offset]
        (body,) = row["bodies"]
        expected[body["name"]] = offset
    assert dict((identity, vector) for identity, vector in view["moves"]) == moves

    def transforms(tree):
        return {row["id"]: row["transform"] for part in tree["components"]
                for row in part.get("occurrences", [])}

    physical = transforms(report["components"])
    before = {body["name"]: body for body in report["body_geometry"]}
    try:
        query(backend, "explode.show", {"view": view["id"]})
        assert transforms(query(backend, "component.list", {})) == physical
        displayed = {body.name: body for body in model.engine.measure()}
        assert displayed.keys() == before.keys()
        tolerance = model.contract["tolerance_mm"]
        for name, body in displayed.items():
            for actual, nominal in ((body.minimum, before[name]["minimum"]),
                                    (body.maximum, before[name]["maximum"])):
                wanted = [nominal[0], nominal[1], nominal[2] + expected[name]]
                assert all(isclose(a, e, rel_tol=0, abs_tol=tolerance)
                           for a, e in zip(actual, wanted, strict=True))
    finally:
        query(backend, "explode.show", {"view": None})
    assert transforms(query(backend, "component.list", {})) == physical
    restored = {body.name: asdict(body) for body in model.engine.measure()}
    assert restored.keys() == before.keys()
    for name in before:
        for key in ("minimum", "maximum"):
            assert all(isclose(a, e, rel_tol=0, abs_tol=model.contract["tolerance_mm"])
                       for a, e in zip(restored[name][key], before[name][key], strict=True))
    model.edits[-1]["checks"].append({"kind": "stored_exploded_view",
                                    "name": view["name"], "moves": len(moves),
                                    "physical_transforms_unchanged": True})
