"""Verify the independently derived closed-solid envelope and edit volumes."""

from __future__ import annotations

from math import isclose
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe

BASE_VOLUME = 56659.442713226425
STATES = (
    ("foot_thickness_mm", 7, 59649.390633176015),
    ("wall_thickness_mm", 6, 57498.123141206),
    ("support_depth_mm", 38, 61224.04650148716),
    ("rail_bolt_diameter_mm", 9, 56590.46904651685),
    ("length_mm", 80, 61687.78008191088),
    ("mft_screw_y_mm", 24, 56659.442713226425),
    ("screwdriver_clearance_diameter_mm", 15, 55589.48442329136),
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
