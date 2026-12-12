"""Independent geometry checks for the sixfold circular relief pattern."""
from __future__ import annotations

from math import acos, cos, degrees, dist, isclose, pi, sin, sqrt
from typing import TYPE_CHECKING

from cad_model_build.snapshot_batch import query

if TYPE_CHECKING:
    from cad_model_build.model_probe import Body, NativeModelProbe


def test_grip_relief_edits(model: NativeModelProbe) -> None:
    """Check all six cut axes and the analytical volume after saved edits."""
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    dimensions = dict(nominal)
    edits = (
        ("head_diameter_mm", 56),
        ("crown_radius_mm", 110),
        ("stem_diameter_mm", 30),
        ("head_rim_height_mm", 15),
        ("relief_radius_mm", 18),
        ("relief_inner_radius_mm", 23),
        ("relief_extrusion_mm", 42),
        ("bore_diameter_mm", 12),
        ("bore_depth_mm", 22),
        ("shoulder_fillet_mm", 2.5),
        ("bottom_chamfer_mm", 1.5),
        {name: nominal[name] for name in (
            "head_diameter_mm", "crown_radius_mm", "stem_diameter_mm",
            "head_rim_height_mm", "relief_radius_mm",
            "relief_inner_radius_mm", "relief_extrusion_mm",
            "bore_diameter_mm", "bore_depth_mm",
            "shoulder_fillet_mm", "bottom_chamfer_mm",
        )},
    )
    for edit, body in zip(edits, model.edit_sequence(edits), strict=True):
        dimensions.update(edit if isinstance(edit, dict) else [edit])
        _check_knob(model, body, dimensions)


def _simpson(function, limit, intervals):
    step = limit / intervals
    return step / 3 * (
        function(0) + function(limit)
        + sum((4 if i % 2 else 2) * function(i * step)
              for i in range(1, intervals))
    )


def _check_knob(model: NativeModelProbe, body: Body, dimensions: dict) -> None:
    r = dimensions["head_diameter_mm"] / 2
    stem = dimensions["stem_diameter_mm"] / 2
    height = dimensions["overall_height_mm"]
    rim = dimensions["head_rim_height_mm"]
    radius = dimensions["crown_radius_mm"]
    q = dimensions["relief_radius_mm"]
    inner = dimensions["relief_inner_radius_mm"]
    d = inner + q

    # These conditions define the six separate through-head reliefs:
    # the cutters clear the stem, do not overlap and reach above the crown.
    assert stem < inner < r < d and d > 2 * q
    assert dimensions["relief_extrusion_mm"] > height
    y = (r*r + d*d - q*q) / (2*d)
    theta = acos(y / r)
    assert theta < pi / 6
    cap = radius - sqrt(radius**2 - r**2)
    shoulder = height - cap - rim
    blank = pi * (stem**2 * shoulder + r**2 * rim
                  + cap**2 * (radius - cap / 3))

    # Integrate the head thickness over the circular overlap in polar
    # coordinates about the knob axis. The radial integral is analytical.
    def radial_integral(angle):
        low = d*cos(angle) - sqrt(q*q - (d*sin(angle))**2)
        return ((rim - sqrt(radius**2-r*r)) * (r*r-low*low)/2
                + ((radius**2-low*low)**1.5 - (radius**2-r*r)**1.5)/3)

    removal = 12 * _simpson(radial_integral, theta, 2048)
    assert abs(removal - 12 * _simpson(radial_integral, theta, 1024)) < 0.00001
    f = dimensions["shoulder_fillet_mm"]
    c = dimensions["bottom_chamfer_mm"]
    bore = dimensions["bore_diameter_mm"] / 2
    depth = dimensions["bore_depth_mm"]
    assert stem + f < inner and c + bore < stem and depth < height
    # Concave fillet adds the revolved square-minus-quarter-circle.
    fillet_volume = pi * (2*(stem+f)*f*f*(1-pi/4) - f**3/3)
    bevel_volume = pi * (stem*c*c - c**3/3)
    volume = blank - removal + fillet_volume - bevel_volume - pi*bore*bore*depth

    for observed, expected in ((body.minimum, (-r, -y, 0)),
                               (body.maximum, (r, y, height))):
        assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                   for a, b in zip(observed, expected, strict=True))
    assert isclose(body.volume, volume, rel_tol=0,
                   abs_tol=model.contract["tolerance_mm3"]), (body.volume, volume)
    body.require_cylindrical_walls([
        {"center_mm": [0, 0], "radius_mm": stem,
         "z_interval_mm": [c, shoulder-f]},
        {"center_mm": [0, 0], "radius_mm": r,
         "z_interval_mm": [shoulder, height-cap],
         "sweep_deg": 360-12*degrees(theta)},
        {"center_mm": [0, 0], "radius_mm": bore,
         "z_interval_mm": [0, depth], "blind_from": "low"},
    ], cones=[{"apex_mm": [0, 0, c-stem], "axis": [0, 0, 1],
               "half_angle_deg": 45,
               "area_mm2": pi*(2*stem-c)*sqrt(2)*c}])

    # Group seam-split faces by cylinder axis; require all six and no
    # additional cylinders. The crown trims the relief walls nonplanarly.
    faces = query(body.backend, "model.faces", {"body": body.body["name"]})["faces"]
    stations = [(d*sin(i*pi/3), d*cos(i*pi/3)) for i in range(6)]
    hits = {i: [] for i in range(6)}
    for face in faces:
        cylinder = face.get("cylinder")
        if not cylinder:
            continue
        origin = cylinder["origin"][:2]
        assert dist(tuple(map(abs, cylinder["axis"])), (0, 0, 1)) <= body.tolerance
        if dist(origin, (0, 0)) <= body.tolerance:
            assert any(isclose(cylinder["radius"], value, rel_tol=0,
                               abs_tol=body.tolerance) for value in (stem, r, bore))
            continue
        matches = [i for i, center in enumerate(stations)
                   if dist(origin, center) <= body.tolerance]
        assert len(matches) == 1, (origin, stations)
        assert isclose(cylinder["radius"], q, rel_tol=0, abs_tol=body.tolerance)
        hits[matches[0]].append(face)
    assert all(hits.values()), hits.keys()
    body.observations.append({
        "kind": "grip_relief_axes",
        "observed": [{"center_mm": list(stations[i]),
                      "cylinders": [face["cylinder"] for face in group]}
                     for i, group in hits.items()],
        "expected_radius_mm": q,
        "expected_volume_mm3": volume,
    })
