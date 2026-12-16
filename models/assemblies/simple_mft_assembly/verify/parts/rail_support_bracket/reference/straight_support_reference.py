"""Independent CadQuery 2.8 concept for the MFT right-extension support."""
from math import hypot

import cadquery as cq


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0,y0,z0))


def bevel(body, predicate, size):
    return body.newObject([e for e in body.edges().vals()
                          if predicate(e,e.Center(),e.BoundingBox())]).chamfer(size)


def plane_bevel(body, outline, height, c, vertical, top):
    """Intersect the intended equal-setback bevel planes at each corner.

    The outline is counterclockwise. Vertical edges use equal distances
    along adjoining sides; top edges use a 45-degree plane. Independent
    prism cuts retain the common plane intersection, without the extra
    corner clipping introduced by the simultaneous CadQuery chamfer.
    """
    for i in vertical:
        x, y = outline[i]
        p, q = outline[i-1], outline[(i+1) % len(outline)]

        def setback(a):
            d = hypot(a[0]-x, a[1]-y)
            return x+c*(a[0]-x)/d, y+c*(a[1]-y)/d

        tool = cq.Workplane("XY").polyline([
            (x,y), setback(p), setback(q),
        ]).close().extrude(height)
        body = body.cut(tool)
    for i in top:
        x, y = outline[i]
        u, v = outline[(i+1) % len(outline)]
        d = hypot(u-x, v-y)
        dx, dy = (u-x)/d, (v-y)/d
        plane = cq.Plane(origin=(x-100*dx,y-100*dy,0),
                         xDir=(-dy,dx,0), normal=(dx,dy,0))
        tool = cq.Workplane(plane).polyline([
            (-100,height-c-100), (c+100,height+100), (-100,height+100),
        ]).close().extrude(d+200)
        body = body.cut(tool)
    return body


def support(length=75, depth=35, wall=5, foot=6, bore=8.5, first=12.5,
            second=None, screw_y=22, driver=14, seat=5, finish=True):
    height, z, shoulder = 27+foot, foot+13.5, 0.3*length
    second = length-first if second is None else second
    stock = cq.Workplane("XY").polyline([
        (0,0),(length,0),(length,wall),(length-shoulder,depth),
        (shoulder,depth),(0,wall)]).close().extrude(height)
    feet = box(0,length,-18,0,0,foot)
    if finish:
        outline = [(0,0),(length,0),(length,wall),
                   (length-shoulder,depth),(shoulder,depth),(0,wall)]
        stock = plane_bevel(stock, outline, height, 0.8, range(6), range(6))
        feet = plane_bevel(feet, [(0,-18),(length,-18),(length,0),(0,0)],
                           foot, 0.8, (0,1), (0,1,3))
    body = stock.union(feet)
    if finish:
        body = bevel(body, lambda e,c,b: abs(c.z)<1e-7 and b.zlen<1e-7, 0.8)
    for pos in (first,second):
        points = [(pos-7,z-7),(pos+7,z-7),(pos+7,z+3),(pos,z+10),(pos-7,z+3)]
        tool = cq.Workplane("XZ",origin=(0,wall,0)).polyline(points).close().extrude(-depth)
        body = body.cut(tool)
        body = body.cut(cq.Solid.makeCylinder(
            bore/2,wall,cq.Vector(pos,0,z),cq.Vector(0,1,0)))
        if finish:
            body = body.cut(cq.Solid.makeCone(
                bore/2+0.4,bore/2,0.4,cq.Vector(pos,0,z),cq.Vector(0,1,0)))
    r, head, b = driver/2, 5.25, 2.75
    seat_z = height-seat
    lower, upper = seat_z-r+head, seat_z+head-b
    points = [(0,0),(r,0),(r,lower),(b,upper),(b,height+1),(0,height+1)]
    if finish:
        points = [(0,0),(r+0.4,0),(r,0.4),(r,lower),(b,upper),
                  (b,height-0.4),(b+0.4,height),(b+0.4,height+1),(0,height+1)]
    for x in (length/2-12.5, length/2+12.5):
        tool = cq.Workplane("XZ",origin=(x,screw_y,0)).polyline(
            points).close().revolve(360,(0,0),(0,1))
        body = body.cut(tool)
    return body


def check(p):
    body = support(**p)
    assert len(body.solids().vals()) == 1 and body.val().isValid()
    assert body.cut(support(**p,finish=False)).val().Volume() < 1e-6
    length, foot, wall, depth = (p.get(k,v) for k,v in (
        ("length",75),("foot",6),("wall",5),("depth",35)))
    z, h = foot+13.5, foot+27
    first = p.get("first",12.5)
    for pos in (first,p.get("second",length-first)):
        sweep = cq.Solid.makeCylinder(7,depth,cq.Vector(pos,wall,z),cq.Vector(0,1,0))
        assert body.intersect(sweep).val().Volume() < 1e-6
    sx, sy, seat = length/2, p.get("screw_y",22), h-p.get("seat",5)
    upper = seat+2.5
    for sx in (length/2-12.5, length/2+12.5):
        head = cq.Solid.makeCylinder(5.25,seat,cq.Vector(sx,sy,0),cq.Vector(0,0,1))
        assert body.intersect(head).val().Volume() < 1e-6
        shell = cq.Workplane("XZ",origin=(sx,sy,0)).polyline([
            (5.25,seat),(5.35,seat),(2.85,upper),(2.75,upper)
        ]).close().revolve(360,(0,0),(0,1))
        assert abs(body.intersect(shell).val().Volume()-shell.val().Volume()) < 1e-6
    print(p,body.val().Volume(),flush=True)
    return body


if __name__ == "__main__":
    for parameters in ({},{"foot":7},{"wall":6},{"depth":38},{"bore":9},
                       {"length":80},{"screw_y":24},{"driver":15}):
        check(parameters)
