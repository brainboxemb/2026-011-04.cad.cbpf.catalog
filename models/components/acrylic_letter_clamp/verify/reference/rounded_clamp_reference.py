"""Independent nominal reference for two/three guides; CadQuery and fontTools."""
import math

import cadquery as cq
from fontTools.ttLib import TTFont


def drafted_dovetail(x0, x1, bottom, top, upper_half, y, ratio):
    """Intersect the two outward-offset flanks with fixed horizontal caps."""
    def wire(x):
        delta = abs(x - x0) * ratio
        z0, z1 = bottom, top
        intercept = upper_half + 0.5 * top + delta * math.sqrt(1.25)
        a, b = intercept - 0.5 * z1, intercept - 0.5 * z0
        return (cq.Workplane("YZ", origin=(x, y, 0))
                .polyline([(-b, z0), (b, z0), (a, z1), (-a, z1)])
                .close().val())
    return cq.Solid.makeLoft([wire(x0), wire(x1)], ruled=True)


def frame(count, ratio=0.1, land=0.5):
    section = [
        (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
        (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
        (-30.2, 5.2), (-30.2, 10), (30.2, 10), (30.2, 5.2),
        (30, 4.7), (30, 3.2), (30.2, 2.7), (30.2, -0.2),
        (26, -0.2), (26, -1.7), (27, -3.2), (33.2, -3.2),
        (33.2, 13), (-33.2, 13),
    ]
    solid = cq.Workplane("XZ").polyline(section).close().extrude(28, both=True).edges().fillet(0.2)
    # Compact X and four local retaining pads.
    offset = 3 * math.sqrt(2)
    side = [(offset, 0), (10, -7), (24, -7), (24, 7), (10, 7)]
    end = [(0, offset), (10, 13), (24, 13), (24, 29),
           (-24, 29), (-24, 13), (-10, 13)]
    for points in (side, [(-x, y) for x, y in side],
                   end, [(x, -y) for x, y in end]):
        wire = cq.Workplane("XY").polyline(points).close().val()
        rounded = wire.fillet2D(0.2, wire.Vertices())
        tool = cq.Solid.extrudeLinear(rounded, [], cq.Vector(0, 0, 4))
        solid = solid.cut(tool.translate((0, 0, 10)))
    for center, length in ((0, 12), (23, 18), (-23, 18)):
        notch = cq.Workplane("XY", origin=(0, center, -4)).rect(70, length)
        solid = solid.cut(notch.extrude(11))
    for i in range(count):
        y = (i - (count - 1) / 2) * 20 * (2 if count == 2 else 1)
        for sign in (-1, 1):
            solid = solid.cut(drafted_dovetail(sign * 34.2, sign * 22, 9.9, 14, 2.1, y, ratio))
            # Independent cut of the upper vertical land.
            a = 2.1 + 0.5 * (1 + land)
            b = a + 12.2 * ratio * math.sqrt(1.25)
            points = [(sign * 34.2, y - a), (sign * 34.2, y + a),
                      (sign * 22, y + b), (sign * 22, y - b)]
            relief = cq.Workplane("XY", origin=(0, 0, 13 - land)).polyline(points).close().extrude(1 + land)
            solid = solid.cut(relief)
    return solid


def drafted_key(y, ratio, land):
    """Independently intersect offset flank, shoulder and neck lines."""
    def wire(x):
        d = (33.2 - x) * ratio
        top, bottom = 13.5, 10.2
        seed_neck = 2.0 + 0.5 * (1 + land)
        seed_shoulder = 13 - 1.5 * land
        half = seed_neck + d
        shoulder = seed_shoulder + 2 * d * (math.sqrt(1.25) - 1)
        foot = seed_neck + 0.5 * (seed_shoulder - bottom) + d * math.sqrt(1.25)
        return (cq.Workplane("YZ", origin=(x, y, 0))
                .polyline([(-foot, bottom), (foot, bottom), (half, shoulder),
                           (half, top), (-half, top), (-half, shoulder)])
                .close().val())
    return cq.Solid.makeLoft([wire(33.2), wire(24)], ruled=True)


def jaw(count, ratio=0.1, land=0.5):
    section = [(30.2, 13), (33.2, 13), (33.2, 18.2),
               (28, 18.2), (28, 16.2), (30.2, 16.2)]
    arm = cq.Workplane("XZ").polyline(section).close().extrude(27, both=True).edges().fillet(0.2)
    for i in range(count):
        y = (i - (count - 1) / 2) * 20 * (2 if count == 2 else 1)
        arm = arm.union(drafted_key(y, ratio, land))
    trim = cq.Workplane("XY", origin=(15.1, 0, 13)).rect(30.2, 54).extrude(3)
    return arm.cut(trim)


def letter():
    font = TTFont("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    glyph = font["glyf"]["H"]
    points, ends, _ = glyph.getCoordinates(font["glyf"])
    assert len(ends) == 1
    x0, x1, y0, y1 = glyph.xMin, glyph.xMax, glyph.yMin, glyph.yMax
    scale = 60 / (y1 - y0)
    poly = [(-(y - (y0 + y1) / 2) * scale, (x - (x0 + x1) / 2) * scale)
            for x, y in points]
    return cq.Workplane("XY", origin=(0, 0, 13)).polyline(poly).close().extrude(3)


def check(count, ratio, land):
    """Check independent closure, clearances and sampled jaw insertion."""
    assert 9.9 < 10
    for x in (24, 33.2):
        socket_half = 2.1 + 0.5 * (1 + land) + (34.2 - x) * ratio * math.sqrt(1.25)
        key_half = 2.0 + 0.5 * (1 + land) + (33.2 - x) * ratio
        shoulder = 13 - 1.5 * land + 2 * (33.2 - x) * ratio * (math.sqrt(1.25) - 1)
        assert socket_half - key_half >= 0.2
        assert shoulder <= 13 - land
    assert math.isclose(10.2 - 10, 0.2, abs_tol=1e-10)
    base = frame(count, ratio, land)
    right = jaw(count, ratio, land)
    left = right.rotate((0, 0, 0), (0, 0, 1), 180)
    wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
    parts = [("frame", base), ("right", right), ("left", left),
             ("wood", wood), ("letter", letter())]
    print("count", count, "ratio", ratio, "land", land)
    for name, part in parts:
        shape = part.val()
        bounds = shape.BoundingBox()
        assert shape.isValid() and len(part.solids().vals()) == 1
        print(name, shape.Volume(tol=1e-7),
              (bounds.xmin, bounds.ymin, bounds.zmin),
              (bounds.xmax, bounds.ymax, bounds.zmax))
    for i, (name_a, a) in enumerate(parts):
        for name_b, b in parts[i + 1:]:
            assert abs(a.intersect(b).val().Volume()) <= 1e-7, (name_a, name_b)
    for offset in (10, 8, 6, 4, 2, 1, 0.5, 0):
        moved = right.translate((-offset, 0, 0))
        assert abs(base.intersect(moved).val().Volume()) <= 1e-7, offset


def main():
    for values in ((2, 0.1, 0.5), (3, 0.1, 0.5), (3, 0.11, 0.5), (3, 0.1, 0.6)):
        check(*values)


if __name__ == "__main__":
    main()
