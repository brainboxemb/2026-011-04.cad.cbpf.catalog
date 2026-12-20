"""Independent checks for the locating pads, open frame and viewing cross."""

from math import dist, sqrt
from cad_model_build.snapshot_batch import query


def check_fit_datums(model):
    body = model.nominal()
    hand = 1 if body.minimum[0] > -10 else -1
    rays, expected = [], []

    def ray(origin, direction, point):
        rays.append({"origin": [hand*origin[0], *origin[1:]],
                     "dir": [hand*direction[0], *direction[1:]]})
        expected.append(None if point is None else (hand*point[0], *point[1:]))

    # Both side pads, the gap, and the unchanged short locating lip.
    for y in (44, 144):
        ray((10, y, 6), (-1, 0, 0), (0, y, 6))
    ray((10, 80, 6), (-1, 0, 0), None)
    ray((50, 10, 6), (0, -1, 0), (50, 0, 6))

    def vertical(x, y, solid):
        ray((x, y, 11), (0, 0, -1), (x, y, 2) if solid else None)

    # Window boundaries, retained frame, and the corner relief.
    for x, y in ((36, 77), (10.2, 80), (61.8, 80),
                 (36, 40.2), (36, 113.8), (5, 5)):
        vertical(x, y, False)
    for x, y in ((9.8, 80), (62.2, 80), (36, 39.8),
                 (36, 114.2), (20, 20)):
        vertical(x, y, True)

    # All four slot arms, their 2 mm widths and 24 mm end-to-end span.
    for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        vertical(52+11.8*sx, 136+11.8*sy, False)
        vertical(52+12.2*sx, 136+12.2*sy, True)
        for side in (-1, 1):
            vertical(52+8*sx+0.8*side*sy, 136+8*sy+0.8*side*sx, False)
            vertical(52+8*sx+1.2*side*sy, 136+8*sy+1.2*side*sx, True)

    # The circular quadrants are still the original 8.5 mm diameter.
    for sx in (-1, 1):
        for sy in (-1, 1):
            dx, dy = sx/sqrt(2), sy/sqrt(2)
            ray((52, 136, 1), (dx, dy, 0),
                (52+4.25*dx, 136+4.25*dy, 1))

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
