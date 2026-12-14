"""Two distinct upper handle panels, sharing the stock and relief construction.

The electrical cutouts differ between the left and right references. They
are not interchangeable linked occurrences.
"""

from math import sqrt

from cbpf import *


def _relieved_rectangle(width_mm, height_mm, radius_mm, x_offset_mm, cx, cy):
    """Rectangle with the four circular dogbone cutter reliefs."""
    dx = x_offset_mm
    dy = sqrt(radius_mm**2 - dx**2)
    left = cx - width_mm / 2
    right = cx + width_mm / 2
    bottom = cy - height_mm / 2
    top = cy + height_mm / 2
    return Path2D([
        Start(left + 2 * dx, bottom),
        LineTo(right - 2 * dx, bottom),
        ArcTo(through=(right, bottom), end=(right, bottom + 2 * dy)),
        LineTo(right, top - 2 * dy),
        ArcTo(through=(right, top), end=(right - 2 * dx, top)),
        LineTo(left + 2 * dx, top),
        ArcTo(through=(left, top), end=(left, top - 2 * dy)),
        LineTo(left, bottom + 2 * dy),
        ArcTo(through=(left, bottom), end=(left + 2 * dx, bottom)),
        Close(),
    ])


def _stock(width_mm, height_mm, thickness_mm):
    return Box(width_mm, height_mm, thickness_mm).fillet(1, edges=Edges.VERTICAL)


@component
class LeftUpperHandlePanel:
    def __init__(self, width_mm=138.5, height_mm=127.5, thickness_mm=12):
        self.width_mm = width_mm
        self.height_mm = height_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = _stock(self.width_mm, self.height_mm, self.thickness_mm)
        center_y = -self.height_mm / 2 + 20
        # Square opening on one side and two 18.3 × 15.5 mm relieved openings
        # on the opposite side, spaced 29.6 mm.
        with Sketch("Square opening", plane=body.face(Faces.TOP)) as sketch:
            Rectangle2D(25, 25).move(x=-35, y=center_y)
        body = body - sketch.extrude(through_all=True)
        with Sketch("Relieved connector opening", plane=body.face(Faces.TOP)) as sketch:
            _relieved_rectangle(18.3, 15.5, 1.6, 1.6 / sqrt(2), 15.2, center_y)
        cut = sketch.extrude(through_all=True)
        body = body - cut
        body = body.linear_pattern(cut, count=2, spacing=29.6)
        # Common 4 mm underside clearance for the pair.
        recess = Box(60, 25, 5).move(
            x=30, y=center_y + 2.5, z=-self.thickness_mm / 2 + 1.5
        )
        return (body - recess).mirror(Plane.XY)


@component
class RightUpperHandlePanel:
    def __init__(self, width_mm=138.5, height_mm=127.5, thickness_mm=12):
        self.width_mm = width_mm
        self.height_mm = height_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = _stock(self.width_mm, self.height_mm, self.thickness_mm)
        center_y = -self.height_mm / 2 + 20
        body = self._cut_connector_openings(body, center_y)
        return self._drill_recessed_bores(body)

    def _cut_connector_openings(self, body, center_y):
        with Sketch("Connector opening", plane=body.face(Faces.TOP)) as sketch:
            _relieved_rectangle(28.3, 22.4, 1.6, 1.1, -30, center_y)
        body = body - sketch.extrude(through_all=True)
        with Sketch("Rounded connector", plane=body.face(Faces.TOP)) as sketch:
            RoundedRectangle2D(17, 17, radius=3).move(x=30, y=center_y)
        body = body - sketch.extrude(through_all=True)
        hole = Hole(d=3.2).on(body.face(Faces.TOP), x=18, y=center_y)
        body = body + hole
        body = body.linear_pattern(hole, count=2, spacing=24)
        # Widen the relieved connector opening from the underside.
        pocket = RoundedRectangle2D(38.3, 22.4, radius=1.6).extrude(
            self.thickness_mm - 3 + 1
        ).move(x=-30, y=center_y, z=-self.thickness_mm / 2 - 1)
        return body - pocket

    def _drill_recessed_bores(self, body):
        # The outer face has two small openings, the inside has two
        # larger counterbores. Keep the 3 mm outer land.
        for x, y, d, recess_d in (
            (-30, -17.55, 7.5, 20),
            (30, -8.75, 12.2, 30),
        ):
            body = body + Hole(d=d).on(body.face(Faces.TOP), x=x, y=y)
            recess = Cylinder(d=recess_d, h=self.thickness_mm - 3 + 1,
                              anchor=Anchor.BOTTOM).move(
                x=x, y=y, z=-self.thickness_mm / 2 - 1
            )
            body = body - recess
        return body
