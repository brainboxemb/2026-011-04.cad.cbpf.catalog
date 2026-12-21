"""Independent edit volumes, open-space and fastener access for each hand."""
from math import dist, isclose
from cad_model_build.snapshot_batch import query

# Independent CadQuery construction: reference/m8_corner_reference.py.
VOLUME = 106440.77072947191
STATES = (
    ("foot_thickness_mm", 7, 113136.49499615996),
    ("wall_thickness_mm", 6, 112525.82858097936),
    ("arm_length_mm", 80, 107797.77072947197),
    ("long_arm_mm", 150, 107797.77072947183),
    ("fixing_x_mm", 36, 107220.26730748058),
    ("fixing_y_mm", 120, 106834.21072947186),
    ("rib_width_mm", 7, 110602.61072947191),
    ("rail_bolt_diameter_mm", 9, 106302.32074122831),
    ("screwdriver_clearance_diameter_mm", 19, 105626.8469047798),
    ("screw_seat_thickness_mm", 4.5, 106341.90873565417),
)


def check_corner(model):
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    rear = model.contract["bodies"][0]["maximum"][0] == 145

    def hand(point):
        return (point[1], point[0], point[2]) if rear else point

    edits, volumes = [], []
    for name, value, volume in STATES:
        edits.extend(((name, value), (name, nominal[name])))
        volumes.extend((volume, VOLUME))
    current = dict(nominal)
    for (name, value), body, volume in zip(
        edits, model.edit_sequence(tuple(edits)), volumes, strict=True,
    ):
        current[name] = value
        assert isclose(body.volume, volume, rel_tol=0,
                       abs_tol=model.contract["tolerance_mm3"]), (
            name, value, body.volume, volume)
        maximum = hand((current["arm_length_mm"], current["long_arm_mm"],
                        27+current["foot_thickness_mm"]))
        for actual, wanted in ((body.minimum, (-18, -18, 0)), (body.maximum, maximum)):
            assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                       for a, b in zip(actual, wanted, strict=True)), (name, value, actual, wanted)
        body.require_presentation(model.contract["presentation"])

    # A distant web is allowed beyond the local 26 mm clearance cylinder.
    # Check both directions through the wall, plus four shaft-radius witnesses.
    clearance_rays = []
    for axis in (0, 1):
        transverse = 1-axis
        for station in (12.5, 62.5):
            for lateral, vertical in ((0, 0), (4, 0), (-4, 0), (0, 4), (0, -4)):
                for start, direction in ((-1, 1), (25, -1)):
                    origin = [0, 0, 19.5+vertical]
                    origin[axis] = start
                    origin[transverse] = station+lateral
                    vector = [0, 0, 0]
                    vector[axis] = direction
                    clearance_rays.append({"origin": hand(origin), "dir": hand(vector)})
    result = query(body.backend, "view.pick", {
        "rays": clearance_rays, "bodies": [body.body["name"]], "clouds": False,
    })
    assert result["frame"] == "rays" and not result.get("warnings")
    assert len(result["hits"]) == len(clearance_rays)
    for ray, hit in zip(clearance_rays, result["hits"], strict=True):
        assert hit is None or dist(hit["point"], ray["origin"]) >= 26-body.tolerance, (ray, hit)
    body.observations.append({"kind": "local_rail_bore_clearance", "length_mm": 26,
                              "rays": clearance_rays, "hits": result["hits"]})

    samples = [
        ((20, 54, 34), (0, 0, -1), None),
        ((12, 90, 34), (0, 0, -1), None),
        ((12, 102, 34), (0, 0, -1), (12, 102, 33)),
        ((12, 115, 34), (0, 0, -1), None),
        ((34, 118, -1), (0, 0, 1), None),
        ((41, 118, -1), (0, 0, 1), (41, 118, 28)),
        ((43.2, 118, -1), (0, 0, 1), (43.2, 118, 0.2)),
        ((38.45, 118, 34), (0, 0, -1), (38.45, 118, 32.8)),
        ((12.5, 25, 19.5), (0, -1, 0), None),
        ((62.5, 25, 19.5), (0, -1, 0), None),
        ((25, 12.5, 19.5), (-1, 0, 0), None),
        ((25, 62.5, 19.5), (-1, 0, 0), None),
        ((37.5, -9, 34), (0, 0, -1), (37.5, -9, 6)),
        ((-9, 85, 34), (0, 0, -1), (-9, 85, 6)),
    ]
    rays = [{"origin": hand(origin), "dir": hand(direction)}
            for origin, direction, point in samples]
    expected = [None if point is None else hand(point) for _, _, point in samples]
    result = query(body.backend, "view.pick", {
        "rays": rays, "bodies": [body.body["name"]], "clouds": False,
    })
    assert result["frame"] == "rays" and not result.get("warnings")
    for hit, point in zip(result["hits"], expected, strict=True):
        if point is None:
            assert hit is None, (hit, point)
        else:
            assert hit is not None and dist(hit["point"], point) <= body.tolerance, (hit, point)
    body.observations.append({"kind": "corner_open_frame_access", "rays": rays,
                              "expected_points_mm": expected, "hits": result["hits"]})
