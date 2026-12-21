"""Independent CadQuery 2.8 construction of the finished MFT supports."""
from math import hypot
import cadquery as cq

RADIUS = 2.0
BEVEL = 0.8
ENTRY = 0.4


def prism(points, rounded, height):
    wire = cq.Workplane("XY").polyline(points).close().val()
    wanted = [points[i] for i in rounded]
    vertices = [v for v in wire.Vertices()
                if any(hypot(v.X-x, v.Y-y) < 1e-7 for x, y in wanted)]
    assert len(vertices) == len(wanted)
    wire = wire.fillet2D(RADIUS, vertices)
    return cq.Solid.extrudeLinear(wire, [], cq.Vector(0, 0, height))


def flat_edges(body, z, exclude_y=None):
    return [e for e in body.Edges()
            if abs(e.Center().z-z) < 1e-7 and e.BoundingBox().zlen < 1e-7
            and (exclude_y is None or not (
                abs(e.Center().y-exclude_y) < 1e-7
                and e.BoundingBox().ylen < 1e-7))]


def support(length=125, wall=5, foot=6, rail_bore=8.5, first=12.5,
            x=35, y=118, pad=30, rib=6, bore=8.5, driver=18, seat=5, rear=False):
    height = 27+foot
    left, right = x-pad/2, x+pad/2
    near, far = y-pad/2, y+pad/2
    root_left = 20 if rear else left
    root_right = right if rear else length-20
    if rear:
        outer = [(0,0), (length,0), (length,wall), (root_right,wall),
                 (right,far), (left,far), (left,near), (root_left,wall), (0,wall)]
        rounds = (2,3,4,5,7,8)
    else:
        outer = [(0,0), (length,0), (length,wall), (root_right,wall),
                 (right,near), (right,far), (left,far), (root_left,wall), (0,wall)]
        rounds = (2,3,5,6,7,8)
    inner = [(root_left+rib,wall), (root_right-rib,wall),
             (right-rib,near), (left+rib,near)]
    frame = prism(outer, rounds, height).cut(prism(inner, range(4), height))
    frame = frame.chamfer(BEVEL, None, flat_edges(frame, height))
    base = prism([(0,0), (length,0), (length,-18), (0,-18)], (2,3), foot)
    base = base.chamfer(BEVEL, None, flat_edges(base, foot, 0))
    body = frame.fuse(base).clean()
    body = body.chamfer(BEVEL, None, flat_edges(body, 0))
    # Cylindrical and conical cuts, independently of the authored revolve.
    for pos in (first, length-first):
        start = cq.Vector(pos,0,foot+13.5)
        axis = cq.Vector(0,1,0)
        r = rail_bore/2
        body = body.cut(cq.Solid.makeCylinder(r, wall, start, axis))
        body = body.cut(cq.Solid.makeCone(r+ENTRY, r, ENTRY, start, axis))
        body = body.cut(cq.Solid.makeCone(r, r+ENTRY, ENTRY,
                         cq.Vector(pos,wall-ENTRY,foot+13.5), axis))
    axis = cq.Vector(0,0,1)
    r, d = bore/2, driver/2
    body = body.cut(cq.Solid.makeCylinder(d, height-seat, cq.Vector(x,y,0), axis))
    body = body.cut(cq.Solid.makeCylinder(r, seat, cq.Vector(x,y,height-seat), axis))
    body = body.cut(cq.Solid.makeCone(d+ENTRY, d, ENTRY, cq.Vector(x,y,0), axis))
    body = body.cut(cq.Solid.makeCone(r, r+ENTRY, ENTRY,
                     cq.Vector(x,y,height-ENTRY), axis)).clean()
    assert body.isValid() and len(body.Solids()) == 1
    return body


if __name__ == "__main__":
    for x in (35,90):
        for p in ({}, {"foot":7}, {"wall":6}, {"y":121}, {"x":x+2},
                  {"rib":7}, {"length":130}, {"rail_bore":9}, {"driver":19}):
            args = {"x":x, "rear":x == 90, **p}
            print(args, support(**args).Volume(), flush=True)
