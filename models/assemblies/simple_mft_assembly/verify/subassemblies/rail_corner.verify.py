"""Verify the linked corner installation and independent source differences."""
from __future__ import annotations

from typing import TYPE_CHECKING
from dataclasses import asdict

from models.assemblies.simple_mft_assembly.verify.subassemblies.corner_rail_profiles import RAIL_PLACEMENTS, length_stations, verify_corner_rail
from hashlib import sha256
from math import isclose, pi
from pathlib import Path
from tempfile import TemporaryDirectory

from cad_model_build.model_probe import AssemblyState
from cad_model_build.reference_verification import reference_bytes, verify_comparison
from cad_model_build.snapshot_batch import query, reset_document

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe

CROSS_SECTION_MM2 = 55 * 1.25 + pi * (2.5**2 - 1.25**2)
REPEAT_AREA_MM2 = (2 * pi * 6.25**2 + 3.6 * 6.4 + pi * 3.2**2
                   + 6.6 * 8.4 + pi * 4.2**2)
REFERENCE = {
    "file": "reference/subassemblies/rail_corner/production-reference.step",
    "git_blob": "c4fb39ba3440a55e04aa8b9548ef52bd835ca01e",
    "tolerance_mm": 0.05, "volume_tolerance_mm3": 0.05, "spacing_mm": 0.25,
}


def test_rail_length_and_fit(model: NativeModelProbe) -> None:
    """Verify linked rail length, fit, suppression and selected edited reopen."""
    # The 145 mm arm requires both linked rails to be at least 145 mm.
    # The rail owner's standalone tests retain the short-stock suppression case.
    identity = switch_state(model, True)
    lengths = (145, 175, 150)
    for length, state in zip(
        lengths, model.edit_sequence(tuple(("rail_length_mm", n) for n in lengths)),
        strict=True,
    ):
        x_rail, y_rail = state.part("X rail"), state.part("Y rail")
        assert x_rail.component == y_rail.component
        area, stations, present = openings(length)
        volume = CROSS_SECTION_MM2 * length - area * 1.25
        for rail, axis in ((x_rail, 0), (y_rail, 1)):
            near(rail.size[axis], length)
            near(rail.maximum[2], 0)
            near(rail.minimum[2], -27)
            near(rail.volume, volume, 0.05)
            rail.require_bores([
                {"axis": "z", "point_mm": [x, y, 0], "radius_mm": radius}
                for x, y, radius in stations
            ])
        bracket, insert = state.part("Corner bracket"), state.part("Corner insert")
        near(bracket.maximum[2], 0)
        near(bracket.minimum[2], -33)
        near(bracket.volume, 106440.77072947191, 0.05)
        near(insert.minimum[2], -26.8)
        near(insert.volume, 6544.030830062914, 0.05)
        bracket.require_bores([
            {"axis": axis, "point_mm": point, "radius_mm": 4.25}
            for p in (12.5, 62.5)
            for axis, point in (("x", [0, p, 19.5]), ("y", [p, 0, 19.5]))
        ])
        switch_state(model, present, identity)
        _check_placements(state, model.contract, length)
        _check_clearance(model)
        model.edits[-1]["checks"].append({"kind": "linked_length_driven_rail",
                                        "length_mm": length, "axes": len(stations)})
        if length == 145:
            before = sorted((b.minimum, b.maximum, b.volume_mm3)
                            for b in model.engine.measure())
            with TemporaryDirectory(prefix="corner-reopen-", dir=model.saved.parent) as tmp:
                path = Path(tmp) / "edited.sc"
                model.engine.save(path)
                reset_document(model.engine, model.backend)
                query(model.backend, "doc.open", {"path": str(path.resolve())})
                after = sorted((b.minimum, b.maximum, b.volume_mm3)
                               for b in model.engine.measure())
                assert len(after) == len(before) == 4
                for a, b in zip(after, before, strict=True):
                    for av, bv in zip((*a[0], *a[1], a[2]), (*b[0], *b[1], b[2]), strict=True):
                        near(av, bv, 0.0001)
                switch_state(model, True, identity)
                reopened = AssemblyState(
                    [asdict(b) for b in model.engine.measure()],
                    query(model.backend, "assembly.mass_properties", {"every_placement": True}),
                    model.labels, model.backend, model.contract["tolerance_mm"],
                )
                for part in reopened.parts.values():
                    part.observations = model.edits[-1]["checks"]
                _check_placements(reopened, model.contract, length)
                _check_clearance(model)
                model.edits[-1]["checks"].append({"kind": "linked_145mm_reopen"})
    _check_original_assembly_reference(model)


def _check_placements(state, contract, length):
    """Check all four independent frames and envelopes after each edit."""
    tolerance = contract["tolerance_mm"]
    for expected in contract["assembly"]["placements"]:
        label = expected["label"]
        part = state.part(label)
        maximum = list(expected["maximum"])
        if label == "X rail":
            maximum[0] = length
        elif label == "Y rail":
            maximum[1] = length
        for actual, wanted in (
            (part.minimum, expected["minimum"]),
            (part.maximum, maximum),
            (part.origin, expected["frame"]["origin"]),
        ):
            for measured, value in zip(actual, wanted, strict=True):
                near(measured, value, tolerance)
        for axis in ("x", "y", "z"):
            for actual, wanted in zip(part.placement["frame"][axis],
                                      expected["frame"][axis], strict=True):
                near(actual, wanted, 1e-8)
        part.observations.append({
            "kind": "edited_placement", "label": label,
            "frame": part.placement["frame"],
            "minimum": part.minimum, "maximum": part.maximum,
        })


