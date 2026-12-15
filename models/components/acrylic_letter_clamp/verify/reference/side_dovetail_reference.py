"""Independent XZ section and longitudinal insertion checks for the side guide."""

import math

import cadquery as cq
from fontTools.ttLib import TTFont


def frame(extension, rise=2, final_radius=None):
    # Raised side rails extend outward between Z7 and Z15.
    left = [
        (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
        (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
        (-30.2, 5.2), (-30.2, 10),
    ]
    right = [(-x, z) for x, z in reversed(left)]
    mouth = 33.2 + extension
    section = left + right + [
        (33.2, 7), (mouth, 7), (mouth, 13 + rise),
        (33.2, 13 + rise), (33.2, 13), (-33.2, 13),
        (-33.2, 13 + rise), (-mouth, 13 + rise), (-mouth, 7), (-33.2, 7),
    ]
    if rise == 0:
        section = left + right + [
            (33.2, 7), (mouth, 7), (mouth, 13),
            (-mouth, 13), (-mouth, 7), (-33.2, 7),
        ]
    body = cq.Workplane("XZ").polyline(section).close().extrude(28, both=True)
    if final_radius is None:
        body = body.edges().fillet(0.2)
    tip = 3 * math.sqrt(2)
    side = [(tip, 0), (10, -7), (24, -7), (24, 7), (10, 7)]
    end = [(0, tip), (10, 13), (24, 13), (24, 29),
           (-24, 29), (-24, 13), (-10, 13)]
    for points in (side, [(-x, y) for x, y in side], end, [(x, -y) for x, y in end]):
        wire = cq.Workplane("XY").polyline(points).close().val()
        if final_radius is None:
            wire = wire.fillet2D(0.2, wire.Vertices())
        tool = cq.Solid.extrudeLinear(wire, [], cq.Vector(0, 0, 4))
        body = body.cut(tool.translate((0, 0, 10)))
    for center, length in ((0, 12), (23, 18), (-23, 18)):
        body = body.cut(
            cq.Workplane("XY", origin=(0, center, -4.2)).rect(90, length).extrude(11.2),
        )
    mouth = 33.2 + extension
    root = mouth - 3
    z = 10 + rise / 2
    for sign in (-1, 1):
        points = [
            (sign * root, z - 2.4),
            (sign * (mouth + 1), z - 1.4 + 1 / 3),
            (sign * (mouth + 1), z + 1.4 - 1 / 3),
            (sign * root, z + 2.4),
        ]
        body = body.cut(cq.Workplane("XZ").polyline(points).close().extrude(29, both=True))
    return body.edges().fillet(final_radius) if final_radius is not None else body


def jaw(extension, rise=2, length=54, radius=0):
    mouth = 33.2 + extension
    inner = mouth - 3 + 0.2
    face = mouth + 0.2
    inner_half = 2.4 - 0.2 / 3 - 0.2
    neck_half = 1.4 - 0.2 / 3 - 0.2
    z = 10 + rise / 2
    points = [
        (inner, z - inner_half), (face, z - neck_half),
        (face + 3, z - neck_half), (face + 3, 18.2),
        (28, 18.2), (28, 16.2), (face, 16.2),
        (face, z + neck_half), (inner, z + inner_half),
    ]
    body = cq.Workplane("XZ").polyline(points).close().extrude(length / 2, both=True)
    return body.edges().fillet(radius) if radius else body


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


def check(extension, rise, radius=0, frame_radius=None):
    base = frame(extension, rise, final_radius=frame_radius)
    right = jaw(extension, rise, radius=radius)
    left = right.rotate((0, 0, 0), (0, 0, 1), 180)
    wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
    acrylic = letter()
    parts = [("frame", base), ("right", right), ("left", left),
             ("wood", wood), ("letter", acrylic)]
    print("extension", extension, "rise", rise, "jaw radius", radius)
    for name, part in parts:
        shape = part.val()
        bounds = shape.BoundingBox()
        assert shape.isValid() and len(part.solids().vals()) == 1, name
        print(name, shape.Volume(tol=1e-7),
              (bounds.xmin, bounds.ymin, bounds.zmin),
              (bounds.xmax, bounds.ymax, bounds.zmax))
    for i, (name_a, a) in enumerate(parts):
        for name_b, b in parts[i + 1:]:
            assert abs(a.intersect(b).val().Volume()) <= 1e-7, (name_a, name_b)
    if frame_radius is not None:
        # End rounds remove material from the rounded longitudinal profile.
        # Bound the entire continuous translation, not just sampled positions.
        envelope = jaw(extension, rise).edges("|Y").fillet(radius)
        sweep = (jaw(extension, rise, length=110).edges("|Y").fillet(radius)
                 .translate((0, -28, 0)))
        assert abs(right.cut(envelope).val().Volume()) <= 1e-7
        for fixed in (base, wood, acrylic, left):
            assert abs(sweep.intersect(fixed).val().Volume()) <= 1e-7
    for offset in (56, 48, 40, 32, 24, 16, 8, 1, 0):
        moved = right.translate((0, offset, 0))
        for name, fixed in (("frame", base), ("wood", wood), ("letter", acrylic), ("left", left)):
            assert abs(moved.intersect(fixed).val().Volume()) <= 1e-7, (offset, name)


if __name__ == "__main__":
    # The unrounded jaw has a constant section. Its exact swept solid
    # covers every translation from completely outside to fully inserted.
    for extension in (2, 3, 4, 5):
        base = frame(extension, 2)
        right = jaw(extension, 2)
        sweep = jaw(extension, 2, length=110).translate((0, -28, 0))
        left = right.rotate((0, 0, 0), (0, 0, 1), 180)
        wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
        for fixed in (base, left, wood, letter()):
            assert abs(sweep.intersect(fixed).val().Volume()) <= 1e-7
    # Retain sharp historical cases; check the current rounded jaw too.
    for extension, rise, radius in ((4, 0, 0), (4, 2, 0), (5, 2, 0),
                                    (4, 1.5, 0), (4, 2, 0.2), (5, 2, 0.2)):
        check(extension, rise, radius)
    # Final all-edge rounds on the frame and jaw; the 0.15 mm edit is
    # independent of the rail extension edit. 0.25 mm is not accepted.
    for extension, radius in ((4, 0.2), (5, 0.2), (4, 0.15)):
        check(extension, 2, radius, frame_radius=radius)
