"""Independent reference volume, edit and access checks for both handed supports."""
from math import dist, isclose
from cad_model_build.snapshot_batch import query


# CadQuery 2.8 independent rounded-profile, bevel and cylindrical/conical-cut
# reference; see reference/finished_support_reference.py.
VOLUMES = {
    35: (94152.32520618026, 98849.39481555863, 97769.61428708585,
         95331.25282557795, 94151.27791908408, 100622.88520618025,
         95512.19566817263, 94083.10021205845, 93338.40138148825),
    90: (94152.32520618025, 98849.39481555855, 97769.61428708589,
         95331.25282557803, 94153.43115087139, 100622.88520618026,
         95509.32520618026, 94083.10021205846, 93338.4013814883),
}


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
    base, *changed = VOLUMES[nominal["fixing_x_mm"]]
    volumes = [v for edited in changed for v in (edited, base)]
    for (name, value), body, expected_volume in zip(
        edits, model.edit_sequence(tuple(edits)), volumes, strict=True,
    ):
        current[name] = value
        assert isclose(body.volume, expected_volume, rel_tol=0,
                       abs_tol=model.contract["tolerance_mm3"]), (name, value, body.volume, expected_volume)
        for actual, wanted in (
            (body.minimum, (0, -18, 0)),
            (body.maximum, (current["length_mm"],
                            current["fixing_y_mm"]+current["pad_width_mm"]/2,
                            27+current["foot_thickness_mm"])),
        ):
            assert all(isclose(a, b, rel_tol=0, abs_tol=body.tolerance)
                       for a, b in zip(actual, wanted, strict=True)), (name, value, actual, wanted)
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
        {"origin": [12.5+4.45, -1, 19.5], "dir": [0, 1, 0]},
        {"origin": [112.5+4.45, 134, 19.5], "dir": [0, -1, 0]},
        {"origin": [x+9.2, 118, -1], "dir": [0, 0, 1]},
        {"origin": [x+4.45, 118, 34], "dir": [0, 0, -1]},
    ]
    expected = [None, None, (x+7, 118, 28), None, None, (62.5, -9, 6),
                (12.5+4.45, 0.2, 19.5), (112.5+4.45, 4.8, 19.5),
                (x+9.2, 118, 0.2), (x+4.45, 118, 32.8)]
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
