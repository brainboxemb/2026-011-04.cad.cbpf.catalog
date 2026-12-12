"""Independent nominal reference for two/three guides; CadQuery and fontTools."""
import math

import cadquery as cq
from fontTools.ttLib import TTFont


def ruled_dovetail(x0, x1, z0, z1, a, b, c, d, y):
    def wire(x, upper, lower):
        return (cq.Workplane("YZ", origin=(x, y, 0))
                .polyline([(-lower, z0), (lower, z0), (upper, z1), (-upper, z1)])
                .close().val())
    return cq.Solid.makeLoft([wire(x0, a, b), wire(x1, c, d)], ruled=True)


def frame(count):
    section = [
        (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
        (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
        (-30.2, 5.2), (-30.2, 10), (30.2, 10), (30.2, 5.2),
        (30, 4.7), (30, 3.2), (30.2, 2.7), (30.2, -0.2),
        (26, -0.2), (26, -1.7), (27, -3.2), (33.2, -3.2),
        (33.2, 13), (-33.2, 13),
    ]
    solid = cq.Workplane("XZ").polyline(section).close().extrude(35, both=True).edges().fillet(0.2)
    # Independent plan-view diagonal strip dimensions.
    half_width, half_length = 24, 35
    slope = half_length / 12
    offset = 3 * math.sqrt(1 + slope * slope)
    end_y = 30
    corner_x = (end_y + offset) / slope
    side = [(offset / slope, 0), (corner_x, -end_y),
            (half_width, -end_y), (half_width, end_y), (corner_x, end_y)]
    end = [(0, offset), ((36 - offset) / slope, 36),
           (-(36 - offset) / slope, 36)]
    for points in (side, [(-x, y) for x, y in side],
                   end, [(x, -y) for x, y in end]):
        wire = cq.Workplane("XY").polyline(points).close().val()
        rounded = wire.fillet2D(0.2, wire.Vertices())
        solid = solid.cut(cq.Solid.extrudeLinear(rounded, [], cq.Vector(0, 0, 14)))
    for i in range(count):
        y = (i - (count - 1) / 2) * 20
        for sign in (-1, 1):
            solid = solid.cut(ruled_dovetail(sign * 22, sign * 34.2, 10, 13,
                                             5.5, 7.0, 2.45, 3.95, y))
    return solid


def jaw(count):
    section = [(30.2, 13), (33.2, 13), (33.2, 18.2),
               (28, 18.2), (28, 16.2), (30.2, 16.2)]
    arm = cq.Workplane("XZ").polyline(section).close().extrude(27, both=True).edges().fillet(0.2)
    for i in range(count):
        y = (i - (count - 1) / 2) * 20
        arm = arm.union(ruled_dovetail(24, 33.2, 10.2, 13.5, 4.55, 6.2, 2.25, 3.9, y))
    trim = cq.Workplane("XY", origin=(15.1, 0, 13)).rect(30.2, 54).extrude(0.5)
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


def main():
    for count in (2, 3):
        base = frame(count)
        right = jaw(count)
        left = right.rotate((0, 0, 0), (0, 0, 1), 180)
        wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
        parts = [("frame", base), ("right", right), ("left", left),
                 ("wood", wood), ("letter", letter())]
        print("count", count)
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


if __name__ == "__main__":
    main()
