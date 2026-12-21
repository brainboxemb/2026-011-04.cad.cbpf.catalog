"""Independent prismatic volume, edit and access checks for both handed supports."""
from math import dist, isclose, pi
from cad_model_build.snapshot_batch import query


def expected_volume(p):
    # The wall, two constant-width webs, pad and foot are disjoint prisms.
    length, wall, foot = (p[k] for k in ("length_mm", "wall_thickness_mm", "foot_thickness_mm"))
    pad, rib, y = (p[k] for k in ("pad_width_mm", "rib_width_mm", "fixing_y_mm"))
    height = 27 + foot
    web_length = y - pad/2 - wall
    stock = height*(length*wall + 2*rib*web_length + pad*pad) + length*18*foot
    rail = 2*pi*(p["rail_bolt_diameter_mm"]/2)**2*wall
    seat = p["screw_seat_thickness_mm"]
    access = pi*(p["screwdriver_clearance_diameter_mm"]/2)**2*(height-seat)
    shaft = pi*(p["mft_screw_diameter_mm"]/2)**2*seat
    return stock-rail-access-shaft


def check_edits_and_access(model):
    nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
    edits = []
    for name, value in (
        ("foot_thickness_mm", 7), ("wall_thickness_mm", 6),
        ("fixing_y_mm", 121), ("fixing_x_mm", nominal["fixing_x_mm"]+2),
        ("rib_width_mm", 7), ("length_mm", 130),
        ("rail_bolt_diameter_mm", 9), ("screwdriver_clearance_diameter_mm", 19),
    ):
        edits.extend(((name, value), (name, nominal[name])))
    current = dict(nominal)
    for (name, value), body in zip(edits, model.edit_sequence(tuple(edits)), strict=True):
        current[name] = value
        assert isclose(body.volume, expected_volume(current), rel_tol=0,
                       abs_tol=model.contract["tolerance_mm3"])
        for actual, wanted in (
            (body.minimum, (0, -18, 0)),
            (body.maximum, (current["length_mm"],
                            current["fixing_y_mm"]+current["pad_width_mm"]/2,
                            27+current["foot_thickness_mm"])),
        ):
            assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                       for a, b in zip(actual, wanted, strict=True))
        body.require_presentation(model.contract["presentation"])

    # After restoring the nominal state, observe open web space and tool access.
    x = nominal["fixing_x_mm"]
    mid = (62.5+x)/2
    rays = [
        {"origin": [mid, 54, 34], "dir": [0, 0, -1]},
        {"origin": [x, 118, -1], "dir": [0, 0, 1]},
        {"origin": [x+7, 118, -1], "dir": [0, 0, 1]},
        {"origin": [12.5, 134, 19.5], "dir": [0, -1, 0]},
        {"origin": [112.5, 134, 19.5], "dir": [0, -1, 0]},
        {"origin": [62.5, -9, 34], "dir": [0, 0, -1]},
    ]
    expected = [None, None, (x+7, 118, 28), None, None, (62.5, -9, 6)]
    result = query(body.backend, "view.pick", {
        "rays": rays, "bodies": [body.body["name"]], "clouds": False,
    })
    assert result["frame"] == "rays" and not result.get("warnings")
    for hit, point in zip(result["hits"], expected, strict=True):
        if point is None:
            assert hit is None
        else:
            assert hit is not None and dist(hit["point"], point) <= body.tolerance
    body.observations.append({"kind": "open_frame_and_tool_access", "rays": rays,
                              "expected_points_mm": expected, "hits": result["hits"]})
