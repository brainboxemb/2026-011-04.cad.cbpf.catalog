"""Independent line/arc profile extrusion oracle; no CAD compiler or sampling.

The contract describes world-space profiles and their extrusion interval.
Use analytic plane/cylinder faces and the complete line/arc edge inventory. The
same independent expectation can verify a generated solid and a historical STEP
solid without a distance field. Unsupported topology is not accepted.
"""
from __future__ import annotations

import math

from .snapshot_batch import query
from .profile_boundary import boundary_expectation

# Tight numerical allowance, not the much looser sampled STEP tolerance.
LINEAR_EPS = 1e-5
NORMAL_EPS = 1e-8
AREA_EPS = 0.05


def _vector(value, size):
    if (not isinstance(value, (tuple, list)) or len(value) != size
            or any(type(v) not in (int, float) or not math.isfinite(v) for v in value)):
        raise RuntimeError("Invalid finite profile vector")
    return tuple(value)


def _sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y*w-z*v, z*u-x*w, x*v-y*u)


def _near(a, b):
    return math.dist(a, b) <= LINEAR_EPS


def _cycle(points):
    return zip(points, points[1:] + points[:1], strict=True)


def prism_expectation(profile):
    """Build the independent expected vertices, edges, face planes and volume."""
    if not isinstance(profile.get("id"), str) or not profile["id"]:
        raise RuntimeError("Profile needs an independent identifier")
    if "loops" in profile:
        if "xz" in profile or "y" in profile:
            raise RuntimeError("Specify exactly one profile form")
        return boundary_expectation(profile)
    polygon = [_vector(p, 2) for p in profile["xz"]]
    if len(polygon) != 4 or len(set(polygon)) != 4:
        raise RuntimeError("Expected a four-vertex convex profile")
    low, high = _vector(profile["y"], 2)
    if high - low <= LINEAR_EPS:
        raise RuntimeError("Profile extrusion must have positive depth")
    # Require all other vertices strictly to one side of each oriented edge.
    # This rejects concave, self-intersecting, collinear and repeated vertices.
    signs = []
    for a, b in _cycle(polygon):
        for c in polygon:
            if c in (a, b):
                continue
            cross = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
            signs.append(cross)
    if not (all(v > LINEAR_EPS for v in signs) or all(v < -LINEAR_EPS for v in signs)):
        raise RuntimeError("Expected a strictly convex profile in perimeter order")
    area = abs(sum(a[0]*b[1] - b[0]*a[1] for a, b in _cycle(polygon))) / 2
    bottom = [(x, low, z) for x, z in polygon]
    top = [(x, high, z) for x, z in polygon]
    vertices = bottom + top
    edges = list(_cycle(bottom)) + list(_cycle(top)) + list(zip(bottom, top, strict=True))
    center = tuple(sum(p[i] for p in vertices) / len(vertices) for i in range(3))
    faces = []
    for points, face_area in (
        (bottom, area), (top, area),
        *[([bottom[i], bottom[(i+1)%4], top[(i+1)%4], top[i]],
           math.dist(bottom[i], bottom[(i+1)%4]) * (high-low)) for i in range(4)],
    ):
        normal = _cross(_sub(points[1], points[0]), _sub(points[2], points[0]))
        length = math.hypot(*normal)
        normal = tuple(v/length for v in normal)
        if _dot(normal, _sub(center, points[0])) > 0:
            normal = tuple(-v for v in normal)
        faces.append((normal, points[0], face_area))
    return {"minimum": tuple(min(p[i] for p in vertices) for i in range(3)),
            "maximum": tuple(max(p[i] for p in vertices) for i in range(3)),
            "volume_mm3": area*(high-low), "edges": edges, "faces": faces}


def matches_profile_bounds(body, expected):
    return (_near(_vector(body["minimum"], 3), expected["minimum"])
            and _near(_vector(body["maximum"], 3), expected["maximum"]))


def _unique_inventory(actual, expected, matches, label):
    if len(actual) != len(expected):
        raise RuntimeError(f"Profile {label} count mismatch: {len(actual)} != {len(expected)}")
    remaining = list(expected)
    for row in actual:
        indices = [i for i, wanted in enumerate(remaining) if matches(row, wanted)]
        if len(indices) != 1:
            raise RuntimeError(f"Profile {label} mismatch: {row}")
        remaining.pop(indices[0])