def _check_clearance(model):
    """Require a complete native interference observation, including reopen."""
    result = query(model.backend, "inspect.interference", {"budget_s": 120})
    assert result["checked"] == len(model.contract["assembly"]["placements"])
    assert not result["unchecked"] and not result["budget_exceeded"]
    assert not result.get("truncated", False) and not result["interferences"]
    model.edits[-1]["checks"].append({"kind": "edited_interference", "result": result})



def near(actual, expected, tolerance=0.0001):
    """Assert an independently derived numerical relationship."""
    assert isclose(actual, expected, abs_tol=tolerance, rel_tol=0), (actual, expected)


def openings(length):
    """Enumerate complete opening area and local cylindrical stations."""
    rounds, longitudinal, transverse = length_stations(length)
    area = (len(rounds) * pi * 6.25**2
            + len(longitudinal) * (3.6 * 6.4 + pi * 3.2**2)
            + len(transverse) * (6.6 * 8.4 + pi * 4.2**2))
    stations = ([(0, y, 6.25) for y in rounds]
                + [(0, y + dy, 3.2) for y in longitudinal for dy in (-1.8, 1.8)]
                + [(x, y, 4.2) for y in transverse for x in (-3.3, 3.3)])
    return area, stations, bool(transverse)


def switch_state(model, present, identity=None):
    """Verify suppression and stable native feature identity."""
    table = query(model.backend, "config.table", {})
    (switch,) = [row["target"]["suppress"] for row in table["targets"]
                 if "suppress" in row["target"]]
    if identity is not None:
        assert switch == identity
    feature = query(model.backend, "timeline.inspect", {"feature": switch})
    assert feature["error"] is None and feature["suppressed"] == (not present)
    return switch


def _check_original_assembly_reference(model: NativeModelProbe) -> None:
    """Verify unchanged reference geometry and approved differences."""
    # Original SCPF assembly has no lower gusset screwdriver clearance
    # (catalog #28 is the intentional subsequent design change).
    # Both rails now contain two additional source-intended complete openings.
    # The insert still strictly matches the immutable old world-space STEP.
    candidates = model.engine.measure()
    assert len(candidates) == 4 and all(body.closed for body in candidates)
    source = Path(__file__).resolve().parents[2] / "cbpf" / "subassemblies" / "rail_corner.py"
    data = reference_bytes(source, REFERENCE)
    with TemporaryDirectory(prefix="mft-corner-reference-", dir=model.saved.parent) as tmp:
        target = Path(tmp) / "production-reference.step"
        target.write_bytes(data)
        imported = query(model.backend, "file.insert_step", {
            "path": str(target.resolve()), "name": "OriginalMFTCorner", "link": False,
        })
        assert imported["content_sha256"] == sha256(data).hexdigest()
        bodies = model.engine.measure()
        assert len(bodies) == 8
        remaining = [body for body in bodies if body.name not in {b.name for b in candidates}]
        used_rails = set()
        for candidate in candidates:
            if isclose(candidate.volume_mm3, 106440.77072947191, abs_tol=0.05, rel_tol=0):
                (reference,) = [b for b in remaining if isclose(
                    b.volume_mm3, 50452.76362585045, abs_tol=0.05, rel_tol=0)]
            else:
                (reference,) = [b for b in remaining if all(
                    isclose(a, e, abs_tol=0.0001, rel_tol=0)
                    for key in ("minimum", "maximum")
                    for a, e in zip(getattr(candidate, key), getattr(b, key), strict=True)
                )]
            remaining.remove(reference)
            assert reference.closed
            rail = verify_corner_rail(model.backend, candidate, reference, used_rails,
                                      length_driven=True)
            if rail is not None:
                model.edits[-1]["checks"].append(rail)
                continue
            comparison = query(model.backend, "inspect.compare", {
                "a": candidate.name, "b": reference.name,
                "tolerance": 0.05, "spacing": 0.25,
                "measure_regions": False,
            })
            if isclose(candidate.volume_mm3, 106440.77072947191, abs_tol=0.05, rel_tol=0):
                # Change 0249 intentionally changes the corner envelope and
                # anchors its open ribs to the measured insert.
                near(reference.volume_mm3, 50452.76362585045, 0.05)
                near(candidate.volume_mm3 - reference.volume_mm3, 55988.00710362146, 0.05)
                assert comparison["identical"] is False
                kind = "m8_corner_delta"
            else:
                verify_comparison(comparison, REFERENCE)
                kind = "original_unchanged_assembly_body"
            model.edits[-1]["checks"].append({"kind": kind, "comparison": comparison})
            print(f"MFT corner {kind}: {comparison}", flush=True)

        assert used_rails == set(RAIL_PLACEMENTS)
        assert not remaining


