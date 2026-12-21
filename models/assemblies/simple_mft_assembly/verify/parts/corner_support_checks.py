"""Independent edit volumes, open-space and fastener access for each hand."""
from math import dist, isclose
from cad_model_build.snapshot_batch import query

# Independent CadQuery construction: reference/m8_corner_reference.py.
VOLUME = 103559.93202487352
STATES = (
    ("foot_thickness_mm", 7, 110167.98626724671),
    ("wall_thickness_mm", 6, 109836.53078749307),
    ("arm_length_mm", 80, 104916.92927445575),
    ("long_arm_mm", 150, 104916.93205293613),
    ("fixing_x_mm", 36, 103966.12610706684),
    ("fixing_y_mm", 120, 103953.13763213344),
    ("rib_width_mm", 7, 107258.49246676298),
    ("rail_bolt_diameter_mm", 9, 103421.48454788097),
    ("screwdriver_clearance_diameter_mm", 19, 102746.00816032031),
    ("screw_seat_thickness_mm", 4.5, 103461.07056918109),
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

    samples = [
        ((20, 54, 34), (0, 0, -1), None),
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
