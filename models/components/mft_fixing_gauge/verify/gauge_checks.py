"""Verify the locating datums and plate, independently of the gauge source."""

from math import dist
from cad_model_build.snapshot_batch import query


def check_fit_datums(model):
    body = model.nominal()
    hand = 1 if body.minimum[0] > -10 else -1
    rays = [
        {"origin": [hand*10, 80, 6], "dir": [-hand, 0, 0]},
        {"origin": [hand*50, 10, 6], "dir": [0, -1, 0]},
        {"origin": [hand*20, 80, 11], "dir": [0, 0, -1]},
        {"origin": [hand*5, 5, 11], "dir": [0, 0, -1]},
        {"origin": [hand*20, 20, 11], "dir": [0, 0, -1]},
    ]
    expected = [(0, 80, 6), (hand*50, 0, 6), (hand*20, 80, 2),
                None, (hand*20, 20, 2)]
    result = query(body.backend, "view.pick", {
        "rays": rays, "bodies": [body.body["name"]], "clouds": False,
    })
    assert result["frame"] == "rays" and not result.get("warnings")
    for hit, point in zip(result["hits"], expected, strict=True):
        if point is None:
            assert hit is None
        else:
            assert hit is not None
            assert dist(hit["point"], point) <= body.tolerance
    body.observations.append({"kind": "fit_datums", "rays": rays,
                              "expected_points_mm": expected, "hits": result["hits"]})
