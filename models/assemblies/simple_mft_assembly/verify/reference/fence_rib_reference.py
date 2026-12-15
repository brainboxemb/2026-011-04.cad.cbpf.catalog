"""Independent rear-hook reference, CadQuery 2.8.

Run with an optional prior split-lip assembly STEP exported at 4bc8ba0d.
No dependency on Forge geometry, expected YAML, or SolidCraft commands.
"""
import math
import sys
import cadquery as cq


def hook(thickness=18, width=50, web=12, cap=5, rib=8, land=3):
    top = thickness + 18
    outline = [(0,-25),(web,-25),(web,top+cap),(-8.5,top+cap),
               (-8.5,top-4.5),(-4,top-4.5),(-4,top-1.6),
               (-6.4,top-1.6),(-6.4,top+.3),(0,top+.3)]
    result = cq.Workplane("YZ").polyline(outline).close().extrude(width/2,both=True)
    if rib:
        for sign in (-1,1):
            edge = width/2
            plan = [(sign*edge,web),(sign*edge,web+rib),
                    (sign*(edge-land),web+rib),(sign*(edge-land-rib),web)]
            result = result.union(cq.Workplane("XY",origin=(0,0,-25))
                                  .polyline(plan).close().extrude(top+cap+25))
    r, center, travel = 4.25, -13.5, 3
    d = r/math.sqrt(2)
    cut = (cq.Workplane("XZ",origin=(0,web,0)).moveTo(-r,center-travel)
           .threePointArc((0,center-travel-r),(d,center-travel-d))
           .lineTo(travel+2*d,center).lineTo(d,center+travel+d)
           .threePointArc((0,center+travel+r),(-r,center+travel))
           .close().extrude(web))
    return result.cut(cut).val()


def overlap(a,b):
    return sum(s.Volume() for s in a.intersect(b).Solids())


def check_actual(path):
    solids = cq.importers.importStep(path).solids().vals()
    assert len(solids)==20
    # Identify the preceding hooks by their measured volume rather than
    # by STEP body index or export ordering.
    old_hooks = [s for s in solids if abs(s.Volume()-16752.49774708233)<1e-4]
    assert len(old_hooks)==3
    fixed = [s for s in solids if s not in old_hooks]
    revised = []
    for old in old_hooks:
        x = old.BoundingBox().center.x
        previous = hook(width=40,web=6,cap=4,rib=0).translate((x,277.5,0))
        assert abs(previous.cut(old).Volume())<1e-5
        assert abs(old.cut(previous).Volume())<1e-5
        new = hook().translate((x,277.5,0))
        assert new.isValid() and len(new.Solids())==1
        for other in fixed:
            assert overlap(new,other)<1e-5
        revised.append(new)
    for volume in (16854.084168007226,1430.445991652915,2358.079445784499):
        (moving,) = [s for s in fixed if abs(s.Volume()-volume)<1e-4]
        pieces = [moving]
        if volume > 2300 and volume < 2400:
            pieces = [moving.intersect(cq.Solid.makeBox(
                40,40,z1-z0,cq.Vector(-120,240,z0)))
                for z0,z1 in ((30.6,42),(42,50))]
        for part in pieces:
            b = part.BoundingBox()
            sweep = cq.Solid.makeBox(700,b.ylen,b.zlen,cq.Vector(-402.5,b.ymin,b.zmin))
            for new in revised:
                assert overlap(new,sweep)<1e-5
    tool = cq.Solid.makeCylinder(12,35,cq.Vector(0,12,-13.5),cq.Vector(0,1,0))
    assert overlap(hook(),tool)<1e-5
    (fence,) = [s for s in fixed if abs(s.Volume()-54832.686263708376)<1e-4]
    for shift in ((0,0,.31),(0,-.8,0)):
        assert overlap(revised[0],fence.translate(shift))>.01


if __name__=="__main__":
    for thickness in (18,20):
        result = hook(thickness)
        assert result.isValid() and len(result.Solids())==1
        print(thickness,result.Volume())
    if len(sys.argv)>1:
        check_actual(sys.argv[1])
