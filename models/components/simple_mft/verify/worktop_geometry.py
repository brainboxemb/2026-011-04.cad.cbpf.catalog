"""Independent geometry and historical boundary proof of the Simple MFT."""

from dataclasses import asdict
from math import dist, isclose, pi, sqrt
from pathlib import Path

from cad_model_build.profile_verification import (
    observe_profile, prism_expectation, verify_prism_geometry,
)
from cad_model_build.snapshot_batch import query
from cad_model_build.verification_paths import load_expectations

NOMINAL = {
    "width_mm": 805, "depth_mm": 555, "thickness_mm": 18,
    "hole_diameter_mm": 20, "corner_chamfer_mm": 30,
    "hole_pitch_mm": 76, "hole_chamfer_mm": 1,
}


def historical_reference():
    """The independently authored unchamfered profile and immutable STEP pin."""
    return load_expectations(
        Path(__file__).with_name("historical-worktop.yml")
    )["reference_step"]


DOG_COUNT = 46
FIXING_RADIUS_MM = 3.4
FIXING_DEPTH_MM = 10
FIXING_CENTERS = ((-350.5, -141.5), (-350.5, 141.5),
                  (350.5, -141.5), (350.5, 141.5))
FIXING_VOLUME_MM3 = 4 * pi * FIXING_RADIUS_MM**2 * FIXING_DEPTH_MM


def fixing_walls():
    """Independent measured fixing stations and provisional blind depth."""
    return [{"axis": "z", "center_mm": list(center),
             "radius_mm": FIXING_RADIUS_MM,
             "axial_interval_mm": [0, FIXING_DEPTH_MM],
             "blind_from": "low", "axial_centroid_tolerance_mm": 0.02}
            for center in FIXING_CENTERS]


def central_cross(pitch):
    """Five stations removed by the approved central layout correction."""
    return {(0, 0), (-pitch, 0), (pitch, 0), (0, -pitch), (0, pitch)}


def lead_in_volume(radius, chamfer):
    """Analytical volume removed at all round and capsule opening rims."""
    round_holes = DOG_COUNT * pi * chamfer**2 * (radius + chamfer / 3)
    slots = 8 * ((80 + 12*pi)*chamfer**2 + pi*chamfer**3/3)
    return round_holes + slots


def dog_centers(pitch):
    """Finished stations, independent of the model's pattern and exclusions."""
    return {(round(i * pitch, 6), round(j * pitch, 6))
            for i in range(-4, 5) for j in range(-3, 4)
            if not 1 <= abs(i) == abs(j) <= 3 and abs(i) + abs(j) > 1}


