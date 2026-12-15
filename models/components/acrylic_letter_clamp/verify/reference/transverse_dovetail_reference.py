"""Independent exposed vertical dovetail reference (CadQuery 2.8.0)."""
import math
import cadquery as cq
from side_dovetail_reference import letter


def stock(side_wall):
    mouth = 30.2 + side_wall
    left = [(-mouth,-3.2),(-27,-3.2),(-26,-1.7),(-26,-.2),
            (-30.2,-.2),(-30.2,10)]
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
        body = body.cut(cq.Workplane("XY", origin=(0,center,-4.2)).rect(90,length).extrude(6.0))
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


def loft(points0, points1, z0, z1):
    return (cq.Workplane("XY", origin=(0, 0, z0)).polyline(points0).close()
            .workplane(offset=z1-z0).polyline(points1).close().loft(ruled=True))


def rail_and_bridge(side_wall, radius):
    # Independent plan outline and through sockets, starting from the original stock.
    mouth = 30.2 + side_wall
    rail = stock(side_wall).intersect(box(24, 40, -28, 28, -4, 14))
    for y in (-20, 0, 20):
        rail = rail.cut(female(mouth + 1, y).extrude(-(side_wall + 1)))
    for y in (-10, 10):
        lower = [(23.6, y-2.72), (29.08, y-4.28),
                 (29.08, y+4.28), (23.6, y+2.72)]
        upper = [(22.52, y-3.23), (27.72, y-4.79),
                 (27.72, y+4.79), (22.52, y+3.23)]
        rail = rail.cut(loft(lower, upper, 9.8, 13.2))
    t = 3 * math.sqrt(2)
    # The crossing keeps its diagonal slopes. The two end sections
    # retain the inclined double-dovetail profile.
    def profile(z):
        inner = 7 + .15*(13-z)
        outer = 13 - .15*(13-z)
        near = t + (10-t)*inner/7.45
        far = 10*(outer-t)/(12.55-t)
        root = 23.8 - .4*(z-10)
        end = 28.8 - .4*(z-10)
        quadrant = [(t,0),(near,inner),(root,inner),(end,inner-1.5),
                    (end,outer+1.5),(root,outer),(far,outer),(0,t)]
        upper = quadrant + [(-x,y) for x,y in reversed(quadrant[:-1])]
        return upper + [(x,-y) for x,y in reversed(upper[1:-1])]

    bridge = loft(profile(10), profile(13), 10, 13)
    return rail.edges().fillet(radius), bridge.edges().fillet(radius)


def jaw(side_wall, radius, clearance=0.24):
    mouth = 30.2 + side_wall
    body = cq.Workplane("XZ").polyline([
        (30.2,13.7), (mouth,13.7), (mouth,18.2),
        (28,18.2), (28,16.2), (30.2,16.2),
    ]).close().extrude(27, both=True)
    for y in (-20, 0, 20):
        body = body.union(male(mouth, y, clearance).extrude(-side_wall))
    return body.edges().fillet(radius)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY", origin=((x0+x1)/2, (y0+y1)/2, z0)).box(
        x1-x0, y1-y0, z1-z0, centered=(True, True, False))


def jaw_envelope(jaw_body, side_wall, travel):
    """Conservative X sweep, including the actual inner-edge rounding."""
    inner = 30.2
    mouth = inner + side_wall
    near_edge = inner + 0.05

    def section_prism(sample, start, end):
        section = cq.Workplane("YZ", origin=(sample, 0, 0)).newObject(
            [jaw_body.val()]).section().val()
        faces = section.Faces()
        assert len(faces) == 1
        face = faces[0].translate((start - sample, 0, 0))
        solid = cq.Solid.extrudeLinear(
            face.outerWire(), face.innerWires(), (end - start + travel, 0, 0))
        return cq.Workplane(obj=solid)

    # A full-depth prism exaggerates the profile at the rounded inner
    # face. Two prisms retain a conservative bound without that artifact.
    return (section_prism(near_edge, inner, near_edge)
            .union(section_prism(inner + side_wall / 2, near_edge, mouth))
            .union(box(28, mouth + travel, -27, 27, 16, 18.2)))


def check(side_wall, radius, clearance=0.24):
    rail, bridge = rail_and_bridge(side_wall, radius)
    left_rail = rail.mirror("YZ")
    right = jaw(side_wall, radius, clearance)
    left = right.rotate((0, 0, 0), (0, 0, 1), 180)
    wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
    acrylic = letter()
    parts = [("right rail", rail), ("left rail", left_rail), ("bridge", bridge),
             ("right jaw", right), ("left jaw", left),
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
    fixed = (rail, left_rail, bridge, wood, acrylic, left)
    # The rails close while the bridge is lowered, before fitting the letter.
    for offset in (10, 6, 4, 3, 2, 1, .5, 0):
        moving = (rail.translate((.4*offset, 0, 0)),
                  left_rail.translate((-.4*offset, 0, 0)),
                  bridge.translate((0, 0, offset)), wood)
        for i, a in enumerate(moving):
            for b in moving[i+1:]:
                assert abs(a.intersect(b).val().Volume()) <= 1e-7
    assert rail.translate((1, 0, 0)).intersect(bridge).val().Volume() > .01
    assert bridge.translate((0, 0, 1)).intersect(rail).val().Volume() > .01
    assert bridge.translate((0, 0, 1)).intersect(left_rail).val().Volume() > .01
    assert bridge.translate((0, 0, 1)).intersect(acrylic).val().Volume() > .01
    for offset in (10, 6, 4, 3, 2, 1, .5, 0):
        moved = right.translate((offset, 0, 0))
        for part in fixed:
            assert abs(moved.intersect(part).val().Volume()) <= 1e-7
    # Each prism is an X extrusion. Prove the initial jaw fits their
    # union, then extend each prism by the full insertion travel.
    initial_envelope = jaw_envelope(right, side_wall, travel=0)
    assert abs(right.cut(initial_envelope).val().Volume()) <= 1e-7
    swept = jaw_envelope(right, side_wall, travel=10)
    assert abs(right.translate((10, 0, 0)).cut(swept).val().Volume()) <= 1e-7
    for part in fixed:
        assert abs(swept.intersect(part).val().Volume()) <= 1e-7
    # The undercut must resist direct upward displacement geometrically.
    assert right.translate((0, 0, 1)).intersect(rail).val().Volume() > .01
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
