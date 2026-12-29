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
