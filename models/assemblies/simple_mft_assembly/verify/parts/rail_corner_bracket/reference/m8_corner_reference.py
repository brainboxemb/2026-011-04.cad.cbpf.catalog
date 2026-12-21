"""Independent finished M8 corner support, CadQuery 2.8.

Construct rounded stock and apply solid cylinder/cone cuts rather than
reusing the CBPF feature implementation. The rear is an exact reflection.
"""
from math import hypot, sqrt
import cadquery as cq


def prism(points, rounded, height):
    wire = cq.Workplane("XY").polyline(points).close().val()
    wanted = [points[i] for i in rounded]
    vertices = [v for v in wire.Vertices()
                if any(hypot(v.X-x, v.Y-y) < 1e-7 for x, y in wanted)]
    assert len(vertices) == len(wanted)
    wire = wire.fillet2D(2, vertices)
    return cq.Solid.extrudeLinear(wire, [], cq.Vector(0, 0, height))


def flat_edges(body, z):
    return [edge for edge in body.Edges()
            if abs(edge.Center().z-z) < 1e-7 and edge.BoundingBox().zlen < 1e-7]


def corner(arm=75, long=145, wall=5, foot=6, x=34, y=118, pad=30,
           rib=6, rail_bore=8.5, first=12.5, second=62.5,
           bore=8.5, driver=18, seat=5):
    h = 27 + foot
    left, right = x-pad/2, x+pad/2
    near, far = y-pad/2, y+pad/2
    outline = [(0,0), (arm,0), (arm,wall), (right,wall),
               (right,far), (left,far), (wall,far+2), (wall,long), (0,long)]
    windows = [
        [(wall,wall), (right-rib,wall), (right-rib,near), (left,near), (wall,near-8)],
        [(wall,near-8+rib), (left,near+rib), (left,far-rib), (wall,far+2-rib)],
    ]
    stock = prism(outline, (2,3,4,5,6,7), h)
    for window in windows:
        stock = stock.cut(prism(window, range(len(window)), h))
    stock = stock.chamfer(0.8, None, flat_edges(stock, h))

    wire = (cq.Workplane("XY").moveTo(0,0).lineTo(arm,0).lineTo(arm,-18)
            .lineTo(0,-18).threePointArc((-18/sqrt(2),-18/sqrt(2)),(-18,0))
            .lineTo(-18,long).lineTo(0,long).close().val())
    vertices = [v for v in wire.Vertices()
                if (abs(v.X-arm)<1e-7 and abs(v.Y+18)<1e-7)
                or (abs(v.X+18)<1e-7 and abs(v.Y-long)<1e-7)]
    wire = wire.fillet2D(2, vertices)
    base = cq.Solid.extrudeLinear(wire, [], cq.Vector(0,0,foot))
    edges = [e for e in flat_edges(base,foot)
             if not ((abs(e.Center().x)<1e-7 and e.BoundingBox().xlen<1e-7)
                     or (abs(e.Center().y)<1e-7 and e.BoundingBox().ylen<1e-7))]
    base = base.chamfer(0.8, None, edges)
    body = stock.fuse(base).clean()
    body = body.chamfer(0.8, None, flat_edges(body,0))

    for direction in ("x", "y"):
        for position in (first, second):
            z, radius = foot+13.5, rail_bore/2
            start = cq.Vector(0,position,z) if direction=="x" else cq.Vector(position,0,z)
            axis = cq.Vector(1,0,0) if direction=="x" else cq.Vector(0,1,0)
            body = body.cut(cq.Solid.makeCylinder(radius,wall,start,axis))
            body = body.cut(cq.Solid.makeCone(radius+0.4,radius,0.4,start,axis))
            body = body.cut(cq.Solid.makeCone(radius,radius+0.4,0.4,start+axis*(wall-0.4),axis))
            # The extra tool length avoids coplanar caps at the wall faces.
            body = body.cut(cq.Solid.makeCylinder(radius+0.4,1,start-axis,axis))
            body = body.cut(cq.Solid.makeCylinder(radius+0.4,1,start+axis*wall,axis))
    axis = cq.Vector(0,0,1)
    a, b = driver/2, bore/2
    body = body.cut(cq.Solid.makeCylinder(a,h-seat,cq.Vector(x,y,0),axis))
    body = body.cut(cq.Solid.makeCylinder(b,seat,cq.Vector(x,y,h-seat),axis))
    body = body.cut(cq.Solid.makeCone(a+0.4,a,0.4,cq.Vector(x,y,0),axis))
    body = body.cut(cq.Solid.makeCone(b,b+0.4,0.4,cq.Vector(x,y,h-0.4),axis)).clean()
    assert body.isValid() and len(body.Solids()) == 1
    return body


def check_rail_access(body):
    """Check the complete local shaft envelope, not a ray to infinity."""
    for axis in ("x", "y"):
        for station in (12.5, 62.5):
            point = cq.Vector(-1, station, 19.5) if axis == "x" else cq.Vector(station, -1, 19.5)
            direction = cq.Vector(1, 0, 0) if axis == "x" else cq.Vector(0, 1, 0)
            cylinder = cq.Solid.makeCylinder(4.25, 26, point, direction)
            assert body.intersect(cylinder).Volume() < 1e-7


if __name__ == "__main__":
    for parameters in ({}, {"foot":7}, {"wall":6}, {"arm":80}, {"long":150},
                       {"x":36}, {"y":120}, {"rib":7}, {"rail_bore":9},
                       {"driver":19}, {"seat":4.5}):
        body = corner(**parameters)
        if not parameters:
            check_rail_access(body)
        print(parameters, body.Volume(), flush=True)
