"""Independent staged finishing reference for Change 0175 (CadQuery 2.8)."""
from math import isclose, pi

import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface

from support_free_reference import box, corner


def bevel(body, edges, distance):
    return body.newObject(edges).chamfer(distance)


def finish(p):
    """Construct the beveled stock, then remove the original tool passages."""
    arm = p.get("arm", 75)
    foot = p.get("foot", 6)
    wall = p.get("wall", 5)
    leg = p.get("leg", 55)
    height = 27 + foot
    z = foot + 13.5
    stock = cq.Workplane("XY").polyline([
        (0, 0), (arm, 0), (arm, wall), (leg-wall, wall),
        (wall, leg-wall), (wall, arm), (0, arm),
    ]).close().extrude(height)
    edges = []
    for edge in stock.edges().vals():
        x, y, zz = edge.Center().toTuple()
        bb = edge.BoundingBox()
        vertical = bb.zlen > 0 and bb.xlen < 1e-7 and bb.ylen < 1e-7
        at_end = abs(x-arm) < 1e-7 or abs(y-arm) < 1e-7
        if abs(zz-height) < 1e-7 or (vertical and at_end):
            edges.append(edge)
    stock = bevel(stock, edges, 0.8)
    feet = (cq.Workplane("XY").moveTo(0, 0).lineTo(arm, 0).lineTo(arm, -18)
            .lineTo(0, -18).radiusArc((-18, 0), 18).lineTo(-18, arm)
            .lineTo(0, arm).close().extrude(foot))
    edges = []
    for edge in feet.edges().vals():
        x, y, zz = edge.Center().toTuple()
        bb = edge.BoundingBox()
        vertical = bb.zlen > 0 and bb.xlen < 1e-7 and bb.ylen < 1e-7
        at_end = abs(x-arm) < 1e-7 or abs(y-arm) < 1e-7
        if (x < 0 or y < 0) and (abs(zz-foot) < 1e-7 or (vertical and at_end)):
            edges.append(edge)
    body = stock.union(bevel(feet, edges, 0.8))
    body = bevel(body, [e for e in body.edges().vals()
                        if abs(e.Center().z) < 1e-7 and e.BoundingBox().zlen < 1e-7], 0.8)
    first, second = p.get("first", 12.5), p.get("second", 62.5)
    first_x, second_x = p.get("first_x", first), p.get("second_x", second)
    for axis, stations in (("y", (first_x, second_x)), ("x", (first, second))):
        for pos in stations:
            points = [(pos-7, z-7), (pos+7, z-7), (pos+7, z+3),
                      (pos, z+10), (pos-7, z+3)]
            if axis == "y":
                tool = cq.Workplane("XZ", origin=(0, wall, 0)).polyline(points).close().extrude(-arm)
            else:
                tool = cq.Workplane("YZ", origin=(wall, 0, 0)).polyline(points).close().extrude(arm)
            body = body.cut(tool.intersect(box(wall, arm, wall, arm, 0, height)))
    original = corner(**p)
    # Derive the original drill and screw cutters from explicit independent
    # primitive geometry rather than from the authored CBPF model.
    unfinished = corner_stock_with_passages(p)
    body = body.cut(unfinished.cut(original))
    edges = []
    for edge in body.edges().vals():
        x, y, zz = edge.Center().toTuple()
        if edge.geomType() != "CIRCLE":
            continue
        top_bottom = (abs(zz) < 1e-7 or abs(zz-height) < 1e-7) and x > 0 and y > 0
        rail_side = (abs(x) < 1e-7 or abs(y) < 1e-7) and zz > foot
        if top_bottom or rail_side:
            edges.append(edge)
    assert len(edges) == 6
    return miter_convex_corners(bevel(body, edges, 0.4), p)


def miter_convex_corners(body, p):
    """Use three intersecting 45-degree planes at each three-way corner.

    For inward local coordinates u,v,w and setback c, the intended
    chamfers satisfy u+v >= c, u+w >= c and v+w >= c. CadQuery's
    simultaneous bevel also cuts the triangle u+v+w >= 2*c. Restore
    the analytically defined tetrahedron between that extra plane
    and the common point (c/2,c/2,c/2). Each volume is c**3/12.
    """
    c = 0.8
    arm, foot, wall = p.get("arm", 75), p.get("foot", 6), p.get("wall", 5)
    height = 27 + foot
    corners = (
        ((arm, 0, height), (-1, 1, -1)),
        ((arm, wall, height), (-1, -1, -1)),
        ((0, arm, height), (1, -1, -1)),
        ((wall, arm, height), (-1, -1, -1)),
        ((arm, -18, foot), (-1, 1, -1)),
        ((-18, arm, foot), (1, -1, -1)),
    )
    for vertex, signs in corners:
        local = ((0,c,c), (c,0,c), (c,c,0), (c/2,c/2,c/2))
        points = [cq.Vector(*(a+s*v for a,s,v in zip(vertex, signs, uv, strict=True)))
                  for uv in local]
        faces = [cq.Face.makeFromWires(cq.Wire.makePolygon(
            [points[i] for i in indices], close=True))
            for indices in ((0,2,1), (0,1,3), (1,2,3), (2,0,3))]
        solid = cq.Solid.makeSolid(cq.Shell.makeShell(faces))
        if solid.Volume() < 0:
            solid = solid.reverse()
        assert solid.isValid() and abs(solid.Volume()-c**3/12) < 1e-8
        body = body.union(cq.Workplane(obj=solid))
    return body


