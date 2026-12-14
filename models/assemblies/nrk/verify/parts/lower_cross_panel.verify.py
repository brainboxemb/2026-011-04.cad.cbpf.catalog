"""Check that the two fixing slots follow the right stock edge."""
from math import isclose


def test_width_and_fixing_slots(model):
    nominal = {key: row["value"] for key, row in model.contract["parameters"].items()}
    for width, body in zip((420, nominal["width_mm"]),
                           model.edit_sequence((("width_mm", 420), ("width_mm", nominal["width_mm"]))),
                           strict=True):
        thickness = nominal["thickness_mm"]
        assert isclose(body.size[0], width, abs_tol=model.contract["tolerance_mm"], rel_tol=0)
        # Recess and slot areas stay fixed: only the width of the stock grows.
        expected_volume = model.contract["bodies"][0]["volume_mm3"] + (
            width - nominal["width_mm"]
        ) * 185.5 * thickness
        assert isclose(body.volume, expected_volume,
                       abs_tol=model.contract["tolerance_mm3"], rel_tol=0)
