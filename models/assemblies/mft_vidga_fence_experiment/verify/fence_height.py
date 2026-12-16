"""Independent changed-state checks for the experimental VIDGA assemblies."""
from __future__ import annotations

from math import isclose
from typing import TYPE_CHECKING

from cad_model_build.snapshot_batch import query
from models.components.simple_mft.verify.worktop_geometry import NOMINAL, check_board

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def verify_fence_height(model: NativeModelProbe) -> None:
    """Check all physical placements after increasing and restoring the board."""
    nominal = model.contract["parameters"]["worktop_thickness_mm"]["value"]
    tolerance = model.contract["tolerance_mm"]
    volume_tolerance = model.contract["tolerance_mm3"]
    placements = model.contract["assembly"]["placements"]
    for thickness, state in zip(
        (22, nominal),
        model.edit_sequence((("worktop_thickness_mm", 22),
                             ("worktop_thickness_mm", nominal))),
        strict=True,
    ):
        delta = thickness - nominal
        brackets = []
        for expected in placements:
            label = expected["label"]
            part = state.part(label)
            minimum = list(expected["minimum"])
            maximum = list(expected["maximum"])
            origin = list(expected["frame"]["origin"])
            volume = expected["volume_mm3"]
            if label == "VIDGA rail" or label.startswith(("VIDGA sliding nut ", "VIDGA screw ", "Seat strip ")):
                minimum[2] += delta
                maximum[2] += delta
                origin[2] += delta
            elif label.startswith("Bottom bracket "):
                maximum[2] += delta
                # The full spine and both gussets follow the top datum.
                volume += (60 * 12 + 2 * 8 * 10 / 2) * delta
                part.require_bores([
                    {"axis": "z", "point_mm": [0, -7.5, 0], "radius_mm": 2.25},
                    {"axis": "z", "point_mm": [0, -7.5, 0], "radius_mm": 4},
                    {"axis": "y", "point_mm": [0, 0, -13.5], "radius_mm": 4.25},
                ])
                brackets.append(part.component)
            elif label == "Worktop":
                maximum[2] += delta
                check_board(part, {**NOMINAL, "thickness_mm": thickness})
                volume = None
            elif label == "Right extension":
                maximum[2] += delta
                volume = 195 * 555 * thickness
            for actual, wanted in ((part.minimum, minimum), (part.maximum, maximum),
                                   (part.origin, origin)):
                assert all(isclose(a, e, abs_tol=tolerance, rel_tol=0)
                           for a, e in zip(actual, wanted, strict=True)), label
            for axis in ("x", "y", "z"):
                assert all(isclose(a, e, abs_tol=1e-8, rel_tol=0)
                           for a, e in zip(part.placement["frame"][axis],
                                           expected["frame"][axis], strict=True)), label
            if volume is not None:
                assert isclose(part.volume, volume, abs_tol=volume_tolerance,
                               rel_tol=0), (label, part.volume, volume)
        assert len(brackets) == 3 and len(set(brackets)) == 1
        clearance = query(model.backend, "inspect.interference", {"budget_s": 120})
        assert clearance["checked"] == len(placements)
        assert not clearance["unchecked"] and not clearance["budget_exceeded"]
        assert not clearance.get("truncated", False) and not clearance["interferences"]
        model.edits[-1]["checks"].append({
            "kind": "edited_fence_assembly",
            "worktop_thickness_mm": thickness,
            "body_count": len(placements),
            "linked_brackets": 3,
            "interference": clearance,
        })
