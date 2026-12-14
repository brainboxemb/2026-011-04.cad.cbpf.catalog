"""Independent width and thickness checks for the rounded base panel."""
from math import isclose, pi


def test_base_dimensions(model):
    nominal = {key: row["value"] for key, row in model.contract["parameters"].items()}
    dims = dict(nominal)
    states = (
        {"width_mm": 420},
        {"depth_mm": 371, "thickness_mm": 14},
        nominal,
    )
    for change, body in zip(states, model.edit_sequence(states), strict=True):
        dims.update(change)
        w, d, t = (dims[key] for key in ("width_mm", "depth_mm", "thickness_mm"))
        area = w * d - (4 - pi)  # Four R1 corner rounds.
        for actual, expected in zip(body.size, (w, d, t), strict=True):
            assert isclose(actual, expected, abs_tol=model.contract["tolerance_mm"], rel_tol=0)
        assert isclose(body.volume, area * t, abs_tol=model.contract["tolerance_mm3"], rel_tol=0)
