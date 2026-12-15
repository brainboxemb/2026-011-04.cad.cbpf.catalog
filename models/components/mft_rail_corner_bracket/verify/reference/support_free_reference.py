"""Independent CadQuery 2.8 reference for the flat-printed MFT corner."""
import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY", origin=((x0+x1)/2, (y0+y1)/2, z0)).box(
        x1-x0, y1-y0, z1-z0, centered=(True, True, False))


def corner(arm=75, foot=6, wall=5, diam=8.5, second=62.5, seat=5,
           driver=14, sx=20, sy=20, leg=55, first=12.5,
           first_x=None, second_x=None):
    h = 27 + foot
    z = foot + 13.5
    first_x = first if first_x is None else first_x
    second_x = second if second_x is None else second_x
    walls = box(0, arm, 0, wall, 0, h).union(box(0, wall, 0, arm, 0, h))
    core = cq.Workplane("XY").polyline([(0, 0), (leg, 0), (0, leg)]).close().extrude(h)
    for axis, positions in (("y", (first_x, second_x)), ("x", (first, second))):
        for p in positions:
            points = [(p-7, z-7), (p+7, z-7), (p+7, z+3),
                      (p, z+10), (p-7, z+3)]
            if axis == "y":
                tool = cq.Workplane("XZ", origin=(0, wall, 0)).polyline(points).close().extrude(-arm)
            else:
                tool = cq.Workplane("YZ", origin=(wall, 0, 0)).polyline(points).close().extrude(arm)
            core = core.cut(tool)
    body = walls.union(core)
    feet = (cq.Workplane("XY").moveTo(0, 0).lineTo(arm, 0).lineTo(arm, -18)
            .lineTo(0, -18).radiusArc((-18, 0), 18).lineTo(-18, arm)
            .lineTo(0, arm).close().extrude(foot))
    body = body.union(feet)
    for p in (first_x, second_x):
        body = body.cut(cq.Workplane("XZ", origin=(0, wall, 0)).center(p, z)
                        .circle(diam/2).extrude(wall))
    for p in (first, second):
        body = body.cut(cq.Workplane("YZ").center(p, z).circle(diam/2).extrude(wall))
    r, head, bore = driver/2, 5.25, 2.75
    underside = h-seat
    lower, upper = underside-(r-head), underside+head-bore
    tool = (cq.Workplane("XZ", origin=(sx, sy, 0))
            .polyline([(0, 0), (r, 0), (r, lower), (bore, upper), (bore, h+1), (0, h+1)])
            .close().revolve(360, (0, 0), (0, 1)))
    return body.cut(tool)


def check(p):
    body = corner(**p)
    assert body.val().isValid() and len(body.solids().vals()) == 1
    foot, wall, arm = p.get("foot", 6), p.get("wall", 5), p.get("arm", 75)
    z = foot + 13.5
    radius = 7 if wall == 5 else 6.5
    for axis, positions in (("y", (p.get("first_x", 12.5), p.get("second_x", p.get("second", 62.5)))),
                            ("x", (12.5, p.get("second", 62.5)))):
        plane = "XZ" if axis == "y" else "YZ"
        origin = (0, wall, 0) if axis == "y" else (wall, 0, 0)
        for pos in positions:
            sweep = cq.Workplane(plane, origin=origin).center(pos, z).circle(radius).extrude(
                -arm if axis == "y" else arm)
            assert abs(sweep.intersect(body).val().Volume()) < 1e-6
    sx, sy = p.get("sx", 20), p.get("sy", 20)
    seat = 27+foot-p.get("seat", 5)
    upper = seat+2.5
    head = cq.Workplane("XY", origin=(sx, sy, 0)).circle(5.25).extrude(seat)
    assert abs(head.intersect(body).val().Volume()) < 1e-6
    shell = (cq.Workplane("XZ", origin=(sx, sy, 0))
             .polyline([(5.25, seat), (5.35, seat), (2.85, upper), (2.75, upper)])
             .close().revolve(360, (0, 0), (0, 1)))
    assert abs(shell.intersect(body).val().Volume()-shell.val().Volume()) < 1e-6
    driver_area = 0
    cone_area = 0
    for face in body.faces().vals():
        if face.geomType() == "CONE":
            cone_area += face.Area()
        elif face.geomType() == "CYLINDER":
            cylinder = BRepAdaptor_Surface(face.wrapped).Cylinder()
            loc, axis = cylinder.Location(), cylinder.Axis().Direction()
            if (abs(cylinder.Radius()-p.get("driver", 14)/2) < 1e-6
                    and abs(abs(axis.Z())-1) < 1e-6
                    and abs(loc.X()-sx) < 1e-6 and abs(loc.Y()-sy) < 1e-6):
                driver_area += face.Area()
    print(p, body.val().Volume(), cone_area, driver_area, flush=True)


if __name__ == "__main__":
    p = {}
    check(p)
    for k, v in (("arm", 80), ("foot", 7), ("wall", 6), ("diam", 9),
                 ("second", 65), ("seat", 4.5), ("driver", 15), ("sx", 19), ("sy", 19)):
        p[k] = v
        check(p)
    check({"first_x": 31.5, "second_x": 56.5})
