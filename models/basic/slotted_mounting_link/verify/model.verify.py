from math import isclose, pi


def test_rim_offset(model):
    """The rim grows outwards while the slot and overall envelope stay fixed."""
    nominal = model.contract["bodies"][0]["volume_mm3"]
    body = model.edit("rim_offset_mm", 2.5)
    delta = 3 * (14 + pi * (5.5**2 - 5**2))
    assert isclose(body.volume, nominal + delta, abs_tol=0.02, rel_tol=0)
    assert all(
        isclose(actual, expected, abs_tol=0.01, rel_tol=0)
        for actual, expected in zip(body.size, (52, 20, 20))
    )


def test_slot_width(model):
    """Widen the opening while maintaining the 2 mm rim width."""
    nominal = model.contract["bodies"][0]["volume_mm3"]
    body = model.edit("slot_width_mm", 8)
    delta = 3 * (28 + pi * (6**2 - 5**2)) - 11 * (28 + pi * (4**2 - 3**2))
    assert isclose(body.volume, nominal + delta, abs_tol=0.02, rel_tol=0)
