"""Verify the independently derived closed-solid envelope and edit volumes."""

from __future__ import annotations

from math import isclose
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe

BASE_VOLUME = 60914.1220241343
STATES = (
    ("foot_thickness_mm", 7, 64058.00798410842),
    ("wall_thickness_mm", 6, 61752.80245211366),
    ("support_depth_mm", 38, 65478.72581239481),
    ("rail_bolt_diameter_mm", 9, 60845.14835742472),
    ("length_mm", 80, 66130.4946180118),
    ("mft_screw_y_mm", 24, 60914.1220241343),
    ("screwdriver_clearance_diameter_mm", 15, 60321.745931367266),
)


def test_independent_edits(model: NativeModelProbe):
    """Edit one dimension at a time and restore the original state."""
    p = {name: row["value"] for name, row in model.contract["parameters"].items()}
    edits = []
    expected = []
    for name, value, volume in STATES:
        edits.extend(((name, value), (name, p[name])))
        expected.extend((volume, BASE_VOLUME))
    current = dict(p)
    for (name, value), volume, body in zip(
        edits, expected, model.edit_sequence(tuple(edits)), strict=True,
    ):
        current[name] = value
        assert isclose(body.volume, volume, rel_tol=0,
                       abs_tol=model.contract["tolerance_mm3"])
        for actual, wanted in (
            (body.minimum, (0, -18, 0)),
            (body.maximum, (current["length_mm"], current["support_depth_mm"],
                            27 + current["foot_thickness_mm"])),
        ):
            assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                       for a, b in zip(actual, wanted, strict=True))
        body.require_presentation(model.contract["presentation"])
