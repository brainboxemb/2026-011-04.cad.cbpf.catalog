"""MFT rail insert: diagonal notch, symmetric centered lugs and lips."""

from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

CHANGES = (
    ("notch_length_mm", 9.5),
    ("notch_radius_mm", 1.1),
    ("body_height_mm", 26.4),
    ("lip_height_mm", 18),
    ("lug_height_mm", 12.5),
    ("lip_root_fillet_mm", 0.7),
    ("outer_radius_mm", 18.1),
    ("notch_entry_mm", 3.3),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check all eight insert cumulative design states against independent expectations."""
    p = {name: row["value"] for name, row in model.contract["parameters"].items()}
    # Confirm the analytic design also agrees with the independent nominal contract.
    assert isclose(
        _volume_mm3(p), model.contract["bodies"][0]["volume_mm3"],
        rel_tol=0, abs_tol=model.contract["tolerance_mm3"],
    )
    for (name, value), body in zip(CHANGES, model.edit_sequence(CHANGES), strict=True):
        p[name] = value
        _check_design(body, p, model.contract)


def _check_design(body: Body, p: dict[str, float], contract: dict) -> None:
    """Check the requested state's independent envelope, surfaces and material."""
    height = p["body_height_mm"]
    fillet = p["lip_root_fillet_mm"]
    notch = -(p["notch_entry_mm"] + p["notch_length_mm"]) / sqrt(2)
    diagonal = -1 / sqrt(2)
    lip = (height - p["lip_height_mm"]) / 2
    lug = (height - p["lug_height_mm"]) / 2
    assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
               for actual, expected in ((body.minimum, (-18.25, -18.25, 0)),
                                        (body.maximum, (5.5, 5.5, height)))
               for a, b in zip(actual, expected, strict=True))
    assert isclose(
        body.volume, _volume_mm3(p), rel_tol=0,
        abs_tol=contract["tolerance_mm3"],
    )
    walls = [
        ([0, 0], p["outer_radius_mm"], [0, height], 90),
        ([notch, notch], p["notch_radius_mm"], [0, height], 180),
        ([fillet, -13.3 + fillet], fillet, [lip, height - lip], 90),
        ([-13.3 + fillet, fillet], fillet, [lip, height - lip], 90),
    ]
    body.require_cylindrical_walls([
        {"axis": "z", "center_mm": center, "radius_mm": radius,
         "axial_interval_mm": interval, "sweep_deg": sweep,
         "radial_direction": [diagonal, diagonal]}
        for center, radius, interval, sweep in walls
    ])
    body.require_planar_faces([
        {"axis": "z", "interval_mm": [0, height],
         "coordinates_mm": [lip, lip, lug, lug, height - lug, height - lug,
                            height - lip, height - lip]},
    ])
    body.require_presentation(contract["presentation"])


def _volume_mm3(p: dict[str, float]) -> float:
    """Calculate the volume from the independent corner section and clip areas."""
    # The notch is an entry triangle, a straight slot and a semicircular end.
    radius = p["notch_radius_mm"]
    area = (
        pi * p["outer_radius_mm"]**2 / 4 - p["notch_entry_mm"]**2
        - 2 * radius * p["notch_length_mm"] - pi * radius**2 / 2
    )
    body = area * p["body_height_mm"]
    # Source-derived added cross sections exclude the overlap with the body.
    lip_area = 5.5 * 3.2 - 0.5 * 1**2
    lug_area = 4 * 2.25 - 0.5 * 1.2 * 1.75 - 4 * 0.5
    lips = 2 * lip_area * p["lip_height_mm"]
    lugs = 2 * lug_area * p["lug_height_mm"]
    # Each concave root fillet adds a square minus a quarter circle.
    fillets = 2 * (1 - pi / 4) * p["lip_root_fillet_mm"]**2 * p["lip_height_mm"]
    return body + lips + lugs + fillets
