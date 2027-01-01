"""Shared native cylindrical face and accessible bore-depth verification."""
from __future__ import annotations

from math import hypot, isclose, pi

from .snapshot_batch import query as _query


def _wall_frame(wall: dict) -> tuple[int, list[int], list[float]]:
    """Accept the original Z contract and explicit cardinal cylinder axes."""
    axis = {"x": 0, "y": 1, "z": 2}[wall.get("axis", "z")]
    transverse = [i for i in range(3) if i != axis]
    interval = wall.get("axial_interval_mm", wall.get("z_interval_mm"))
    return axis, transverse, interval


def _verify_cylindrical_walls(backend, bodies: list[dict], expected: list[dict],
                              tolerance: float, *, faces=None) -> list:
    """Check cylindrical surface geometry and axial clearance on one body."""
    if len(bodies) != 1:
        raise RuntimeError("Cylindrical wall verification requires one body")
    body = bodies[0]["name"]
    if faces is None:
        faces = _query(backend, "model.faces", {"body": body})["faces"]
    observed = verify_cylindrical_walls(faces, expected, tolerance)
    ray_checks = []
    rays = []
    for wall, observation in zip(expected, observed, strict=True):
        through = wall.get("through", False)
        blind = wall.get("blind_from")
        if type(through) is not bool or (blind is not None
                and (blind not in ("low", "high") or through)):
            raise RuntimeError("Invalid cylindrical bore access contract")
        if not through and blind is None:
            continue
        axis, transverse, (low, high) = _wall_frame(wall)
        # Rays are unbounded; the declared entry must be accessible from outside.
        origin = [0, 0, 0]
        for i, coord in zip(transverse, wall["center_mm"], strict=True):
            origin[i] = coord
        if through:
            entries = ((high + 1, -1, None), (low - 1, 1, None))
        elif blind == "high":
            entries = ((high + 1, -1, low),)
        else:
            entries = ((low - 1, 1, high),)
        for axial, sign, floor in entries:
            point = list(origin)
            point[axis] = axial
            direction = [0, 0, 0]
            direction[axis] = sign
            rays.append({"origin": point, "dir": direction})
            target = None
            if floor is not None:
                target = list(origin)
                target[axis] = floor
            ray_checks.append((wall, observation, target))
    if rays:
        result = _query(backend, "view.pick", {"rays": rays, "bodies": [body],
                                              "clouds": False})
        hits = result.get("hits")
        label = ("open through bore" if all(target is None for _, _, target in ray_checks)
                 else "cylindrical bore")
        if (result.get("frame") != "rays" or result.get("warnings")
                or not isinstance(hits, list) or len(hits) != len(rays)):
            raise RuntimeError(f"Expected {label} ray batch of {len(rays)}, got {result}")
        for (wall, observation, target), hit in zip(ray_checks, hits, strict=True):
            if target is None:
                if hit is not None:
                    raise RuntimeError(f"Expected open through bore at {wall['center_mm']}, got {hit}")
            else:
                point = hit.get("point") if isinstance(hit, dict) else None
                if (not isinstance(point, list) or len(point) != 3
                        or not all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
                                   for a, b in zip(point, target, strict=True))):
                    raise RuntimeError(f"Expected blind bore floor at {target}, got {hit}")
                observation["floor_hit_mm"] = point
        for (_, observation, _), ray, hit in zip(ray_checks, rays, hits, strict=True):
            observation.setdefault("bore_rays", []).append({**ray, "hit": hit})
    return observed


