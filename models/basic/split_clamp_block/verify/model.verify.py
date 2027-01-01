from math import asin, isclose, pi, sqrt


def _volume(body, expected):
    assert isclose(body.volume, expected, abs_tol=0.05, rel_tol=0)


def test_pad_height(model):
    """The raised pad gains one stadium cross-section per added mm."""
    body = model.edit("pad_height_mm", 3)
    _volume(body, model.contract["bodies"][0]["volume_mm3"] + 32*16 + pi*64)
    assert isclose(body.size[2], 143, abs_tol=0.01, rel_tol=0)


def test_rib_diameter(model):
    """All three half-embedded ribs follow the diameter."""
    body = model.edit("rib_diameter_mm", 6)
    _volume(body, model.contract["bodies"][0]["volume_mm3"] + 3*pi*(9-4)*40/2)
    assert isclose(body.size[0], 143, abs_tol=0.01, rel_tol=0)


def test_split_width(model):
    """The split removes only material between the bore and the bottom."""
    def opening(half_width):
        return (2*half_width*70 - half_width*sqrt(45**2-half_width**2)
                - 45**2*asin(half_width/45))
    body = model.edit("split_width_mm", 10)
    _volume(body, model.contract["bodies"][0]["volume_mm3"]
            - (opening(5)-opening(4))*100)


def test_front_hole_diameter(model):
    """All eight shallow holes follow the seed diameter."""
    body = model.edit("front_hole_diameter_mm", 14)
    _volume(body, model.contract["bodies"][0]["volume_mm3"]
            - 8 * pi * (7**2 - 6**2) * 3)


def test_front_hole_depth(model):
    """The mirrored cut follows the same depth as the original."""
    body = model.edit("front_hole_depth_mm", 4)
    _volume(body, model.contract["bodies"][0]["volume_mm3"] - 8 * pi * 6**2)
