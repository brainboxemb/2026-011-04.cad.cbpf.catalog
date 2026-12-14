"""Independent exposed vertical dovetail reference (CadQuery 2.8.0)."""
import math
import cadquery as cq
from side_dovetail_reference import letter


def stock(side_wall):
    mouth = 30.2 + side_wall
    left = [(-mouth,-3.2),(-27,-3.2),(-26,-1.7),(-26,-.2),
            (-30.2,-.2),(-30.2,2.7),(-30,3.2),(-30,4.7),
            (-30.2,5.2),(-30.2,10)]
    right = [(-x,z) for x,z in reversed(left)]
    section = left + right + [(mouth,13.5),(30.2,13.5),(30.2,13),
        (-30.2,13),(-30.2,13.5),(-mouth,13.5)]
    body = cq.Workplane("XZ").polyline(section).close().extrude(28, both=True)
    t = 3 * math.sqrt(2)
    side = [(t,0),(10,-7),(24,-7),(24,7),(10,7)]
    end = [(0,t),(10,13),(24,13),(24,29),(-24,29),(-24,13),(-10,13)]
    for points in (side,[(-x,y) for x,y in side],end,[(x,-y) for x,y in end]):
        body = body.cut(cq.Workplane("XY", origin=(0,0,10)).polyline(points).close().extrude(4))
    for center, length in ((0,12),(23,18),(-23,18)):
        body = body.cut(cq.Workplane("XY", origin=(0,center,-4.2)).rect(90,length).extrude(8.0))
    return body


def female(x, y):
    return cq.Workplane("YZ", origin=(x, 0, 0)).polyline([
        (y - 5.88, 4.8), (y + 5.88, 4.8), (y + 2, 14.5), (y - 2, 14.5),
    ]).close()


def male(x, y, clearance):
    # Clearance measured along Y, at equal Z, not normal to the flank.
    neck = 2.4 - clearance
    foot = neck + (13.5 - 5.0) * 0.4
    top = neck - (14.2 - 13.5) * 0.4
    return cq.Workplane("YZ", origin=(x, 0, 0)).polyline([
        (y - foot, 5.0), (y + foot, 5.0), (y + top, 14.2), (y - top, 14.2),
    ]).close()


def frame(side_wall, radius):
    body = stock(side_wall)
    mouth = 30.2 + side_wall
    for y in (-20, 0, 20):
        tool = female(mouth + 1, y).extrude(-side_wall)
        body = body.cut(tool).cut(tool.mirror("YZ"))
    return body.edges().fillet(radius)


def jaw(side_wall, radius, clearance=0.24):
    mouth = 30.2 + side_wall
    body = cq.Workplane("XZ").polyline([
        (30.2,13.7), (mouth,13.7), (mouth,18.2),
        (28,18.2), (28,16.2), (30.2,16.2),
    ]).close().extrude(27, both=True)
    for y in (-20, 20):
        body = body.union(male(mouth, y, clearance).extrude(-(side_wall - 1.2)))
    socket = cq.Workplane("YZ", origin=(mouth + 1, 0, 0)).polyline([
        (-2.28, 13.4), (2.28, 13.4), (4.6, 19.2), (-4.6, 19.2),
    ]).close().extrude(-side_wall)
    return body.cut(socket).edges().fillet(radius)


def center_profile(x, clearance):
    neck = 2.36 - clearance
    foot = 5.8 - clearance
    top = 4.2 - clearance
    return cq.Workplane("YZ", origin=(x, 0, 0)).polyline([
        (-foot, 5), (foot, 5), (neck, 13.6),
        (top, 18.2), (-top, 18.2), (-neck, 13.6),
    ]).close()


def center_key(side_wall, radius, clearance):
    return center_profile(30.2 + side_wall, clearance).extrude(
        -(side_wall - 1.2)).edges().fillet(radius)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY", origin=((x0+x1)/2, (y0+y1)/2, z0)).box(
        x1-x0, y1-y0, z1-z0, centered=(True, True, False))


def check(side_wall, radius, clearance=0.24):
    base = frame(side_wall, radius)
    right = jaw(side_wall, radius, clearance)
    left = right.rotate((0, 0, 0), (0, 0, 1), 180)
    key = center_key(side_wall, radius, clearance)
    left_key = key.rotate((0, 0, 0), (0, 0, 1), 180)
    wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
    acrylic = letter()
    parts = [("frame", base), ("right", right), ("left", left),
             ("right key", key), ("left key", left_key),
             ("wood", wood), ("letter", acrylic)]
    print("CASE", side_wall, radius, clearance)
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
    mouth = 30.2 + side_wall
    swept = box(30, mouth+10, -27, 27, 13.7, 18.2).union(
        box(28, mouth+10, -27, 27, 16, 18.2))
    for y in (-20, 0, 20):
        swept = swept.union(male(mouth + 10, y, clearance).extrude(-(side_wall - 1.2 + 10)))
        collar = 2.4 - clearance + radius
        swept = swept.union(box(30.99, mouth+10, y-collar-.05, y+collar+.05, 13.5, 13.7))
        swept = swept.union(box(31.2, mouth+10, y-collar, y+collar, 13.5-radius, 13.5))
    assert abs(right.cut(swept).val().Volume()) <= 1e-7
    for part in fixed:
        assert abs(swept.intersect(part).val().Volume()) <= 1e-7
    # The separately inserted key follows X; its concave neck rounds are
    # covered by the collar in the conservative envelope.
    key_fixed = (base, right, left, left_key, wood, acrylic)
    for offset in (10, 6, 4, 3, 2, 1, .5, 0):
        for part in key_fixed:
            assert abs(key.translate((offset, 0, 0)).intersect(part).val().Volume()) <= 1e-7
    key_sweep = center_profile(mouth + 10, clearance).extrude(-(side_wall - 1.2 + 10))
    neck = 2.36 - clearance
    key_sweep = key_sweep.union(box(31.4, mouth + 10, -neck-.12, neck+.12, 13.4, 13.8))
    assert abs(key.cut(key_sweep).val().Volume()) <= 1e-7
    for part in key_fixed:
        assert abs(key_sweep.intersect(part).val().Volume()) <= 1e-7
    assert right.translate((0, 0, 1)).intersect(key).val().Volume() > .01
    assert key.translate((0, 0, 1)).intersect(base).val().Volume() > .01
    # The undercut must resist direct upward displacement geometrically.
    assert right.translate((0, 0, 1)).intersect(base).val().Volume() > .01
    # The acrylic cannot translate across the wood or lift past either jaw.
    for dx, jaw_part in ((-1, left), (1, right)):
        assert acrylic.translate((dx, 0, 0)).intersect(jaw_part).val().Volume() > .01
    for jaw_part in (right, left):
        assert acrylic.translate((0, 0, 1)).intersect(jaw_part).val().Volume() > .01


if __name__ == "__main__":
    for side_wall, radius in ((5, .2), (6, .2), (5, .15)):
        check(side_wall, radius)
    for clearance in (0.16, 0.32):
        check(5, 0.2, clearance)
