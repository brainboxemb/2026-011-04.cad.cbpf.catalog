"""Installed geometry and stored exploded view of the fixed reference assembly."""
from __future__ import annotations

from dataclasses import asdict
from math import isclose
from typing import TYPE_CHECKING

from cad_model_build.assembly_verification import observe_assembly
from cad_model_build.snapshot_batch import query

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_installed_geometry_and_exploded_view(model: NativeModelProbe) -> None:
    """Inspect the independently reopened nominal assembly and its stored view."""
    state = model.nominal()
    measured = [part.body for part in state.parts.values()]
    report = observe_assembly(model.backend, measured, model.contract["assembly"],
                              tolerance_mm=model.contract["tolerance_mm"],
                              tolerance_mm3=model.contract["tolerance_mm3"])
    assert report["placement_labels"] == model.labels
    checks = state.part("Base").observations
    checks.append({
        "kind": "installed_geometry",
        "placements": len(report["placement_labels"]),
        "interference": report["interference"],
    })
    _check_exploded(model, report, checks)


def _check_exploded(model: NativeModelProbe, report: dict, checks: list) -> None:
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
    checks.append({"kind": "stored_exploded_view",
                                    "name": view["name"], "moves": len(moves),
                                    "physical_transforms_unchanged": True})
