"""Independent printed joiner and washer seats, with optional prior STEP."""
import sys
import cadquery as cq


def coupler(washer_seats=True):
    outline = [(-6,-11.2),(-5.2,-12),(4.5,-12),(6,-10.5),
               (6,10.5),(4.5,12),(-5.2,12),(-6,11.2)]
    body = cq.Workplane("XZ").polyline(outline).close().extrude(60,both=True)
    for y,r in ((-47,4.25),(47,4.25),(-22,3.3),(22,3.3)):
        tool = cq.Solid.makeCylinder(r,12,cq.Vector(-6,y,0),cq.Vector(1,0,0))
        body = body.cut(tool)
    if washer_seats:
        for y, r in ((-47,8.2),(47,8.2),(-22,6.2),(22,6.2)):
            body = body.cut(cq.Solid.makeCylinder(
                r,2,cq.Vector(-6,y,0),cq.Vector(1,0,0)))
    return body.val()


def check_actual(path):
    parts = cq.importers.importStep(path).solids().vals()
    old, = [s for s in parts if abs(s.Volume()-32030.2329287266)<.01]
    prior = coupler(washer_seats=False).translate((-391.75,0,-13.5))
    assert abs(prior.cut(old).Volume())<1e-6
    assert abs(old.cut(prior).Volume())<1e-6
    new = coupler().translate((-391.75,0,-13.5))
    assert new.isValid() and len(new.Solids())==1
    assert all(abs(new.intersect(s).Volume())<1e-6 for s in parts if s is not old)
    rails = [s for s in parts if abs(s.Volume()-20410.90615091673)<.01]
    assert len(rails)==2
    for d in (-.26,-.25,0,.25,.26):
        for rail in rails:
            volume = abs(new.translate((0,0,d)).intersect(rail).Volume())
            assert volume<1e-6 if abs(d)<=.25 else volume>5


if __name__=="__main__":
    print(coupler().Volume())
    if len(sys.argv)>1:
        check_actual(sys.argv[1])
