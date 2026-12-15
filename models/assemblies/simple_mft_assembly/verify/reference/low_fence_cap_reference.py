"""Independent low fence, cap and keeper checks using the previous full STEP.

Pass the accepted 79266b38 assembly STEP (artifact 16897954205) as the
first argument and optionally the new STEP as the second. The stock is
an actual existing 1000 mm rail; do not generate it from model source.
"""
import sys
import cadquery as cq


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1-x0, y1-y0, z1-z0, cq.Vector(x0, y0, z0))


def overlap(a, b):
    p, q = a.BoundingBox(), b.BoundingBox()
    if not all(getattr(p,k+"max") > getattr(q,k+"min")+1e-7
               and getattr(q,k+"max") > getattr(p,k+"min")+1e-7 for k in "xyz"):
        return 0
    return abs(a.intersect(b).Volume())


def cap():
    """Two independent section outlines, extruded along the fence."""
    tongue = [(-10.8,1.55),(10.8,1.55),(10.8,2.7),(12.05,2.7),
              (12.05,8),(-12.05,8),(-12.05,2.7),(-10.8,2.7)]
    cover = [(-10.8,1.55),(10.8,1.55),(10.8,2.7),(12.05,2.7),
             (12.05,6.1),(13.5,6.1),(13.5,7.6),(13.1,8),
             (-13.1,8),(-13.5,7.6),(-13.5,6.1),(-12.05,6.1),
             (-12.05,2.7),(-10.8,2.7)]
    def segment(points, x, length):
        return cq.Workplane("YZ", origin=(x,264,18)).polyline(points).close().extrude(length).val()
    return segment(tongue,251.1,50).fuse(segment(cover,301.1,200)).clean()


def keeper(sign, reach, low, thickness=18):
    """Independent plate and lower register, with the shoulder tab at low."""
    bottom, top = thickness+low, thickness+16
    end = reach+5.25
    outline = [(-10.2,-25),(10.2,-25),(11,-24.2),(11,6),
               (end,bottom),(end,top-.8),(end-.8,top),
               (-10.2,top),(-11,top-.8),(-11,-24.2)]
    plate = (cq.Workplane("XZ",origin=(0,8,0))
             .polyline([(sign*x,z) for x,z in outline]).close().extrude(8).val())
    x0,x1=sorted((sign*(reach+.25),sign*end))
    tab=box(x0,x1,-4,.8,bottom,top-.8)
    sec=[(0,-20.75),(-1.9,-20.75),(-2.5,-20.15),
         (-2.5,-6.85),(-1.9,-6.25),(0,-6.25)]
    regs=[cq.Workplane("YZ",origin=(x,0,0)).polyline(sec).close().extrude(3).val()
          for x in (-11,8)]
    bolt=cq.Solid.makeCylinder(4.25,8,cq.Vector(0,0,-13.5),cq.Vector(0,1,0))
    return plate.fuse(tab,*regs).cut(bolt).clean()


def matches_volume(part, value):
    return abs(part.Volume()-value)<.01


def reference_parts(previous):
    parts=cq.importers.importStep(previous).solids().vals()
    assert len(parts)==24 and all(s.isValid() for s in parts)
    stock,=[p for p in parts if matches_volume(p,78332.40894815483)
            and p.BoundingBox().ymin>0]
    guide,=[p for p in parts if matches_volume(p,357418.96)]
    # Rotate the actual formed stock into the fence pose and trim its end.
    rail=(stock.rotate((0,0,0),(1,0,0),90).translate((-114.4,250.5,-241.5))
          .cut(box(301.1,502,249,279,24,38)))
    left=keeper(-1,146.4,2).translate((-352.5,277.5,0))
    right=keeper(1,50,8.25).translate((251.1,277.5,0))
    changed=[rail,cap(),left,right,guide.translate((0,0,8.5))]
    retained=[p for p in parts if not any(matches_volume(p,v)
              for v in (357418.96,54832.686263708376,17833.139861556276))]
    assert len(retained)==20
    for p,v in zip(changed,(70359.78739199738,39212.5,34028.339861556255,
                           16601.889861556276,357418.96),strict=True):
        assert p.isValid() and len(p.Solids())==1
        assert abs(p.Volume()-v)<.001
    assert abs(keeper(-1,146.4,2,20).Volume()-35505.539861556266)<.001
    assert abs(keeper(1,50,8.25,20).Volume()-17307.889861556272)<.001
    for i,p in enumerate(changed):
        assert all(overlap(p,q)<1e-5 for q in retained+changed[:i])
    # The cap and fence move as one assembly against the end keepers.
    for d in (-.26,-.25,0,.25,.26):
        moved=rail.translate((d,0,0))
        v=[overlap(moved,p) for p in (left,right)]
        if abs(d)<=.25:
            assert max(v)<1e-5
        else:
            assert v[0 if d<0 else 1]>.01
    assert abs(guide.BoundingBox().xmax-rail.BoundingBox().xmax-5)<1e-6
    assert abs(guide.BoundingBox().xmax-changed[1].BoundingBox().xmax-5)<1e-6
    print("Independent low-fence section, cap, retainers and guide: nominal clear.")
    return retained+changed


