"""Verify the closed corner against independently constructed CadQuery geometry."""
from __future__ import annotations

from math import isclose, sqrt
from typing import TYPE_CHECKING

from cad_model_build.snapshot_batch import query

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

# Each cumulative state has an independent reference volume, cone area and
# trimmed driver-cylinder area from reference/support_free_reference.py.
STATES = (
    (None, None, 59125.98970713413, 153.0804081470221, 729.417724809736),
    ("arm_length_mm", 80, 61855.9897072169, 153.0804081470221, 729.417724809736),
    ("foot_thickness_mm", 7, 66624.0206721365, 153.08040814702164, 773.4000219599945),
    ("wall_thickness_mm", 6, 69151.45726994913, 153.08040814702164, 773.4000219599936),
    ("rail_bolt_diameter_mm", 9, 68986.52365563884, 153.08040814702164, 773.4000219599936),
    ("rail_hole_second_mm", 65, 68986.52365565505, 153.08040814702164, 773.4000219599936),
    ("screw_seat_thickness_mm", 4.5, 68931.0467981064, 160.70565895659053, 783.787498828986),
    ("screwdriver_clearance_diameter_mm", 15, 68528.4705711095, 175.63098617551094, 826.5187488119757),
    ("mft_screw_x_mm", 19, 68659.57155431378, 166.75537397229436, 812.5800411523379),
    ("mft_screw_y_mm", 19, 68776.01525499199, 158.46587736140543, 798.6413340789525),
)


def test_parameter_sequence(model: NativeModelProbe) -> None:
    """Check all nine cumulative edits without recompiling the source."""
    p = {name: row["value"] for name, row in model.contract["parameters"].items()}
    assert isclose(STATES[0][2], model.contract["bodies"][0]["volume_mm3"],
                   rel_tol=0, abs_tol=model.contract["tolerance_mm3"])
    changes = tuple((name, value) for name, value, *_ in STATES[1:])
    for (name, value, volume, cone_area, driver_area), body in zip(
        STATES[1:], model.edit_sequence(changes), strict=True,
    ):
        p[name] = value
        _check_design(body, p, model.contract, volume, cone_area, driver_area)


def _check_design(body: Body, p: dict[str, float], contract: dict,
                  volume: float, cone_area: float, driver_area: float) -> None:
    """Check independent envelope, fastening surfaces and material."""
    foot, wall, arm = (p[k] for k in ("foot_thickness_mm", "wall_thickness_mm", "arm_length_mm"))
    top = 27 + foot
    assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
               for actual, expected in ((body.minimum, (-18, -18, 0)),
                                        (body.maximum, (arm, arm, top)))
               for a, b in zip(actual, expected, strict=True))
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=contract["tolerance_mm3"])
    bore = p["mft_screw_diameter_mm"] / 2
    head = p["mft_screw_head_diameter_mm"] / 2
    underside = top - p["screw_seat_thickness_mm"]
    screw = [p["mft_screw_x_mm"], p["mft_screw_y_mm"]]
    diagonal = -1 / sqrt(2)
    walls = [
        {"axis": axis, "center_mm": [position, foot + 13.5],
         "radius_mm": p["rail_bolt_diameter_mm"] / 2,
         "axial_interval_mm": [0, wall], "through": True}
        for axis in ("x", "y")
        for position in (p["rail_hole_first_mm"], p["rail_hole_second_mm"])
    ]
    walls.extend([
        {"axis": "z", "center_mm": [0, 0], "radius_mm": 18,
         "axial_interval_mm": [0, foot], "sweep_deg": 90,
         "radial_direction": [diagonal, diagonal]},
        {"axis": "z", "center_mm": screw, "radius_mm": bore,
         "axial_interval_mm": [underside + head - bore, top],
         "axial_centroid_tolerance_mm": 0.01, "through": True},
    ])
    cones = [{"apex_mm": [*screw, underside + head], "axis": [0, 0, -1],
              "half_angle_deg": 45, "area_mm2": cone_area}]
    body.require_cylindrical_walls(walls, cones=cones)
    _check_driver_surface(body, screw, p["screwdriver_clearance_diameter_mm"] / 2, driver_area)
    body.require_presentation(contract["presentation"])


def _check_driver_surface(body, center, radius, expected_area):
    """The driver cylinder is trimmed by the intersecting horizontal tunnels."""
    faces = query(body.backend, "model.faces", {"body": body.body["name"]})["faces"]
    matches = [
        face for face in faces if (cyl := face.get("cylinder"))
        and isclose(cyl["radius"], radius, rel_tol=0, abs_tol=body.tolerance)
        and all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                for a, b in zip(cyl["origin"][:2], center, strict=True))
        and isclose(abs(cyl["axis"][2]), 1, rel_tol=0, abs_tol=body.tolerance)
    ]
    area = sum(face["area"] for face in matches)
    assert matches and isclose(area, expected_area, rel_tol=1e-7, abs_tol=0.01)
    body.observations.append({"kind": "trimmed_driver_passage", "area_mm2": area,
                              "expected_area_mm2": expected_area})
