from math import isclose, pi


def test_base_width(model):
    """A wider base adds plate material without moving the two ears."""
    p = model.contract["parameters"]
    nominal = model.contract["bodies"][0]["volume_mm3"]
    body = model.edit("base_width_mm", 64)
    delta = (64 - p["base_width_mm"]["value"]) * 24 * 8
    assert isclose(body.volume, nominal + delta, abs_tol=0.05, rel_tol=0)
    assert isclose(body.size[0], 64, abs_tol=0.01, rel_tol=0)


def test_mount_diameter(model):
    """Changing the two mounting bores changes only the removed plate volume."""
    nominal = model.contract["bodies"][0]["volume_mm3"]
    body = model.edit("mount_diameter_mm", 10)
    delta = 2 * pi * (5**2 - 4.5**2) * 8
    assert isclose(body.volume, nominal - delta, abs_tol=0.05, rel_tol=0)


def test_pin_diameter(model):
    """A wider pin bore also shortens the two intersecting small bores."""
    nominal = model.contract["bodies"][0]["volume_mm3"]
    body = model.edit("pin_diameter_mm", 9)
    # Independent integral of the intersection with the two small bores.
    assert isclose(body.volume, nominal - 153.0366233018, abs_tol=0.05, rel_tol=0)


def test_small_bore(model):
    """Widen the two communicating bores without changing the pin diameter."""
    nominal = model.contract["bodies"][0]["volume_mm3"]
    body = model.edit("small_bore_mm", 4)
    assert isclose(body.volume, nominal - 211.1520056820, abs_tol=0.05, rel_tol=0)


def test_mount_offset(model):
    """Moving the original circle moves its mirrored copy symmetrically."""
    body = model.edit("mount_offset_mm", 23)
    assert isclose(
        body.volume, model.contract["bodies"][0]["volume_mm3"],
        abs_tol=0.05, rel_tol=0,
    )
    body.require_cylindrical_walls([
        {"center_mm": [-23, 0], "radius_mm": 4.5,
         "z_interval_mm": [0, 8], "through": True},
        {"center_mm": [23, 0], "radius_mm": 4.5,
         "z_interval_mm": [0, 8], "through": True},
    ])