def check_installation(parts):
    """Sample actual cap insertion, tape contact and stop travel."""
    def part(volume):
        found, = [p for p in parts if matches_volume(p, volume)]
        return found

    rail = part(70359.78739199738)
    cap_part = part(39212.5)
    guide = part(357418.96)
    right = part(16601.889861556276)
    fixed = [p for p in parts if p is not cap_part and p is not guide]
    insertion = (0,.25,.5,1,2,5,10,20,30,40,50,100,150,200,250)
    for distance in insertion:
        moved = cap_part.translate((distance,0,0))
        assert all(overlap(moved,p)<1e-5 for p in fixed)

    # Keep adhesive clear of the holes and the 50 mm insertion tongue.
    tapes = [box(301.1,501.1,a,b,19.25,19.55)
             for a,b in ((253.3,256.3),(271.7,274.7))]
    for tape in tapes:
        assert overlap(tape,rail)<1e-5 and overlap(tape,cap_part)<1e-5
        assert abs(overlap(tape.translate((0,0,-.01)),rail)-6)<1e-4
        assert abs(overlap(tape.translate((0,0,.01)),cap_part)-6)<1e-4
    for distance in insertion:
        moved = cap_part.translate((distance,0,.15))
        assert all(overlap(moved,p)<1e-5 for p in fixed+tapes)
    for lift in (.15,.1,.05,0):
        moved = cap_part.translate((0,0,lift))
        assert all(overlap(moved,p)<1e-5 for p in fixed+tapes)

    # One-axis nominal geometric limits, not combined print tolerances.
    for lift in (-.1,.25):
        moved = cap_part.translate((0,0,lift))
        assert max(overlap(moved,p) for p in (rail,guide,right))<1e-5
    assert overlap(cap_part.translate((0,0,-.11)),rail)>.01
    assert overlap(cap_part.translate((0,0,.26)),right)>.01
    for sign in (-1,1):
        assert overlap(cap_part.translate((0,sign*.2,0)),rail)<1e-5
        assert overlap(cap_part.translate((0,sign*.21,0)),rail)>.01

    stop = [part(v) for v in (37139.57856283387,755.233878705511,4423.362456254428)]
    fixed = [p for p in parts if all(p is not m for m in stop)]
    for center in (-468.9,-450,-400,-350,-300,-250,-200,-150,-100,
                   -50,0,50,100,150,200,250,271.1):
        for moving in stop:
            moved = moving.translate((center+100,0,0))
            assert all(overlap(moved,p)<1e-5 for p in fixed)
    print("Cap insertion, tape lanes, one-axis clearance and stop travel pass.")


def compare_actual(expected, path):
    actual=cq.importers.importStep(path).solids().vals()
    assert len(actual)==25 and all(p.isValid() for p in actual)
    remaining=list(actual)
    for p in expected:
        b=p.BoundingBox()
        q,=[q for q in remaining if abs(q.Volume()-p.Volume())<.05 and
            all(abs(getattr(q.BoundingBox(),axis+end)-getattr(b,axis+end))<.001
                for axis in "xyz" for end in ("min","max"))]
        remaining.remove(q)
        # Allow numerical differences in existing chamfered bodies, not
        # any material change outside the documented design.
        assert abs(p.cut(q).Volume())<.01 and abs(q.cut(p).Volume())<.01
    assert not remaining
    for i,p in enumerate(actual):
        assert all(overlap(p,q)<1e-5 for q in actual[:i])
    print("All 25 exported bodies match the independent assembly and 300 pairs clear.")
    check_installation(actual)


if __name__=="__main__":
    expected=reference_parts(sys.argv[1])
    if len(sys.argv)>2:
        compare_actual(expected,sys.argv[2])
