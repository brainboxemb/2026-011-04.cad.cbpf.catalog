"""Independent geometry and saved parameter checks for the finished block.

The volume targets come from a separately constructed CadQuery reference.
The limiting R2 rib-end volume is calculated analytically, since the
reference kernel rejected the exact radius on the nominal R2 rib.
"""

from math import isclose


def _check(body, expected, size=(142, 100, 142)):
    assert isclose(body.volume, expected, abs_tol=0.05, rel_tol=0), (
        body.volume, expected,
    )
    assert all(isclose(a, b, abs_tol=0.01, rel_tol=0)
               for a, b in zip(body.size, size, strict=True))


def _rib_walls(radius=2, pitch=10):
    return [
        {"axis": "y", "center_mm": [-70, 78 + index * pitch],
         "radius_mm": radius, "axial_interval_mm": [-18, 18],
         "sweep_deg": 180, "radial_direction": [-1, 0]}
        for index in range(3)
    ]


def _hole_walls(radius=6, pitch=100, depth=3):
    return [
        {"axis": "y", "center_mm": [x, z], "radius_mm": radius,
         "axial_interval_mm": interval, "blind_from": side}
        for x in (-pitch / 2, pitch / 2)
        for z in ((140 - pitch) / 2, (140 + pitch) / 2)
        for interval, side in (([-49, -50 + depth], "low"),
                               ([50 - depth, 49], "high"))
    ]


def test_pad_height(model):
    """The rounded raised pad remains editable."""
    _check(model.edit("pad_height_mm", 3), 1252386.8256317237,
           size=(142, 100, 143))


def test_rib_diameter(model):
    """All three ribs grow, retaining the rounded ends."""
    body = model.edit("rib_diameter_mm", 6)
    _check(body, 1252600.0609005447, size=(143, 100, 142))
    body.require_cylindrical_walls(_rib_walls(radius=3))


def test_split_width(model):
    """The rounded lower opening follows the split width."""
    _check(model.edit("split_width_mm", 10), 1246693.1570234124)


def test_front_hole_diameter(model):
    """All eight rounded hole openings follow the seed diameter."""
    body = model.edit("front_hole_diameter_mm", 14)
    _check(body, 1250682.7997290727)
    body.require_cylindrical_walls(_hole_walls(radius=7))


def test_front_hole_depth(model):
    """The eight blind bore floors follow the seed depth."""
    body = model.edit("front_hole_depth_mm", 4)
    _check(body, 1250768.9850176123)
    body.require_cylindrical_walls(_hole_walls(depth=4))


def test_rib_pitch(model):
    """The rounded ends move with each rib in the linked pattern."""
    body = model.edit("rib_pitch_mm", 12)
    _check(body, 1251673.7637020932)
    body.require_cylindrical_walls(_rib_walls(pitch=12))


def test_front_hole_pitch(model):
    """All eight rounded openings move with the rectangular pattern."""
    body = model.edit("front_hole_pitch_mm", 96)
    _check(body, 1251673.7637018461)
    body.require_cylindrical_walls(_hole_walls(pitch=96))


def test_groove_span(model):
    """The rounded seam lips move with the groove span."""
    _check(model.edit("groove_span_mm", 60), 1251660.0468871528)


def test_groove_depth(model):
    """The rounded seams follow the groove depth."""
    _check(model.edit("groove_depth_mm", 4), 1250998.3780428788)
