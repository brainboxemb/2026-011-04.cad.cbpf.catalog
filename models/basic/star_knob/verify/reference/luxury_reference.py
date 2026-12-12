"""Independent nominal luxury-knob reference (manual CadQuery 2.8.0 / OCCT).

Not a catalog CI dependency. Run separately to reproduce the geometric reference.
The model is constructed independently with six explicit cylinder cuts.
"""
from math import cos, pi, sin, sqrt

import cadquery as cq


def reference():
    r, stem, height, crown, rim, station, relief = 27, 14, 35, 130, 16, 39, 17
    top = height - (crown - sqrt(crown**2 - r**2))
    shoulder = top - rim
    mid = height - (crown - sqrt(crown**2 - (r / 2)**2))
    # Place the seam in a removed relief, not on a retained outer land.
    body = (cq.Workplane("XZ").moveTo(0, 0).lineTo(stem, 0)
            .lineTo(stem, shoulder).lineTo(r, shoulder).lineTo(r, top)
            .threePointArc((r / 2, mid), (0, height)).close()
            .revolve(360, (0, 0), (0, 1)).val()
            .rotate((0, 0, 0), (0, 0, 1), 30))
    for i in range(6):
        x, y = station * sin(i*pi/3), station * cos(i*pi/3)
        cutter = (cq.Solid.makeCylinder(relief, 40)
                  .rotate((0, 0, 0), (0, 0, 1), 90-i*60)
                  .translate((x, y, 0)))
        body = body.cut(cutter)
    vertical = [e for e in body.Edges() if e.geomType() == "LINE"
                and abs(e.BoundingBox().zlen-rim) < 1e-6
                and e.BoundingBox().xlen < 1e-6
                and e.BoundingBox().ylen < 1e-6]
    assert len(vertical) == 12
    body = body.fillet(2, vertical)
    # Select the crown boundary by surface geometry; exclude the pole seam.
    upper = [e for f in body.Faces() if f.geomType() == "SPHERE"
             for e in f.Edges()
             if e.BoundingBox().zmin > top-1e-5
             and e.BoundingBox().zmax < height-1e-5]
    assert len(upper) == 25
    body = body.fillet(2, upper)

    def stem_ring(z):
        edges = [e for e in body.Edges() if e.geomType() == "CIRCLE"
                 and abs(e.BoundingBox().zmin-z) < 1e-6
                 and abs(e.BoundingBox().xlen-2*stem) < 1e-6
                 and e.BoundingBox().zlen < 1e-6]
        assert len(edges) == 1
        return edges

    body = body.fillet(2, stem_ring(shoulder))
    body = body.chamfer(1, 1, stem_ring(0))
    body = body.cut(cq.Solid.makeCylinder(5, 20, cq.Vector(0, 0, 0)))
    assert body.isValid()
    return body


if __name__ == "__main__":
    body = reference()
    for tolerance in (1e-4, 1e-6, 1e-8, 1e-10):
        print(tolerance, body.Volume(tolerance))
    box = body.BoundingBox()
    print("Bounds", (box.xmin, box.ymin, box.zmin),
          (box.xmax, box.ymax, box.zmax))