def verify_prism_geometry(body, faces, edges, expected, volume_tolerance):
    """Check all boundary faces and edges, not just bounding box and volume."""
    if (body.get("closed") is not True or not matches_profile_bounds(body, expected)
            or not math.isclose(body["volume_mm3"], expected["volume_mm3"],
                                rel_tol=0, abs_tol=volume_tolerance)):
        raise RuntimeError("Profile body bounds, volume or closure mismatch")

    def edge_matches(row, expected_edge):
        kind, wanted = expected_edge
        start, end = _vector(row["start"], 3), _vector(row["end"], 3)
        mid = _vector(row["mid"], 3)
        if kind == "curve":
            a, b, expected_mid, length = wanted
            return (((_near(start, a) and _near(end, b)) or (_near(start, b) and _near(end, a)))
                    and _near(mid, expected_mid)
                    and math.isclose(row["length"], length, rel_tol=0, abs_tol=LINEAR_EPS))

        def on_circle(point, center, axis, radius):
            delta = _sub(point, center)
            return (abs(_dot(delta, axis)) <= LINEAR_EPS
                    and math.isclose(math.hypot(*delta), radius, rel_tol=0,
                                     abs_tol=LINEAR_EPS))

        if kind == "full-circle":
            axis, center, radius = wanted
            # A closed circular edge can start at any azimuth. Its exact
            # circumference, plane, radius and half-length point must agree.
            return (_near(start, end)
                    and on_circle(start, center, axis, radius)
                    and on_circle(mid, center, axis, radius)
                    and _near(mid, tuple(2*c-s for c,s in zip(center,start,strict=True)))
                    and math.isclose(row["length"], 2*math.pi*radius, rel_tol=0,
                                     abs_tol=LINEAR_EPS))
        axis, center, radius, depth = wanted
        high = tuple(c+depth*d for c,d in zip(center,axis,strict=True))
        # The axial seam may have any azimuth but may not move the circle,
        # twist its endpoints or change the straight extrusion length.
        if _dot(_sub(end,start),axis) < 0:
            start,end = end,start
        return (on_circle(start, center, axis, radius)
                and on_circle(end, high, axis, radius)
                and _near(_sub(end,start), tuple(depth*d for d in axis))
                and _near(mid, tuple((a+b)/2 for a,b in zip(start,end,strict=True)))
                and math.isclose(row["length"],depth,rel_tol=0,abs_tol=LINEAR_EPS))

    def face_matches(row, wanted):
        kind, values = wanted
        if row.get("surface_type") != kind:
            return False
        if kind == "cylinder":
            axis, center, radius, area = values
            cylinder = row.get("cylinder")
            if not isinstance(cylinder, dict):
                return False
            direction = _vector(cylinder["axis"], 3)
            origin = _vector(cylinder["origin"], 3)
            return (min(math.dist(direction, axis), math.dist(direction, tuple(-v for v in axis))) <= NORMAL_EPS
                    and math.hypot(*_cross(_sub(origin, center), axis)) <= LINEAR_EPS
                    and math.isclose(cylinder["radius"], radius, rel_tol=0, abs_tol=LINEAR_EPS)
                    and math.isclose(row["area"], area, rel_tol=0, abs_tol=AREA_EPS))
        normal, point, area, *side_center = values
        if row.get("plane_normal") is None:
            return False
        observed = _vector(row["plane_normal"], 3)
        center = _vector(row["centroid"], 3)
        return (math.dist(observed, normal) <= NORMAL_EPS
                and abs(_dot(normal, _sub(center, point))) <= LINEAR_EPS
                and (not side_center or _near(center, side_center[0]))
                and math.isclose(row["area"], area, rel_tol=0, abs_tol=AREA_EPS))

    face_expectations = [("plane", face) for face in expected["faces"]]
    face_expectations.extend(("cylinder", face) for face in expected.get("cylinders", []))
    edge_expectations = [("curve", (a, b, tuple((x+y)/2 for x, y in zip(a, b, strict=True)), math.dist(a, b)))
                         for a, b in expected["edges"]]
    edge_expectations.extend(("curve", edge) for edge in expected.get("arc_edges", []))
    edge_expectations.extend(("full-circle", edge) for edge in expected.get("circle_edges", []))
    edge_expectations.extend(("circle-seam", edge) for edge in expected.get("circle_seams", []))
    _unique_inventory(faces, face_expectations, face_matches, "face")
    _unique_inventory(edges, edge_expectations, edge_matches, "edge")


def observe_profile(backend, body, expected, *, volume_tolerance):
    """Observe and verify a single complete native body boundary."""
    faces = query(backend, "model.faces", {"body": body["name"]})["faces"]
    edges = query(backend, "model.edges", {"body": body["name"]})["edges"]
    verify_prism_geometry(body, faces, edges, expected, volume_tolerance)
    return {"faces": faces, "edges": edges}


def verify_profile_pairs(backend, rows, profiles, *, volume_tolerance):
    """Require every declared profile to identify one physical pair, and prove both."""
    if not isinstance(profiles, list):
        raise RuntimeError("profile_prisms must be a list")
    used = set()
    ids = set()
    for profile in profiles:
        expected = prism_expectation(profile)
        if profile["id"] in ids:
            raise RuntimeError("Duplicate profile identifier")
        ids.add(profile["id"])
        matches = [key for key, row in rows.items()
                   if matches_profile_bounds(row["candidate"], expected)]
        if len(matches) != 1 or matches[0] in used:
            raise RuntimeError(f"Profile {profile['id']} needs one unique physical pair")
        key = matches[0]
        row = rows[key]
        evidence = {"expectation": profile, "status": "failed"}
        row["profile_verification"] = evidence
        for role in ("candidate", "reference"):
            evidence[role] = observe_profile(backend, row[role], expected,
                                             volume_tolerance=volume_tolerance)
        evidence["status"] = "passed"
        row.update(status="passed", verification="independent-profile")
        used.add(key)
    return used