def corner_stock_with_passages(p):
    """Independent original stock before round holes."""
    arm, foot, wall = p.get("arm", 75), p.get("foot", 6), p.get("wall", 5)
    leg, height, z = p.get("leg", 55), 27 + foot, foot + 13.5
    first, second = p.get("first", 12.5), p.get("second", 62.5)
    first_x, second_x = p.get("first_x", first), p.get("second_x", second)
    walls = box(0, arm, 0, wall, 0, height).union(box(0, wall, 0, arm, 0, height))
    core = cq.Workplane("XY").polyline([(0, 0), (leg, 0), (0, leg)]).close().extrude(height)
    for axis, stations in (("y", (first_x, second_x)), ("x", (first, second))):
        for pos in stations:
            points = [(pos-7, z-7), (pos+7, z-7), (pos+7, z+3),
                      (pos, z+10), (pos-7, z+3)]
            if axis == "y":
                tool = cq.Workplane("XZ", origin=(0, wall, 0)).polyline(points).close().extrude(-arm)
            else:
                tool = cq.Workplane("YZ", origin=(wall, 0, 0)).polyline(points).close().extrude(arm)
            core = core.cut(tool)
    feet = (cq.Workplane("XY").moveTo(0, 0).lineTo(arm, 0).lineTo(arm, -18)
            .lineTo(0, -18).radiusArc((-18, 0), 18).lineTo(-18, arm)
            .lineTo(0, arm).close().extrude(foot))
    return walls.union(core).union(feet)


def check(p):
    body = finish(p)
    assert body.val().isValid() and len(body.solids().vals()) == 1
    assert abs(body.cut(corner(**p)).val().Volume()) < 1e-6
    foot, wall, arm = p.get("foot", 6), p.get("wall", 5), p.get("arm", 75)
    height, z = 27 + foot, foot + 13.5
    bb = body.val().BoundingBox()
    assert all(abs(a-b) < 1e-6 for a,b in zip(
        (bb.xmin, bb.ymin, bb.zmin, bb.xmax, bb.ymax, bb.zmax),
        (-18, -18, 0, arm, arm, height), strict=True))
    radius = 7 if wall == 5 else 6.5
    first, second = p.get("first", 12.5), p.get("second", 62.5)
    for axis, stations in (("y", (p.get("first_x", first), p.get("second_x", second))),
                           ("x", (first, second))):
        plane = "XZ" if axis == "y" else "YZ"
        origin = (0, wall, 0) if axis == "y" else (wall, 0, 0)
        for pos in stations:
            sweep = cq.Workplane(plane, origin=origin).center(pos, z).circle(radius).extrude(
                -arm if axis == "y" else arm)
            assert abs(sweep.intersect(body).val().Volume()) < 1e-6
    sx, sy = p.get("sx", 20), p.get("sy", 20)
    seat = height-p.get("seat", 5)
    upper = seat+2.5
    head = cq.Workplane("XY", origin=(sx, sy, 0)).circle(5.25).extrude(seat)
    assert abs(head.intersect(body).val().Volume()) < 1e-6
    shell = (cq.Workplane("XZ", origin=(sx, sy, 0))
             .polyline([(5.25, seat), (5.35, seat), (2.85, upper), (2.75, upper)])
             .close().revolve(360, (0, 0), (0, 1)))
    assert abs(shell.intersect(body).val().Volume()-shell.val().Volume()) < 1e-6
    driver_area = 0
    cone_area = 0
    lengths = []
    for face in body.faces().vals():
        if face.geomType() == "CONE":
            cone = BRepAdaptor_Surface(face.wrapped).Cone()
            apex = cone.Apex()
            if all(abs(a-b) < 1e-6 for a,b in zip(apex.Coord(), (sx,sy,seat+5.25), strict=True)):
                cone_area += face.Area()
        elif face.geomType() == "CYLINDER":
            cylinder = BRepAdaptor_Surface(face.wrapped).Cylinder()
            loc, axis = cylinder.Location(), cylinder.Axis().Direction()
            r = cylinder.Radius()
            if abs(r-p.get("driver", 14)/2) < 1e-6 and abs(abs(axis.Z())-1) < 1e-6:
                if abs(loc.X()-sx) < 1e-6 and abs(loc.Y()-sy) < 1e-6:
                    driver_area += face.Area()
            if abs(r-p.get("diam", 8.5)/2) < 1e-6 and abs(axis.Z()) < 1e-6:
                lengths.append(face.Area()/(2*pi*r))
    assert len(lengths) == 4 and all(isclose(v, wall-0.4, abs_tol=1e-6) for v in lengths)
    print(p, body.val().Volume(), cone_area, driver_area, flush=True)
    return body


if __name__ == "__main__":
    p = {}
    check(p)
    for key, value in (("arm", 80), ("foot", 7), ("wall", 6), ("diam", 9),
                       ("second", 65), ("seat", 4.5), ("driver", 15),
                       ("sx", 19), ("sy", 19)):
        p[key] = value
        check(p)
    check({"first_x": 31.5, "second_x": 56.5})