def slot_sections(pitch):
    """Independent centerline stations for the two slots in each quadrant."""
    offset = 80 / sqrt(2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for a, b in ((pitch, pitch + offset),
                         (3*pitch - offset, 3*pitch)):
                yield (sx*a, sy*a), (sx*b, sy*b)


def slot_side_planes(pitch, h, c):
    """Exact 45-degree planar sides of the eight top lead-ins."""
    for a, b in slot_sections(pitch):
        ux, uy = ((b[i]-a[i])/80 for i in range(2))
        for sign in (-1, 1):
            vx, vy = -uy*sign, ux*sign
            point = (a[0]+12*vx, a[1]+12*vy, h-c)
            midpoint = ((a[0]+b[0])/2+(12+c/2)*vx,
                        (a[1]+b[1])/2+(12+c/2)*vy, h-c/2)
            normal = (-vx/sqrt(2), -vy/sqrt(2), 1/sqrt(2))
            yield normal, point, 80*c*sqrt(2), midpoint


def check_cones(faces, centers, h, r, c, pitch, tolerance):
    """Check all round cones and half-cones on the slot ends."""
    stations = {tuple(p): (r, 1) for p in centers}
    for a, b in slot_sections(pitch):
        for p in (a, b):
            stations[tuple(p)] = (12, 0.5)
    assert len(centers) == DOG_COUNT and len(stations) == DOG_COUNT + 16
    cones = [face for face in faces if face.get("cone")]
    assert len(cones) == len(stations)
    for face in cones:
        cone = face["cone"]
        # Match the independent station using the specified dimensional limit.
        # Decimal rounding can put two almost identical points in different keys.
        matches = [point for point in stations
                   if dist(cone["apex"][:2], point) <= tolerance]
        assert len(matches) == 1, (cone["apex"], matches)
        radius, fraction = stations.pop(matches[0])
        assert isclose(cone["apex"][2], h-radius-c, rel_tol=0, abs_tol=tolerance)
        assert all(isclose(abs(a), b, rel_tol=0, abs_tol=0.0001)
                   for a, b in zip(cone["axis"], (0, 0, 1), strict=True))
        assert isclose(cone["half_angle_deg"], 45, rel_tol=0, abs_tol=0.0001)
        assert isclose(face["area"], fraction*pi*(2*radius+c)*c*sqrt(2),
                       rel_tol=1e-7, abs_tol=0.01)
    assert not stations
    return cones


def check_slot_planes(faces, pitch, h, c, tolerance):
    """Match the sixteen sloping straight faces independently at each edit."""
    expected = list(slot_side_planes(pitch, h, c))
    sloped = [f for f in faces if f.get("plane_normal") is not None
              and isclose(f["plane_normal"][2], 1/sqrt(2), abs_tol=1e-8)]
    assert len(sloped) == len(expected) == 16
    for face in sloped:
        matches = [row for row in expected
                   if dist(face["plane_normal"], row[0]) <= 1e-8
                   and dist(face["centroid"], row[3]) <= tolerance
                   and isclose(face["area"], row[2], rel_tol=0, abs_tol=0.05)]
        assert len(matches) == 1
        expected.remove(matches[0])
    assert not expected

def check_board(body, values):
    """Check all edited stations, open axes, cones and slots."""
    w, d, h = (values[key] for key in ("width_mm", "depth_mm", "thickness_mm"))
    p, diameter, c = (values[key] for key in
                      ("hole_pitch_mm", "hole_diameter_mm", "hole_chamfer_mm"))
    r = diameter / 2
    corner = values["corner_chamfer_mm"]
    for actual, expected in ((body.minimum, (-w / 2, -d / 2, 0)),
                             (body.maximum, (w / 2, d / 2, h))):
        assert all(isclose(a, e, rel_tol=0, abs_tol=body.tolerance)
                   for a, e in zip(actual, expected, strict=True))
    area = w * d - 2 * corner**2 - 8 * (80 * 24 + pi * 12**2)
    volume = (area - DOG_COUNT * pi * r**2) * h - lead_in_volume(r, c) - FIXING_VOLUME_MM3
    assert isclose(body.volume, volume, rel_tol=0, abs_tol=0.05)
    expected_walls = walls(p, diameter, h)
    for wall in expected_walls:
        wall["axial_interval_mm"] = [0, h - c]
    body.require_cylindrical_walls(expected_walls + fixing_walls())
    faces = query(body.backend, "model.faces", {"body": body.body["name"]})["faces"]
    cylinders = [face for face in faces if face.get("cylinder")]
    assert len(cylinders) == DOG_COUNT + 16 + len(FIXING_CENTERS)
    centers = dog_centers(p)
    cones = check_cones(faces, centers, h, r, c, p, body.tolerance)
    check_slot_planes(faces, p, h, c, body.tolerance)
    body.observations.append({
        "kind": "opening_lead_ins", "bore_count": len(centers),
        "cone_count": len(cones), "slot_caps": 16,
        "blind_fixing_count": len(FIXING_CENTERS),
        "slot_bevel_planes": 16,
        "expected_volume_mm3": volume, "volume_mm3": body.volume,
    })


def walls(pitch: float, diameter: float, thickness: float) -> list[dict]:
    """Derive circular and slot-end wall contracts from the grid."""
    common = {"axis": "z", "axial_interval_mm": [0, thickness],
              "axial_centroid_tolerance_mm": 0.02}
    result = [
        {**common, "center_mm": [i * pitch, j * pitch],
         "radius_mm": diameter / 2, "through": True}
        for i in range(-4, 5) for j in range(-3, 4)
        if not (abs(i) == abs(j) and 1 <= abs(i) <= 3)
        and abs(i) + abs(j) > 1
    ]
    half_diagonal = 80 / sqrt(2)
    ends = ((pitch, -1), (pitch + half_diagonal, 1),
            (3 * pitch - half_diagonal, -1), (3 * pitch, 1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            for distance, sign in ends:
                result.append({**common, "center_mm": [sx * distance, sy * distance],
                               "radius_mm": 12, "sweep_deg": 180,
                               "radial_direction": [sx * sign / sqrt(2), sy * sign / sqrt(2)]})
    return result


def _corrected_profile():
    """Derive the measured stock outline and 46-hole prism from the reference."""
    (profile,) = historical_reference()["profile_prisms"]
    omitted = central_cross(76)
    removed = [loop for loop in profile["loops"]
               if "circle" in loop and tuple(loop["circle"]["center"]) in omitted]
    assert len(removed) == 5
    assert {tuple(loop["circle"]["center"]) for loop in removed} == omitted
    assert all(loop["circle"]["radius"] == 10 for loop in removed)
    # Keep the historical 20 mm corner cuts in the reference only.
    corners = [(-372.5, -277.5), (372.5, -277.5), (402.5, -247.5),
               (402.5, 247.5), (372.5, 277.5), (-372.5, 277.5),
               (-402.5, 247.5), (-402.5, -247.5)]
    outline = {"start": corners[0],
               "segments": [{"line": point} for point in corners[1:] + corners[:1]]}
    return {**profile, "loops": [outline, *(
        loop for loop in profile["loops"][1:] if loop not in removed)]}


def _slot_loop(a, b, radius):
    """Independent clockwise capsule outline, with exact tangent endpoints."""
    vx, vy = -(b[1]-a[1])/80, (b[0]-a[0])/80
    ap = (a[0]+radius*vx, a[1]+radius*vy)
    am = (a[0]-radius*vx, a[1]-radius*vy)
    bp = (b[0]+radius*vx, b[1]+radius*vy)
    bm = (b[0]-radius*vx, b[1]-radius*vy)
    return {"start": ap, "segments": [
        {"line": bp}, {"arc": {"end": bm, "center": b, "sweep_deg": -180}},
        {"line": am}, {"arc": {"end": ap, "center": a, "sweep_deg": -180}},
    ]}


def _chamfered_boundary(profile):
    """Assemble complete independent boundary from stock, throats and mouths."""
    h, r, c = 18, 10, 1
    original = prism_expectation(profile)
    outer = prism_expectation({**profile, "loops": profile["loops"][:1]})
    lower_profile = {**profile, "extent": [0, h-c]}
    lower = prism_expectation(lower_profile)
    lower_outer = prism_expectation({**lower_profile, "loops": profile["loops"][:1]})
    upper = prism_expectation({**profile, "loops": [
        profile["loops"][0],
        *({"circle": {"center": p, "radius": r+c}} for p in sorted(dog_centers(76))),
        *(_slot_loop(a, b, 12+c) for a, b in slot_sections(76)),
    ]})

    def sides(rows):
        return [row for row in rows if row[0] not in ((0, 0, 1), (0, 0, -1))]

    faces = sides(outer["faces"])
    faces += [row for row in sides(lower["faces"]) if row not in lower_outer["faces"]]
    faces += list(slot_side_planes(76, h, c))
    # The four blind mouths reduce the original underside face area.
    mouth_area = pi * FIXING_RADIUS_MM**2
    faces += [(row[0], row[1], row[2] - 4 * mouth_area)
              for row in original["faces"] if row[0] == (0, 0, -1)]
    # Each blind floor faces the removed material below it.
    faces += [((0, 0, -1), (*center, FIXING_DEPTH_MM), mouth_area,
               (*center, FIXING_DEPTH_MM)) for center in FIXING_CENTERS]
    faces += [row for row in upper["faces"] if row[0] == (0, 0, 1)]

    edges = list(outer["edges"])
    edges += [row for row in lower["edges"] if row not in lower_outer["edges"]]
    edges += [row for row in upper["edges"]
              if all(p[2] == h for p in row) and row not in outer["edges"]]
    # The four straight cone/plane boundaries per slot follow the cap radii.
    for a, b in slot_sections(76):
        vx, vy = -(b[1]-a[1])/80, (b[0]-a[0])/80
        for p in (a, b):
            for sign in (-1, 1):
                edges.append(((p[0]+12*sign*vx, p[1]+12*sign*vy, h-c),
                              (p[0]+(12+c)*sign*vx, p[1]+(12+c)*sign*vy, h)))

    fixing_cylinders = [((0, 0, 1), (*center, 0), FIXING_RADIUS_MM,
                         2 * pi * FIXING_RADIUS_MM * FIXING_DEPTH_MM)
                        for center in FIXING_CENTERS]
    fixing_edges = [((0, 0, 1), (*center, z), FIXING_RADIUS_MM)
                    for center in FIXING_CENTERS for z in (0, FIXING_DEPTH_MM)]
    fixing_seams = [((0, 0, 1), (*center, 0), FIXING_RADIUS_MM, FIXING_DEPTH_MM)
                    for center in FIXING_CENTERS]
    return {
        **original,
        "volume_mm3": original["volume_mm3"] - lead_in_volume(r, c) - FIXING_VOLUME_MM3,
        "faces": faces, "edges": edges,
        "cylinders": lower["cylinders"] + fixing_cylinders,
        "arc_edges": lower["arc_edges"] + [
            row for row in upper["arc_edges"] if row[0][2] == h],
        "circle_edges": lower["circle_edges"] + [
            row for row in upper["circle_edges"] if row[1][2] == h] + fixing_edges,
        "circle_seams": lower["circle_seams"] + fixing_seams,
    }

def _cone_seam(edge, centers, h=18, r=10, c=1):
    """Return a station only for an exact straight generatrix of its cone."""
    eps = 1e-5
    a, b = sorted((edge["start"], edge["end"]), key=lambda p: p[2])
    if not (abs(a[2]-(h-c)) <= eps and abs(b[2]-h) <= eps
            and abs(edge["length"]-c*sqrt(2)) <= eps):
        return None
    if dist(edge["mid"], tuple((x+y)/2 for x, y in zip(a, b, strict=True))) > eps:
        return None
    # The apex projection follows from similar triangles; azimuth is free.
    center = tuple(a[i]-(b[i]-a[i])*r/c for i in range(2))
    matching = [p for p in centers if dist(center, p) <= eps
                and abs(dist(a[:2], p)-r) <= eps
                and abs(dist(b[:2], p)-(r+c)) <= eps]
    return matching[0] if len(matching) == 1 else None


def verify_worktop_pair(backend, candidate, reference, original=None):
    """Prove the old complete prism and the current boundary including bevels."""
    actual, old = asdict(candidate), asdict(reference)
    if original is None:
        (profile,) = historical_reference()["profile_prisms"]
        original = prism_expectation(profile)
    reference_evidence = observe_profile(backend, old, original, volume_tolerance=0.05)
    expected = _chamfered_boundary(_corrected_profile())
    corner_delta = 2 * (30**2 - 20**2) * 18
    restored_volume = (5 * pi * 10**2 * 18 - lead_in_volume(10, 1)
                       - FIXING_VOLUME_MM3 - corner_delta)
    assert isclose(actual["volume_mm3"] - old["volume_mm3"], restored_volume,
                   rel_tol=0, abs_tol=0.05)
    faces = query(backend, "model.faces", {"body": actual["name"]})["faces"]
    edges = query(backend, "model.edges", {"body": actual["name"]})["edges"]
    centers = dog_centers(76)
    tolerance = load_expectations(Path(__file__).with_name("model.expected.yml"))["tolerance_mm"]
    cones = check_cones(faces, centers, 18, 10, 1, 76, tolerance)
    check_slot_planes(faces, 76, 18, 1, tolerance)
    seam_stations, other_edges = [], []
    for edge in edges:
        station = _cone_seam(edge, centers)
        if station is None:
            other_edges.append(edge)
        else:
            seam_stations.append(station)
    assert len(seam_stations) == DOG_COUNT and set(seam_stations) == centers
    # Only independently proved conical faces and seams are removed from
    # the existing complete boundary verifier. Every other face and edge
    # must match the analytically adjusted historical expectation.
    verify_prism_geometry(actual, [f for f in faces if not f.get("cone")],
                          other_edges, expected, 0.05)
    return {
        "kind": "independent_worktop_layout_and_lead_in_delta",
        "profile": "simple-mft-worktop",
        "candidate": {"body": actual, "faces": faces, "edges": edges},
        "reference": reference_evidence,
        "cone_count": len(cones),
        "cone_seam_count": len(seam_stations),
        "removed_hole_count": 5,
        "added_blind_fixing_count": len(FIXING_CENTERS),
        "corner_cut_leg_mm": 30,
        "corner_volume_delta_mm3": corner_delta,
        "expected_restored_volume_mm3": restored_volume,
        "observed_restored_volume_mm3": actual["volume_mm3"] - old["volume_mm3"],
    }
