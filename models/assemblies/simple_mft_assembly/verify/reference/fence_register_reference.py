"""Independent rear mount with close-fitting tabs and central nut access.

Optional STEP argument: the preceding full-ridge Simple MFT assembly.
Reconstruct both designs without importing model source or verification YAML.
"""
from math import sqrt
import sys
import cadquery as cq


def poly(plane, points, distance, origin=(0, 0, 0), both=False):
    return cq.Workplane(plane, origin=origin).polyline(points).close().extrude(distance, both=both)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1-x0, y1-y0, z1-z0, cq.Vector(x0,y0,z0))


def cylinder(radius, length, x, y, z):
    return cq.Solid.makeCylinder(radius, length, cq.Vector(x,y,z), cq.Vector(0,1,0))


def overlap(a, b):
    return abs(a.intersect(b).Volume())


def hook(thickness=18, relief=True):
    top = thickness + 18
    z = top + 5
    body = poly("YZ", [(0,-25),(12,-25),(12,z),(-7.7,z),
                       (-8.5,z-.8),(-8.5,top-4.5),(-4,top-4.5),
                       (-4,top-1.6),(-6.4,top-1.6),(-6.4,top+.3),(0,top+.3)],
                25, both=True)
    for sign in (-1,1):
        body = body.union(poly("XY", [(sign*25,12),(sign*25,19.2),
                                      (sign*24.2,20),(sign*22,20),(sign*14,12)],
                               z+25, origin=(0,0,-25)))
    body = body.union(poly("YZ", [(0,-20.75),(-1.9,-20.75),(-2.5,-20.15),
                                  (-2.5,-6.85),(-1.9,-6.25),(0,-6.25)],
                           25,both=True))
    r, center, travel = 4.25, -13.5, 3
    d = r/sqrt(2)
    slot = (cq.Workplane("XZ", origin=(0,12,0)).moveTo(-r,center-travel)
            .threePointArc((0,center-travel-r),(d,center-travel-d))
            .lineTo(travel+2*d,center).lineTo(d,center+travel+d)
            .threePointArc((0,center+travel+r),(-r,center+travel))
            .close().extrude(14.5))
    body = body.cut(slot)
    if relief:
        body = body.cut(poly("XY", [(-9,0),(9,0),(12,-3),(-12,-3)],
                             16,origin=(0,0,-21.5)))
    for sign in (-1,1):
        body = body.cut(poly("XZ", [(sign*24.2,z),(sign*25,z-.8),(sign*25,z)],
                             30,origin=(0,21,0)))
    return body.val()


def check_actual(path):
    solids = cq.importers.importStep(path).solids().vals()
    old_hooks = [p for p in solids if abs(p.Volume()-49658.89283407323)<1e-4]
    assert len(old_hooks)==3
    (rail,) = [p for p in solids if abs(p.Volume()-78332.40894815483)<1e-4
               and p.BoundingBox().ymin>0]
    for old in old_hooks:
        x = old.BoundingBox().center.x
        y, z = 277.5, -13.5
        previous = hook(relief=False).translate((x,y,0))
        assert abs(previous.cut(old).Volume())<1e-5
        assert abs(old.cut(previous).Volume())<1e-5
        revised = hook().translate((x,y,0))
        assert revised.isValid() and len(revised.Solids())==1
        fixed = [p for p in solids if p is not old]
        assert all(overlap(revised,p)<1e-5 for p in fixed)
        # Standard nut and screw envelopes, not actual threaded solids.
        nut = box(x-7,x+7,y-5.25,y-1.25,z-10.5,z+10.5).cut(
            cylinder(4.1,4,x,y-5.25,z))
        washer = cylinder(8,1.6,x,y+12,z).cut(cylinder(4.3,1.6,x,y+12,z))
        screw = cylinder(4,20,x,y-6.4,z).fuse(cylinder(6.5,8,x,y+13.6,z))
        assert overlap(nut,old)>90
        for part in (nut,washer,screw):
            assert overlap(part,revised)<1e-5
            assert all(overlap(part,p)<1e-5 for p in fixed)
        for delta in (-.26,-.25,0,.25,.26):
            value = overlap(revised.translate((0,0,delta)),rail)
            assert value<1e-5 if abs(delta)<=.25 else value>.01


if __name__=="__main__":
    for thickness in (18,20):
        result = hook(thickness)
        assert result.isValid() and len(result.Solids())==1
        print(thickness,result.Volume())
    if len(sys.argv)>1:
        check_actual(sys.argv[1])
