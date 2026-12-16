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
        expected = [-thickness - 12, 0, 0, 25, 25, 50]
        assert all(isclose(a, b, abs_tol=0.01, rel_tol=0)
                   for a, b in zip(state.minimum + state.maximum, expected, strict=True))
        # Base section: lower wall, connecting bridge, rear wall and shelf.
        area = 10 * 17 + 25 * 6 + 10 * (thickness + 14) + 15 * 8
        ribs = 2 * 5 * 10 * (thickness - 6) / 2
        slots = 10 * (pi * 4.25**2 + 4 * 8.5)
        bore = 8 * pi * 2.25**2
        assert isclose(state.volume, 50 * area + ribs - slots - bore,
                       abs_tol=0.05, rel_tol=0)
        state.require_presentation(model.contract["presentation"])
