"""Check that the two fixing slots follow the right stock edge."""
from math import isclose


def test_width_and_fixing_slots(model):
    nominal = {key: row["value"] for key, row in model.contract["parameters"].items()}
    for width, body in zip((420, nominal["width_mm"]),
                           model.edit_sequence((("width_mm", 420), ("width_mm", nominal["width_mm"]))),
                           strict=True):
        thickness = nominal["thickness_mm"]
        assert isclose(body.size[0], width, abs_tol=model.contract["tolerance_mm"], rel_tol=0), (
            f"Stock width: expected {width}, measured {body.size[0]}"
        )
        # Recess and slot areas stay fixed: only the width of the stock grows.
        expected_volume = model.contract["bodies"][0]["volume_mm3"] + (
            width - nominal["width_mm"]
        ) * 185.5 * thickness
        # A volume check alone cannot distinguish displaced slots. Check each
        # semicircular wall, axial extent, and its open through axis.
        centers = [(width / 2 - offset, y)
                   for y in (-61.5, 13.5) for offset in (71, 19)]
        walls = [{"center_mm": list(center), "radius_mm": 4,
                  "z_interval_mm": [-thickness / 2, thickness / 2],
                  "sweep_deg": 180, "through": True}
                 for center in centers]
        body.require_cylindrical_walls(
            walls, holes={"radius_mm": 4, "centers": centers}
        )
        assert isclose(body.volume, expected_volume,
                       abs_tol=model.contract["tolerance_mm3"], rel_tol=0), (
            f"Width {width}: expected volume {expected_volume:.9f} mm³, "
            f"measured {body.volume:.9f} mm³"
        )
