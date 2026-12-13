"""Independent exposed vertical dovetail reference (CadQuery 2.8.0)."""
import math
import cadquery as cq
from side_dovetail_reference import letter


def stock(extension):
    left = [(-33.2,-3.2),(-27,-3.2),(-26,-1.7),(-26,-.2),
            (-30.2,-.2),(-30.2,2.7),(-30,3.2),(-30,4.7),
            (-30.2,5.2),(-30.2,10)]
    right = [(-x,z) for x,z in reversed(left)]
    mouth = 33.2 + extension
    section = left + right + [(33.2,7),(mouth,7),(mouth,15),(33.2,15),
        (33.2,13),(-33.2,13),(-33.2,15),(-mouth,15),(-mouth,7),(-33.2,7)]
    body = cq.Workplane("XZ").polyline(section).close().extrude(28, both=True)
    t = 3 * math.sqrt(2)
    side = [(t,0),(10,-7),(24,-7),(24,7),(10,7)]
    end = [(0,t),(10,13),(24,13),(24,29),(-24,29),(-24,13),(-10,13)]
    for points in (side,[(-x,y) for x,y in side],end,[(x,-y) for x,y in end]):
        body = body.cut(cq.Workplane("XY", origin=(0,0,10)).polyline(points).close().extrude(4))
    for center, length in ((0,12),(23,18),(-23,18)):
        body = body.cut(cq.Workplane("XY", origin=(0,center,-4.2)).rect(90,length).extrude(11.2))
    return body


def female(x, y):
    return cq.Workplane("YZ", origin=(x, 0, 0)).polyline([
        (y - 4.72, 9.2), (y + 4.72, 9.2), (y + 2, 16), (y - 2, 16),
    ]).close()


def male(x, y, clearance):
    # Clearance measured along Y, at equal Z, not normal to the flank.
    neck = 2.4 - clearance
    foot = neck + (15 - 9.4) * 0.4
    return cq.Workplane("YZ", origin=(x, 0, 0)).polyline([
        (y - foot, 9.4), (y + foot, 9.4), (y + neck, 15),
        (y + neck, 16.7), (y - neck, 16.7), (y - neck, 15),
    ]).close()


def frame(extension, radius):
    body = stock(extension)
    mouth = 33.2 + extension
    for y in (-20, 0, 20):
        tool = female(mouth + 1, y).extrude(-(extension + 1))
        body = body.cut(tool).cut(tool.mirror("YZ"))
    return body.edges().fillet(radius)


def jaw(extension, radius, clearance=0.24):
    mouth = 33.2 + extension
    body = cq.Workplane("XY", origin=((28 + mouth) / 2, 0, 16.2)).box(
        mouth - 28, 54, 2, centered=(True, True, False))
    for y in (-20, 0, 20):
        body = body.union(male(mouth, y, clearance).extrude(-(extension - .2)))
    return body.edges().fillet(radius)


def check(extension, radius, clearance=0.24):
    base = frame(extension, radius)
    right = jaw(extension, radius, clearance)
    left = right.rotate((0, 0, 0), (0, 0, 1), 180)
    wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
    acrylic = letter()
    parts = [("frame", base), ("right", right), ("left", left),
             ("wood", wood), ("letter", acrylic)]
    print("CASE", extension, radius, clearance)
    for name, part in parts:
        shape = part.val()
        b = shape.BoundingBox()
        assert shape.isValid() and len(part.solids().vals()) == 1, name
        print(name, shape.Volume(tol=1e-7), (b.xmin,b.ymin,b.zmin), (b.xmax,b.ymax,b.zmax))
    for i, (na, a) in enumerate(parts):
        for nb, b in parts[i+1:]:
            assert abs(a.intersect(b).val().Volume()) <= 1e-7, (na, nb)
    fixed = (base, wood, acrylic, left)
    for offset in (10, 6, 4, 3, 2, 1, .5, 0):
        moved = right.translate((offset, 0, 0))
        for part in fixed:
            assert abs(moved.intersect(part).val().Volume()) <= 1e-7
    # Cover all translations in X, including small concave shoulder blends.
    mouth = 33.2 + extension
    swept = cq.Workplane("XY", origin=((28 + mouth + 10) / 2, 0, 16)).box(
        mouth + 10 - 28, 54, 2.2, centered=(True, True, False))
    for y in (-20, 0, 20):
        swept = swept.union(male(mouth + 10, y, clearance).extrude(-(extension - .2 + 10)))
        collar = cq.Workplane("XY", origin=((33.4 + mouth + 10) / 2, y, 14.9)).box(
            mouth + 10 - 33.4, 2 * (2.4 - clearance) + 0.08, .2,
            centered=(True, True, False))
        swept = swept.union(collar)
    assert abs(right.cut(swept).val().Volume()) <= 1e-7
    for part in fixed:
        assert abs(swept.intersect(part).val().Volume()) <= 1e-7
    # The undercut must resist direct upward displacement geometrically.
    assert right.translate((0, 0, 1)).intersect(base).val().Volume() > .01


if __name__ == "__main__":
    for extension, radius in ((4, .2), (5, .2), (4, .15)):
        check(extension, radius)
    for clearance in (0.16, 0.32):
        check(4, 0.2, clearance)
