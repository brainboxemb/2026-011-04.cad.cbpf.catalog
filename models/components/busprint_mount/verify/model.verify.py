"""Independent saved geometry of the fixed BusPrint base."""
from __future__ import annotations

from math import isclose, pi
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def test_nominal_mounting_stations(model: NativeModelProbe) -> None:
    """Check all six fixed axes and the independent analytic volume."""
    body = model.nominal()
    _check_base(body, 64, model.contract["tolerance_mm3"])


def _check_base(body: Body, length: float, volume_tolerance: float) -> None:
    # Independent dimensions of the purchased board and matching base.
    half_length = length / 2 + 9
    for actual, expected in ((body.minimum, (-half_length, -12.5, 0)),
                             (body.maximum, (half_length, 12.5, 4))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=body.tolerance)
                   for a, e in zip(actual, expected, strict=True))
    volume = (2 * ((length + 18) * 25 - 2 * 18 * 14 - 20 * 14 + 2 * 5 * 9)
              + 2 * pi * (2 * 4**2 + 4 * 3.5**2) - 6 * 4 * pi * 1.7**2)
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=volume_tolerance)
    centers = [[x, -0.5] for x in (4 - length / 2, length / 2 - 4)]
    centers += [[x, y] for x in (-length / 2 - 3.5, length / 2 + 3.5)
                for y in (-6, 6)]
    body.require_cylindrical_walls([
        {"center_mm": center, "radius_mm": 1.7,
         "z_interval_mm": [0, 4], "through": True}
        for center in centers
    ], holes={"radius_mm": 1.7, "centers": centers})
