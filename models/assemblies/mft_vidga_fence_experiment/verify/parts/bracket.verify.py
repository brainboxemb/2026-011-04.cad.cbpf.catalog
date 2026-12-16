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
        expected = [-thickness - 6.8, -6.6, 0, 25, 22, 60]
        assert all(isclose(a, b, abs_tol=0.01, rel_tol=0)
                   for a, b in zip(state.minimum + state.maximum, expected, strict=True))
        area = 12 * (thickness + 25) + 5 * 5 + 2.6 * 1.2 + 12.2 * 5.6
        ribs = 8 * 10 * (thickness + 25)
        passage = 20.5 * 10.5 * 12
        assert isclose(state.volume, 60 * area + ribs - passage,
                       abs_tol=0.05, rel_tol=0)
        state.require_presentation(model.contract["presentation"])
