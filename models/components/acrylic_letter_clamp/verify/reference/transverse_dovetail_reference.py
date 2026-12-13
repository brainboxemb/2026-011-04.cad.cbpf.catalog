"""Independent transverse side-key reference (CadQuery 2.8.0)."""
import math
import cadquery as cq
from side_dovetail_reference import letter


def stock(extension):
    left = [(-33.2,-3.2),(-27,-3.2),(-26,-1.7),(-26,-.2),
            (-30.2,-.2),(-30.2,2.7),(-30,3.2),(-30,4.7),
            (-30.2,5.2),(-30.2,10)]
    right = [(-x,z) for x,z in reversed(left)]
    mouth = 33.2 + extension
    section = left + right + [(33.2,7),(mouth,7),(mouth,15),(33.2,15),
        (33.2,13),(-33.2,13),(-33.2,15),(-mouth,15),(-mouth,7),(-33.2,7)]
    body = cq.Workplane("XZ").polyline(section).close().extrude(28, both=True)
    t = 3 * math.sqrt(2)
    side = [(t,0),(10,-7),(24,-7),(24,7),(10,7)]
    end = [(0,t),(10,13),(24,13),(24,29),(-24,29),(-24,13),(-10,13)]
    for points in (side,[(-x,y) for x,y in side],end,[(x,-y) for x,y in end]):
        body = body.cut(cq.Workplane("XY", origin=(0,0,10)).polyline(points).close().extrude(4))
    for center, length in ((0,12),(23,18),(-23,18)):
        body = body.cut(cq.Workplane("XY", origin=(0,center,-4.2)).rect(90,length).extrude(11.2))
    return body


def key_section(x, center, male=False):
    bottom, top, lower, upper = (8.8,13.2,3.7,2.6) if male else (8.6,13.4,4,2.8)
    return cq.Workplane("YZ", origin=(x,0,0)).polyline([
        (center-lower,bottom),(center+lower,bottom),
        (center+upper,top),(center-upper,top)]).close()


def frame(extension, radius):
    body = stock(extension)
    mouth = 33.2 + extension
    for y in (-20,0,20):
        tool = key_section(mouth+1,y).extrude(-4)
        body = body.cut(tool).cut(tool.mirror("YZ"))
    return body.edges().fillet(radius)


def jaw(extension, radius):
    face = 33.2 + extension + .2
    body = cq.Workplane("XZ").polyline([
        (face,8),(face+3,8),(face+3,18.2),(28,18.2),
        (28,16.2),(face,16.2)]).close().extrude(27,both=True)
    for y in (-20,0,20):
        body = body.union(key_section(face+.5,y,True).extrude(-3.5))
    return body.edges().fillet(radius)


def check(extension, radius):
    base = frame(extension,radius)
    right = jaw(extension,radius)
    left = right.rotate((0,0,0),(0,0,1),180)
    wood = cq.Workplane("XY").box(60,100,10,centered=(True,True,False))
    acrylic = letter()
    parts = [("frame",base),("right",right),("left",left),("wood",wood),("letter",acrylic)]
    print("CASE", extension, radius)
    for name, part in parts:
        shape = part.val()
        b = shape.BoundingBox()
        assert shape.isValid() and len(part.solids().vals()) == 1, name
        print(name, shape.Volume(tol=1e-7), (b.xmin,b.ymin,b.zmin), (b.xmax,b.ymax,b.zmax))
    for i, (na,a) in enumerate(parts):
        for nb,b in parts[i+1:]:
            assert abs(a.intersect(b).val().Volume()) <= 1e-7, (na,nb)
    # Bound every X translation from 0 to 10 mm. The lip box
    # includes the concave R0.2 blend; the collars bound key-root blends.
    face = 33.2 + extension + .2
    envelope = cq.Workplane("XY", origin=(face+6.5,0,8)).box(
        13,54,10.2,centered=(True,True,False))
    lip = cq.Workplane("XY", origin=((28+face+13)/2,0,16)).box(
        face+13-28,54,2.2,centered=(True,True,False))
    envelope = envelope.union(lip)
    for y in (-20,0,20):
        key = key_section(face+.5+10,y,True).extrude(-13.5)
        collar = cq.Workplane("XY", origin=(face+5.15,y,8.5)).box(
            10.7,8.2,5,centered=(True,True,False))
        envelope = envelope.union(key).union(collar)
    assert abs(right.cut(envelope).val().Volume()) <= 1e-7
    for fixed in (base,wood,acrylic,left):
        assert abs(envelope.intersect(fixed).val().Volume()) <= 1e-7
    for offset in (10,6,4,3,2,1,.5,0):
        moved = right.translate((offset,0,0))
        for name,fixed in (("frame",base),("wood",wood),("letter",acrylic),("left",left)):
            assert abs(moved.intersect(fixed).val().Volume()) <= 1e-7, (offset,name)


if __name__ == "__main__":
    for extension,radius in ((4,.2),(5,.2),(4,.15)):
        check(extension,radius)
