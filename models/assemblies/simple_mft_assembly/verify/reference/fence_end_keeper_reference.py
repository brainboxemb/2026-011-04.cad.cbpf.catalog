"""Independent end keeper study, optional previous and revised assembly STEP.

Baseline 81f79270, artifact 16898781488. Use --previous for the 22-body
baseline and --actual for the new 24-body export. No model imports.
"""
from argparse import ArgumentParser
from math import pi
import cadquery as cq


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1-x0, y1-y0, z1-z0, cq.Vector(x0, y0, z0))


def cylinder_y(x, y, z, radius, length):
    return cq.Solid.makeCylinder(radius, length, cq.Vector(x, y, z), cq.Vector(0, 1, 0))


def keeper(sign, thickness=18):
    """Independent finished outline in XZ and rear-end contact tab."""
    bottom, top = thickness + 2, thickness + 16
    outline = [(-10.2,-25),(10.2,-25),(11,-24.2),(11,6),
               (55.25,bottom),(55.25,top-.8),(54.45,top),
               (-10.2,top),(-11,top-.8),(-11,-24.2)]
    plate = (cq.Workplane("XZ", origin=(0,8,0))
             .polyline([(sign*x,z) for x,z in outline]).close().extrude(8).val())
    x0, x1 = sorted((sign*50.25, sign*55.25))
    tab = box(x0,x1,-4,.8,bottom,top-.8)
    section=[(0,-20.75),(-1.9,-20.75),(-2.5,-20.15),
             (-2.5,-6.85),(-1.9,-6.25),(0,-6.25)]
    registers=[cq.Workplane("YZ",origin=(x,0,0)).polyline(section)
               .close().extrude(3).val() for x in (-11,8)]
    return plate.fuse(tab,*registers).cut(cylinder_y(0,0,-13.5,4.25,8)).clean()


def overlap(a,b):
    if not bounding_boxes_overlap(a,b):
        return 0
    return abs(a.intersect(b).Volume())


def bounding_boxes_overlap(a,b):
    p,q = a.BoundingBox(), b.BoundingBox()
    return all(getattr(p,axis+"max") >= getattr(q,axis+"min") and
               getattr(q,axis+"max") >= getattr(p,axis+"min") for axis in "xyz")


def unique_volume(parts, volume):
    matches = [p for p in parts if abs(p.Volume()-volume)<.01]
    assert len(matches)==1
    return matches[0]


def check_sections():
    for thickness in (18,20):
        expected = 17833.139861556276+(thickness-18)*353
        for sign in (-1,1):
            part=keeper(sign,thickness)
            assert part.isValid() and len(part.Solids())==1
            assert abs(part.Volume()-expected)<1e-6
    print("Both mirrored thickness states match the independent volume")


def check_assembly(path, actual):
    parts=cq.importers.importStep(path).solids().vals()
    assert len(parts)==(24 if actual else 22) and all(p.isValid() for p in parts)
    rail=unique_volume(parts,54832.686263708376)
    stop=[unique_volume(parts,v) for v in (37139.57856283387,755.233878705511,4423.362456254428)]
    proposed=[keeper(sign).translate((x,277.5,0))
              for sign,x in ((-1,-352.5),(1,247.5))]
    if actual:
        matched=[]
        for candidate in proposed:
            bounds=candidate.BoundingBox()
            (part,)=[p for p in parts if abs(p.Volume()-candidate.Volume())<.01
                     and abs(p.BoundingBox().xmin-bounds.xmin)<.01]
            assert abs(candidate.cut(part).Volume())<1e-5
            assert abs(part.cut(candidate).Volume())<1e-5
            matched.append(part)
        fixed=[p for p in parts if all(p is not m for m in matched)]
        proposed=matched
    else:
        fixed=parts
        # The old hooks do not establish an axial datum.
        moving=[rail,*stop]
        rest=[p for p in parts if all(p is not m for m in moving)]
        for d in (-10,-1,1,10):
            assert all(overlap(p.translate((d,0,0)),q)<1e-5 for p in moving for q in rest)
    assert overlap(*proposed)<1e-5
    for part in proposed:
        assert all(overlap(part,p)<1e-5 for p in fixed)
        for distance in (0,.25,.5,1,2,4,8,15,40):
            assert all(overlap(part.translate((0,distance,0)),p)<1e-5 for p in fixed)
    for delta in (-.26,-.25,0,.25,.26):
        volumes=[overlap(rail.translate((delta,0,0)),p) for p in proposed]
        if abs(delta)<=.25:
            assert max(volumes)<1e-5
        else:
            assert volumes[0 if delta<0 else 1]>.1
    rear=[p for p in fixed if abs(p.Volume()-78332.40894815483)<.01 and p.BoundingBox().ymin>0]
    assert len(rear)==1
    for part in proposed:
        for delta in (-.26,-.25,0,.25,.26):
            value=overlap(part.translate((0,0,delta)),rear[0])
            assert value<1e-5 if abs(delta)<=.25 else value>.01
    # Continuous conservative longitudinal stop sweep including both entry ends.
    for part in stop:
        b=part.BoundingBox()
        sweep=box(-440,330,b.ymin,b.ymax,b.zmin,b.zmax)
        assert all(overlap(sweep,p)<1e-5 for p in proposed)
    # Ordinary fastener envelopes; threads and load-bearing behavior not modeled.
    for x,part in zip((-352.5,247.5),proposed,strict=True):
        nut=box(x-7,x+7,272.25,276.25,-24,-3).cut(
            cylinder_y(x,272.25,-13.5,4.1,4))
        for t in (1.4,1.8):
            washer=cylinder_y(x,285.5,-13.5,8,t).cut(
                cylinder_y(x,285.5,-13.5,4.2,t))
            head_y=285.5+t
            bolt=cylinder_y(x,head_y-20,-13.5,4,20).fuse(
                cylinder_y(x,head_y,-13.5,7,4.4))
            for hardware in (nut,washer,bolt):
                assert overlap(hardware,part)<1e-5
                assert all(overlap(hardware,p)<1e-5 for p in fixed)
    print("End contact, installation, stop sweep and provisional hardware clear")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group()
    source.add_argument("--previous")
    source.add_argument("--actual")
    args=parser.parse_args()
    check_sections()
    if args.previous or args.actual:
        check_assembly(args.previous or args.actual,bool(args.actual))
