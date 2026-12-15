"""Verify the closed corner against independently constructed CadQuery geometry."""
from __future__ import annotations

from math import isclose, pi, sqrt
from typing import TYPE_CHECKING

from cad_model_build.snapshot_batch import query

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe

# Each cumulative state has an independent reference volume, cone area and
# trimmed driver-cylinder area from reference/finished_corner_reference.py.
STATES = (
    (None, None, 58804.35659717896, 153.0804081470221, 711.8248059496331),
    ("arm_length_mm", 80, 61518.356597394835, 153.0804081470221, 711.8248059496331),
    ("foot_thickness_mm", 7, 66284.46756232147, 153.08040814702164, 755.8071030998918),
    ("wall_thickness_mm", 6, 68811.15435340613, 153.08040814702164, 755.8071030998909),
    ("rail_bolt_diameter_mm", 9, 68645.71808427063, 153.08040814702164, 755.8071030998909),
    ("rail_hole_second_mm", 65, 68645.71808428316, 153.08040814702164, 755.8071030998909),
    ("screw_seat_thickness_mm", 4.5, 68590.24122717563, 160.70565895659053, 766.1945799688832),
    ("screwdriver_clearance_diameter_mm", 15, 68187.41367203671, 175.63098617551094, 807.6691928904369),
    ("mft_screw_x_mm", 19, 68318.51465452986, 166.75537397229436, 793.7304852307992),
    ("mft_screw_y_mm", 19, 68434.9583555986, 158.46587736140543, 779.7917781574137),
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
         "axial_interval_mm": [0.4, wall], "through": True}
        for axis in ("x", "y")
        for position in (p["rail_hole_first_mm"], p["rail_hole_second_mm"])
    ]
    walls.extend([
        {"axis": "z", "center_mm": [0, 0], "radius_mm": 18,
         "axial_interval_mm": [0.8, foot - 0.8], "sweep_deg": 90,
         "radial_direction": [diagonal, diagonal]},
        {"axis": "z", "center_mm": screw, "radius_mm": bore,
         "axial_interval_mm": [underside + head - bore, top - 0.4],
         "axial_centroid_tolerance_mm": 0.01, "through": True},
    ])
    cones = [{"apex_mm": [*screw, underside + head], "axis": [0, 0, -1],
              "half_angle_deg": 45, "area_mm2": cone_area}]
    cones.extend(_entry_cones(p, screw, top, foot))
    body.require_cylindrical_walls(walls, cones=cones)
    _check_driver_surface(body, screw, p["screwdriver_clearance_diameter_mm"] / 2, driver_area)
    body.require_presentation(contract["presentation"])


def _entry_cones(p, screw, top, foot):
    """Check all six small entry bevels independently of the model history."""
    entry = 0.4
    radius = p["rail_bolt_diameter_mm"] / 2
    z = foot + 13.5
    driver = p["screwdriver_clearance_diameter_mm"] / 2
    bore = p["mft_screw_diameter_mm"] / 2

    def cone(apex, axis, r):
        return {"apex_mm": apex, "axis": axis, "half_angle_deg": 45,
                "area_mm2": pi * (2 * r + entry) * entry * sqrt(2)}

    result = []
    for pos in (p["rail_hole_first_mm"], p["rail_hole_second_mm"]):
        result.extend([
            cone([pos, radius + entry, z], [0, -1, 0], radius),
            cone([radius + entry, pos, z], [-1, 0, 0], radius),
        ])
    result.extend([
        cone([*screw, driver + entry], [0, 0, -1], driver),
        cone([*screw, top - bore - entry], [0, 0, 1], bore),
    ])
    return result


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
