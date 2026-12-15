"""Independent rounded inward-insertion stop lip and notch reference."""
from math import sqrt

import cadquery as cq


def poly(plane, pts, dist, origin=(0,0,0), both=False):
    return cq.Workplane(plane, origin=origin).polyline(pts).close().extrude(dist, both=both)


def box(x0,x1,y0,y1,z0,z1):
    return cq.Workplane("XY").box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))


def overlap(a,b):
    return abs(a.intersect(b).val().Volume())


def rail(side_wall=5, radius=0.2):
    mouth = 30.2 + side_wall
    outline = [(mouth,-3.2),(27,-3.2),(26,-1.7),(26,-0.2),(30.2,-0.2),
               (30.2,10),(24,10),(24,13),(30.2,13),(30.2,13.5),(mouth,13.5)]
    body = poly("XZ", outline, 28, both=True)
    for lo,hi in ((-29,-14),(-6,6),(14,29)):
        body = body.cut(box(-40,40,lo,hi,-4.2,1.8))
    for y in (-20,0,20):
        inner = [(y-5.88,4.8),(y+5.88,4.8),(y+2,14.5),(y-2,14.5)]
        body = body.cut(poly("YZ",inner,mouth-1-23,origin=(23,0,0)))
        low = 6.2
        half = 2.4 + (13.5-low)*0.4
        outer = [(y-half,low),(y+half,low),(y+2,14.5),(y-2,14.5)]
        body = body.cut(poly("YZ",outer,2,origin=(mouth-1,0,0)))
    for y in (-10,10):
        socket = [(23.6,y-3.2),(29.0,y-4.76),(29.0,y+4.76),(23.6,y+3.2)]
        body = body.cut(poly("XY",socket,3.4,origin=(0,0,9.8)))
    return body.edges().fillet(radius) if radius else body


def teeth(side_wall=5, clearance=0.24):
    mouth = 30.2 + side_wall
    neck = 2.4-clearance
    foot, top = neck+8.5*0.4, neck-0.7*0.4
    result = None
    for y in (-20,0,20):
        points = [(y-foot,5),(y+foot,5),(y+top,14.2),(y-top,14.2)]
        tooth = poly("YZ",points,side_wall,origin=(30.2,0,0))
        tooth = tooth.cut(box(mouth-1.2,mouth+1,y-7,y+7,4.0,6.4))
        result = tooth if result is None else result.union(tooth)
    return result


def jaw(side_wall=5, radius=0.2, clearance=0.24):
    mouth = 30.2 + side_wall
    profile = [(30.2,13.7),(mouth,13.7),(mouth,18.2),(28,18.2),
               (28,16.2),(30.2,16.2)]
    body = poly("XZ",profile,27,both=True).union(teeth(side_wall,clearance))
    return body.edges().fillet(radius) if radius else body


def bridge(radius=0.2):
    tip = 3*sqrt(2)
    quadrant = [(tip,0),(10,7),(23.8,7),(28.8,5.5),(28.8,14.5),
                (23.8,13),(10,13),(0,tip)]
    upper = quadrant + [(-x,y) for x,y in reversed(quadrant[:-1])]
    points = upper + [(x,-y) for x,y in reversed(upper[1:-1])]
    body = poly("XY",points,3,origin=(0,0,10))
    return body.edges().fillet(radius) if radius else body


def check(side_wall=5, radius=0.2, clearance=0.24):
    r, j, b = rail(side_wall,radius), jaw(side_wall,radius,clearance), bridge(radius)
    left = r.rotate((0,0,0),(0,0,1),180)
    lj = j.rotate((0,0,0),(0,0,1),180)
    wood = box(-30,30,-50,50,0,10)
    parts = [r,j,b,left,lj,wood]
    for part in (r,j,b):
        shape = part.val()
        assert shape.isValid() and len(part.solids().vals()) == 1
        print(shape.Volume(tol=1e-7), flush=True)
    for i, part in enumerate(parts):
        for other in parts[i+1:]:
            assert overlap(part,other) < 1e-7
    # Insertion sampling is not a continuous sweep proof.
    for dx in (-10.1,-8,-6,-4,-2,-1,-0.5,-0.2,0):
        for other in (r,b,left,lj):
            assert overlap(j.translate((dx,0,0)),other) < 1e-7
    for dz in (10,6,3,1,0.5,0):
        for other in (r,left):
            assert overlap(b.translate((0,0,dz)),other) < 1e-7
    # Rectangular envelopes bound the complete longitudinal insertion.
    wood_sweep = box(-30,30,-150,50,0,10)
    acrylic_sweep = box(-30,30,-100,100,13,16)
    for part in (r,j,b,left,lj):
        assert overlap(part,wood_sweep) < 1e-7
        assert overlap(part,acrylic_sweep) < 1e-7
    assert overlap(j.translate((-0.5,0,0)),wood) > 0.01
    assert overlap(j.translate((0.5,0,0)),r) > 0.01
    assert overlap(j.translate((0,0,1)),r) > 0.01


if __name__ == "__main__":
    for state in ((5,0.2,0.24),(6,0.2,0.24),(5,0.15,0.24),
                  (5,0.2,0.16),(5,0.2,0.32)):
        check(*state)
