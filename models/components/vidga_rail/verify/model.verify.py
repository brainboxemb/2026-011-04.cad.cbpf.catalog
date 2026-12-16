"""Check the assumed stock section and length; no physical fit claim."""
from __future__ import annotations

from math import isclose
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import NativeModelProbe


def test_rail_length(model: NativeModelProbe) -> None:
    """Cut the stock to 1000 mm and restore the original 1400 mm length."""
    # Independent rectangular areas: side walls, web, then both lip pairs.
    area = 2 * 22 * 1.2 + 12.6 * 1.5 + (4.6 + 6.1) * 1.2
    lengths = (1000, 1400)
    for length, state in zip(
        lengths, model.edit_sequence(tuple(("length_mm", v) for v in lengths)),
        strict=True,
    ):
        expected = [-7.5, 0, 0, 7.5, length, 22]
        assert all(isclose(a, b, abs_tol=0.0001, rel_tol=0)
                   for a, b in zip(state.minimum + state.maximum, expected, strict=True))
        assert isclose(state.volume, area * length, abs_tol=0.05, rel_tol=0)
        state.require_presentation(model.contract["presentation"])
