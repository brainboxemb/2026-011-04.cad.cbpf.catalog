"""Independent straight/circular 2D boundaries extruded along a world axis."""
from __future__ import annotations

import math

EPS = 1e-5


def _point(value, size=2):
    if (not isinstance(value, (tuple, list)) or len(value) != size
            or any(type(v) not in (int, float) or not math.isfinite(v) for v in value)):
        raise RuntimeError("Invalid finite boundary coordinate")
    return tuple(value)


def _near(a, b):
    return math.dist(a, b) <= EPS


def boundary_expectation(profile):
    """Expand a closed, oriented line/arc drawing into boundary measurements.

    The first loop is counter-clockwise; any internal cut loops are clockwise.
    Profile coordinates use the other two world axes in XYZ order.
    """
    if profile.get("axis") not in ("x", "y", "z"):
        raise RuntimeError("Boundary extrusion needs an explicit world axis")
    axis = "xyz".index(profile["axis"])
    u, v = [i for i in range(3) if i != axis]
    low, high = _point(profile["extent"])
    depth = high - low
    if depth <= EPS or not math.isfinite(depth):
        raise RuntimeError("Invalid boundary extrusion depth")

    def world(p, t):
        result = [0., 0., 0.]
        result[u], result[v], result[axis] = p[0], p[1], t
        return tuple(result)

    axis_vector = world((0, 0), 1)
    edges, arc_edges, faces, cylinders, bounds = [], [], [], [], []
    circle_edges, circle_seams = [], []
    loops = profile["loops"]
    if not isinstance(loops, list) or not loops:
        raise RuntimeError("Boundary needs an outer loop")
    area = 0.
    for i, loop in enumerate(loops):
        if "circle" in loop:
            # Full circular through-cut: the seam is a representation detail.
            # The entire circle and its extrusion are independently specified.
            if i == 0 or set(loop) != {"circle"} or set(loop["circle"]) != {"center", "radius"}:
                raise RuntimeError("Circle is an independent internal cut loop")
            center = _point(loop["circle"]["center"])
            radius = loop["circle"]["radius"]
            if (type(radius) not in (int, float) or not math.isfinite(radius)
                    or radius <= EPS):
                raise RuntimeError("Circular cut needs a finite positive radius")
            area -= math.pi * radius**2
            cylinders.append((axis_vector, world(center, low), radius,
                              2*math.pi*radius*depth))
            circle_edges.extend((axis_vector, world(center, t), radius)
                                for t in (low, high))
            circle_seams.append((axis_vector, world(center, low), radius, depth))
            bounds.extend((center[0]+radius*dx, center[1]+radius*dy)
                          for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)))
            continue
        start = a = _point(loop["start"])
        vertices = [start]
        signed = 0.
        segments = loop["segments"]
        if not isinstance(segments, list) or len(segments) < 3:
            raise RuntimeError("Boundary loop needs at least three segments")
        for index, segment in enumerate(segments):
            if set(segment) not in ({"line"}, {"arc"}):
                raise RuntimeError("Boundary segment must be a line or circular arc")
            arc = segment.get("arc")
            b = _point(arc["end"] if arc is not None else segment["line"])
            if _near(a, b):
                raise RuntimeError("Boundary has a zero-length segment")
            if index != len(segments) - 1:
                if any(_near(b, old) for old in vertices):
                    raise RuntimeError("Boundary has a repeated vertex")
                vertices.append(b)
            elif not _near(b, start):
                raise RuntimeError("Boundary loop is not closed")
            signed += (a[0]*b[1] - b[0]*a[1])/2
            bounds.append(a)
            edges.append((world(a, low), world(a, high)))
            if arc is None:
                dx, dy = b[0]-a[0], b[1]-a[1]
                length = math.hypot(dx, dy)
                normal = world((dy/length, -dx/length), 0)
                center = world(((a[0]+b[0])/2, (a[1]+b[1])/2), (low+high)/2)
                faces.append((normal, world(a, low), length*depth, center))
                edges.extend((world(a, t), world(b, t)) for t in (low, high))
            else:
                center = _point(arc["center"])
                sweep = arc["sweep_deg"]
                if type(sweep) not in (int, float) or not 0 < abs(sweep) <= 180:
                    raise RuntimeError("Boundary arc sweep must be in (0, 180] degrees")
                r = math.dist(a, center)
                if r <= EPS:
                    raise RuntimeError("Boundary arc radius must be positive")
                theta = math.radians(sweep)
                angle = math.atan2(a[1]-center[1], a[0]-center[0])

                def at(t):
                    return center[0]+r*math.cos(t), center[1]+r*math.sin(t)

                if not _near(b, at(angle+theta)):
                    raise RuntimeError("Boundary arc endpoint does not match center and sweep")
                length = r*abs(theta)
                signed += r*r*(theta-math.sin(theta))/2
                mid = at(angle+theta/2)
                arc_edges.extend((world(a, t), world(b, t), world(mid, t), length)
                                 for t in (low, high))
                cylinders.append((axis_vector, world(center, low), r, length*depth))
                for cardinal in (0, math.pi/2, math.pi, 3*math.pi/2):
                    distance = ((cardinal-angle) if theta > 0 else (angle-cardinal)) % (2*math.pi)
                    if distance <= abs(theta)+1e-12:
                        bounds.append(at(cardinal))
            a = b
        if (i == 0 and signed <= EPS) or (i != 0 and signed >= -EPS):
            raise RuntimeError("Boundary loop has wrong orientation or zero area")
        area += signed
    if not math.isfinite(area) or area <= EPS:
        raise RuntimeError("Boundary must enclose positive material area")
    faces.extend((world((0, 0), sign), world((0, 0), t), area)
                 for sign, t in ((-1, low), (1, high)))
    extent = [world(p, t) for p in bounds for t in (low, high)]
    return {"minimum": tuple(min(p[i] for p in extent) for i in range(3)),
            "maximum": tuple(max(p[i] for p in extent) for i in range(3)),
            "volume_mm3": area*depth, "edges": edges, "arc_edges": arc_edges,
            "faces": faces, "cylinders": cylinders,
            "circle_edges": circle_edges, "circle_seams": circle_seams}
