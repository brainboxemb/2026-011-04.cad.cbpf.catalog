"""Independently verify the thickness-driven bracket section and fastener cuts."""
from __future__ import annotations

from math import isclose, pi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_worktop_height(model: NativeModelProbe) -> None:
    """Increase the worktop thickness by 4 mm and restore the original state."""
    nominal = model.contract["parameters"]["worktop_thickness_mm"]["value"]
    for thickness, state in zip(
        (22, nominal),
        model.edit_sequence((("worktop_thickness_mm", 22),
                             ("worktop_thickness_mm", nominal))),
        strict=True,
    ):
        expected = [-thickness - 14, -15, 0, 25, 22, 60]
        assert all(isclose(a, b, abs_tol=0.01, rel_tol=0)
                   for a, b in zip(state.minimum + state.maximum, expected, strict=True))
        area = 12 * (thickness + 39) + 15 * 8
        ribs = 2 * 8 * 10 * (thickness + 33) / 2
        keys = 2 * 18 * 2 * 14
        bores = 12 * pi * 4.25**2 + 8 * pi * 2.25**2
        recess = 3 * pi * (4**2 - 2.25**2)
        assert isclose(state.volume, 60 * area + ribs + keys - bores - recess,
                       abs_tol=0.05, rel_tol=0)
        state.require_presentation(model.contract["presentation"])
