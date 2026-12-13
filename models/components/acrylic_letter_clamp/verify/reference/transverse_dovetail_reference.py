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
    section = left + right + [(33.2,7),(mouth,7),(mouth,13.5),(33.2,13.5),
        (33.2,13),(-33.2,13),(-33.2,13.5),(-mouth,13.5),(-mouth,7),(-33.2,7)]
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
        (y - 4.12, 9.2), (y + 4.12, 9.2), (y + 2, 14.5), (y - 2, 14.5),
    ]).close()


def male(x, y, clearance):
    # Clearance measured along Y, at equal Z, not normal to the flank.
    neck = 2.4 - clearance
    foot = neck + (13.5 - 9.4) * 0.4
    top = neck - (14.2 - 13.5) * 0.4
    return cq.Workplane("YZ", origin=(x, 0, 0)).polyline([
        (y - foot, 9.4), (y + foot, 9.4), (y + top, 14.2), (y - top, 14.2),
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
    body = cq.Workplane("XZ").polyline([
        (30.2,13.7), (mouth,13.7), (mouth,18.2),
        (28,18.2), (28,16.2), (30.2,16.2),
    ]).close().extrude(27, both=True)
    for y in (-20, 0, 20):
        body = body.union(male(mouth, y, clearance).extrude(-(extension - .2)))
    return body.edges().fillet(radius)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY", origin=((x0+x1)/2, (y0+y1)/2, z0)).box(
        x1-x0, y1-y0, z1-z0, centered=(True, True, False))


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
    swept = box(30, mouth+10, -27, 27, 13.7, 18.2).union(
        box(28, mouth+10, -27, 27, 16, 18.2))
    for y in (-20, 0, 20):
        swept = swept.union(male(mouth + 10, y, clearance).extrude(-(extension - .2 + 10)))
        collar = 2.4 - clearance + radius
        swept = swept.union(box(33.19, mouth+10, y-collar-.05, y+collar+.05, 13.5, 13.7))
        swept = swept.union(box(33.4, mouth+10, y-collar, y+collar, 13.5-radius, 13.5))
    assert abs(right.cut(swept).val().Volume()) <= 1e-7
    for part in fixed:
        assert abs(swept.intersect(part).val().Volume()) <= 1e-7
    # The undercut must resist direct upward displacement geometrically.
    assert right.translate((0, 0, 1)).intersect(base).val().Volume() > .01
    # The acrylic cannot translate across the wood or lift past either jaw.
    for dx, jaw_part in ((-1, left), (1, right)):
        assert acrylic.translate((dx, 0, 0)).intersect(jaw_part).val().Volume() > .01
    for jaw_part in (right, left):
        assert acrylic.translate((0, 0, 1)).intersect(jaw_part).val().Volume() > .01


if __name__ == "__main__":
    for extension, radius in ((4, .2), (5, .2), (4, .15)):
        check(extension, radius)
    for clearance in (0.16, 0.32):
        check(4, 0.2, clearance)
