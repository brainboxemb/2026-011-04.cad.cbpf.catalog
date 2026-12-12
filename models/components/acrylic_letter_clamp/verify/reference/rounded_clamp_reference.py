"""Offline independent nominal reference, CadQuery 2.8.0; not a CI dependency."""
import cadquery as cq


def ruled_dovetail(x0, x1, z0, z1, a, b, c, d):
    """Loft two independently dimensioned trapezoids in YZ."""
    def wire(x, upper, lower):
        return (
            cq.Workplane("YZ", origin=(x, 0, 0))
            .polyline([(-lower, z0), (lower, z0), (upper, z1), (-upper, z1)])
            .close().val()
        )

    return cq.Solid.makeLoft([wire(x0, a, b), wire(x1, c, d)], ruled=True)


def frame():
    section = [
        (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
        (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
        (-30.2, 5.2), (-30.2, 10), (30.2, 10), (30.2, 5.2),
        (30, 4.7), (30, 3.2), (30.2, 2.7), (30.2, -0.2),
        (26, -0.2), (26, -1.7), (27, -3.2), (33.2, -3.2),
        (33.2, 13), (-33.2, 13),
    ]
    solid = cq.Workplane("XZ").polyline(section).close().extrude(15, both=True)
    solid = solid.edges().fillet(0.2)
    opening = cq.Workplane("XY").sketch().rect(48, 22).vertices().fillet(0.2).finalize()
    solid = solid.cut(opening.extrude(14))
    for sign in (-1, 1):
        socket = ruled_dovetail(sign * 22, sign * 34.2, 10, 13,
                                 5.5, 7.0, 2.45, 3.95)
        solid = solid.cut(socket)
    return solid


def jaw():
    section = [(30.2, 13), (33.2, 13), (33.2, 18.2),
               (28, 18.2), (28, 16.2), (30.2, 16.2)]
    arm = cq.Workplane("XZ").polyline(section).close().extrude(9, both=True)
    key = ruled_dovetail(24, 33.2, 10.2, 13.5, 4.55, 6.2, 2.25, 3.9)
    return arm.edges().fillet(0.2).union(key)


def main():
    base = frame()
    right = jaw()
    left = right.rotate((0, 0, 0), (0, 0, 1), 180)
    wood = cq.Workplane("XY").box(60, 100, 10, centered=(True, True, False))
    parts = [("frame", base), ("right", right), ("left", left), ("wood", wood)]
    for name, part in parts:
        shape = part.val()
        assert shape.isValid()
        assert len(part.solids().vals()) == 1
        bounds = shape.BoundingBox()
        print(name, shape.Volume(tol=1e-7),
              (bounds.xmin, bounds.ymin, bounds.zmin),
              (bounds.xmax, bounds.ymax, bounds.zmax))
    for i, (name_a, a) in enumerate(parts):
        for name_b, b in parts[i + 1:]:
            overlap = a.intersect(b).val().Volume()
            assert abs(overlap) <= 1e-7, (name_a, name_b, overlap)


if __name__ == "__main__":
    main()