def verify_cylindrical_walls(faces: list[dict], expected: list[dict],
                             tolerance: float) -> list:
    """Check cardinal cylindrical walls, including partial and split surfaces.

    center_mm lists coordinates on the two transverse axes in XYZ order.
    sweep_deg defaults to 360; radial_direction optionally pins the angular
    midpoint of a partial cylinder. Use the direction of the transverse
    centroid rather than its magnitude: native face centroids can be sampled.
    """
    observed = []
    for wall in expected:
        radius = wall["radius_mm"]
        center = wall["center_mm"]
        axis, transverse, (low, high) = _wall_frame(wall)
        direction = [int(i == axis) for i in range(3)]
        matches = []
        for face in faces:
            cylinder = face.get("cylinder")
            if not cylinder:
                continue
            if (isclose(cylinder["radius"], radius, rel_tol=0, abs_tol=tolerance)
                    and all(isclose(cylinder["origin"][i], b, rel_tol=0, abs_tol=tolerance)
                            for i, b in zip(transverse, center, strict=True))
                    and all(isclose(a, b, rel_tol=0, abs_tol=tolerance)
                            for a, b in zip(map(abs, cylinder["axis"]),
                                            direction, strict=True))):
                matches.append(face)
        # Separate disjoint intervals on the same axis before comparing areas.
        # Reject any face that cannot be assigned uniquely to a declared interval.
        intervals = [_wall_frame(other)[2] for other in expected
                     if _wall_frame(other)[0] == axis
                     and other["center_mm"] == center
                     and other["radius_mm"] == radius]
        if len(intervals) > 1:
            for face in matches:
                position = face["centroid"][axis]
                owners = [interval for interval in intervals
                          if interval[0] <= position <= interval[1]]
                if len(owners) != 1:
                    raise RuntimeError("Ambiguous or unexpected coaxial wall interval")
            matches = [face for face in matches
                       if low <= face["centroid"][axis] <= high]
        area = sum(face["area"] for face in matches)
        wanted_area = 2 * pi * radius * (high - low) * wall.get("sweep_deg", 360) / 360
        if not matches or not isclose(area, wanted_area, rel_tol=1e-7, abs_tol=0.01):
            raise RuntimeError(
                f"Expected cylindrical wall at {center}, radius {radius}, "
                f"area {wanted_area}, got {area}"
            )
        centroid = [sum(face["area"] * face["centroid"][i] for face in matches) / area
                    for i in range(3)]
        axial_center = centroid[axis]
        if not isclose(axial_center, (low + high) / 2, rel_tol=0,
                       abs_tol=wall.get("axial_centroid_tolerance_mm", tolerance)):
            raise RuntimeError(f"Incorrect cylindrical wall axial center: {axial_center}")
        if "radial_direction" in wall:
            radial = [centroid[i] - c for i, c in zip(transverse, center, strict=True)]
            length = hypot(*radial)
            if length <= tolerance or not all(
                isclose(a / length, b, rel_tol=0, abs_tol=tolerance)
                for a, b in zip(radial, wall["radial_direction"], strict=True)
            ):
                raise RuntimeError(f"Incorrect cylindrical wall angular direction: {centroid}")
        # Preserve every matched face: an aggregate alone can hide variation
        # between split surfaces. All checks above use the original limits.
        actual_faces = [
            {"center_mm": [face["cylinder"]["origin"][i] for i in transverse],
             "radius_mm": face["cylinder"]["radius"],
             "axis_vector": face["cylinder"]["axis"],
             "area_mm2": face["area"], "centroid_mm": face["centroid"]}
            for face in matches
        ]
        actual_center = [
            sum(face["area_mm2"] * face["center_mm"][i] for face in actual_faces) / area
            for i in range(2)
        ]
        actual_radius = sum(face["area_mm2"] * face["radius_mm"]
                            for face in actual_faces) / area
        observed.append({"center_mm": actual_center, "radius_mm": actual_radius,
                         "axis": wall.get("axis", "z"), "area_mm2": area,
                         "axial_center_mm": axial_center, "centroid_mm": centroid,
                         "faces": actual_faces, "expected": dict(wall),
                         "expected_area_mm2": wanted_area,
                         "limits": {
                             "radius_mm": tolerance, "center_mm": tolerance,
                             "axis_component": tolerance,
                             "area_absolute_mm2": 0.01, "area_relative": 1e-7,
                             "axial_centroid_mm": wall.get(
                                 "axial_centroid_tolerance_mm", tolerance),
                             **({"radial_direction_component": tolerance}
                                if "radial_direction" in wall else {}),
                             **({"bore_floor_mm": tolerance}
                                if wall.get("blind_from") is not None else {}),
                         }})
    return observed

