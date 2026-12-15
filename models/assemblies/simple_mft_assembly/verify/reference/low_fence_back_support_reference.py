"""Check the outside back support against the accepted 23-solid STEP.

Usage: python low_fence_back_support_reference.py previous.step [actual.step]
Previous: source 930a867c, TEST artifact 16910186585.
Requires CadQuery 2.8.0. No imports from the candidate model.
"""
import sys
from itertools import combinations
import cadquery as cq


def bracket(thickness=18):
    top = thickness+6
    outline = [(-49.2,-25),(49.2,-25),(50,-24.2),(50,top-.8),
               (49.2,top),(-49.2,top),(-50,top-.8),(-50,-24.2)]
    body = cq.Workplane("XZ", origin=(0,12,0)).polyline(outline).close().extrude(12).val()
    section = [(0,-20.75),(-1.9,-20.75),(-2.5,-20.15),
               (-2.5,-6.85),(-1.9,-6.25),(0,-6.25)]
    for start, end in ((-50,-37),(-13,13),(37,50)):
        tab = cq.Workplane("YZ", origin=(start,0,0)).polyline(section).close().extrude(end-start).val()
        body = body.fuse(tab)
    for x in (-25,25):
        body = body.cut(cq.Solid.makeCylinder(4.25,12,cq.Vector(x,0,-13.5),cq.Vector(0,1,0)))
    return body.clean()


def overlap(a,b):
    p,q = a.BoundingBox(),b.BoundingBox()
    if not all(getattr(p,k+"max")>getattr(q,k+"min")+1e-7
               and getattr(q,k+"max")>getattr(p,k+"min")+1e-7 for k in "xyz"):
        return 0
    return abs(a.intersect(b).Volume())


def check_parts(parts):
    assert len(parts)==24 and all(s.isValid() for s in parts)
    assert all(overlap(a,b)<1e-5 for a,b in combinations(parts,2))
    support, = [p for p in parts if abs(p.Volume()-59289.03958466885)<.05]
    steel, = [p for p in parts if abs(p.Volume()-70359.78739199738)<.05]
    rear, = [p for p in parts if abs(p.Volume()-78332.40894815483)<.05
             and p.BoundingBox().ymin>0]
    assert abs(overlap(support.translate((0,-.01,0)),steel)-3.6425817238535205)<.001
    for x in (421.1,471.1):
        for dx in (-1.5,0,1.5):
            nut = cq.Solid.makeBox(21,4,14,cq.Vector(x+dx-10.5,272.25,-20.5))
            assert overlap(support,nut)<1e-5
            assert overlap(rear,nut)<1e-5
    print("24 valid solids, 276 pairs clear; steel contact and nut corridors verified.")


def compare(expected, actual):
    remaining = list(actual)
    for p in expected:
        pb = p.BoundingBox()
        q, = [q for q in remaining if abs(p.Volume()-q.Volume())<.05
              and all(abs(getattr(pb,k+d)-getattr(q.BoundingBox(),k+d))<.001
                      for k in "xyz" for d in ("min","max"))]
        remaining.remove(q)
        assert abs(p.cut(q).Volume())<.01 and abs(q.cut(p).Volume())<.01
    assert not remaining
    print("All 24 actual export bodies match the independent reference.")


if __name__=="__main__":
    previous = cq.importers.importStep(sys.argv[1]).solids().vals()
    assert len(previous)==23
    assert abs(bracket(20).Volume()-61689.039584668804)<.001
    expected = previous+[bracket().translate((446.1,277.5,0))]
    check_parts(expected)
    if len(sys.argv)>2:
        actual = cq.importers.importStep(sys.argv[2]).solids().vals()
        compare(expected,actual)
        check_parts(actual)
