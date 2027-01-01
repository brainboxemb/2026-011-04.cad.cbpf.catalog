from math import isclose, pi


def _check_volume(model, body, delta):
    nominal = model.contract["bodies"][0]["volume_mm3"]
    assert isclose(body.volume, nominal + delta, abs_tol=0.05, rel_tol=0)


def test_mount_diameter(model):
    """Both mirrored mounting holes follow the original diameter."""
    body = model.edit("mount_diameter_mm", 44)
    _check_volume(model, body, -2 * pi * (22**2 - 21**2) * 32)
    body.require_cylindrical_walls([
        {"center_mm": [0, -100], "radius_mm": 22,
         "z_interval_mm": [0, 32], "through": True},
        {"center_mm": [0, 100], "radius_mm": 22,
         "z_interval_mm": [0, 32], "through": True},
    ])


def test_mount_pitch(model):
    """Increasing the pitch lengthens both ears and moves both bores."""
    body = model.edit("mount_pitch_mm", 202)
    _check_volume(model, body, 2 * 84 * 32)
    assert isclose(body.size[1], 286, abs_tol=0.01, rel_tol=0)
    body.require_cylindrical_walls([
        {"center_mm": [0, -101], "radius_mm": 21,
         "z_interval_mm": [0, 32], "through": True},
        {"center_mm": [0, 101], "radius_mm": 21,
         "z_interval_mm": [0, 32], "through": True},
    ])


def test_bore_diameter(model):
    """The central bore crosses 48 mm of base and 10 mm of upper jaw."""
    body = model.edit("bore_diameter_mm", 34)
    _check_volume(model, body, -pi * (17**2 - 16**2) * 58)


def test_counterbore_diameter(model):
    """Only the upper 22 mm of the coaxial opening becomes wider."""
    body = model.edit("counterbore_diameter_mm", 56)
    _check_volume(model, body, -pi * (28**2 - 27**2) * 22)


def test_counterbore_depth(model):
    """A deeper counterbore removes the additional annular material."""
    body = model.edit("counterbore_depth_mm", 24)
    _check_volume(model, body, -pi * (27**2 - 16**2) * 2)
