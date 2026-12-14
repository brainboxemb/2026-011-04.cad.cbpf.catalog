"""Perforated inclined NRK panel, built flat before assembly placement."""

from cbpf import *


@component
class PerforatedPanel:
    def __init__(self, width_mm=400, depth_mm=400, thickness_mm=12):
        self.width_mm = width_mm
        self.depth_mm = depth_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = Box(self.width_mm, self.depth_mm, self.thickness_mm).fillet(
            1, edges=Edges.VERTICAL
        )
        body = self._cut_window(body)
        body = self._cut_ventilation_grid(body)
        body = self._drill_mounting_holes(body)
        return self._cut_mounting_slots(body)

    def _cut_window(self, body):
        with Sketch("Window", plane=body.face(Faces.TOP)) as sketch:
            Rectangle2D(300, 110).move(y=78)
        return body - sketch.extrude(through_all=True)

    def _cut_ventilation_grid(self, body):
        # 8 columns along X; 5 rows along Y.
        # The vertical 3.5 mm wide slots have 6 mm cap-center separation.
        with Sketch("Ventilation slot", plane=body.face(Faces.TOP)) as sketch:
            SlotCenterToCenter2D((-179, -113), (-179, -107), 3.5)
        cut = sketch.extrude(through_all=True)
        body = body - cut
        return body.rectangular_pattern(cut, count=(8, 5), spacing=(8, 13))

    def _drill_mounting_holes(self, body):
        # Four independently positioned groups from the reference panel.
        hole = Hole(d=3.5).on(body.face(Faces.TOP), x=-175, y=-120)
        body = body + hole
        body = body.linear_pattern(hole, count=2, spacing=350)

        hole = Hole(d=3.5).on(body.face(Faces.TOP), x=-88, y=-113)
        body = body + hole
        body = body.rectangular_pattern(hole, count=(2, 2), spacing=(23, 58))

        hole = Hole(d=3.5).on(body.face(Faces.TOP), x=-30, y=-113)
        body = body + hole
        body = body.rectangular_pattern(hole, count=(2, 2), spacing=(105, 58))

        hole = Hole(d=3.5).on(body.face(Faces.TOP), x=-134.5, y=163)
        body = body + hole
        return body.linear_pattern(hole, count=2, spacing=269)

    def _cut_mounting_slots(self, body):
        with Sketch("Lower mounting slot", plane=body.face(Faces.TOP)) as sketch:
            SlotCenterToCenter2D((-117.5, -163), (-111.5, -163), 3.5)
        cut = sketch.extrude(through_all=True)
        body = body - cut
        body = body.linear_pattern(cut, count=2, spacing=229)

        with Sketch("Upper left mounting slot", plane=body.face(Faces.TOP)) as sketch:
            SlotCenterToCenter2D((-131.5, 171), (-131.5, 175), 6)
        cut = sketch.extrude(through_all=True)
        body = body - cut
        body = body.linear_pattern(cut, count=2, spacing=16)

        with Sketch("Upper right mounting slot", plane=body.face(Faces.TOP)) as sketch:
            SlotCenterToCenter2D((115.5, 171), (115.5, 175), 6)
        cut = sketch.extrude(through_all=True)
        body = body - cut
        body = body.linear_pattern(cut, count=2, spacing=16)

        with Sketch("Central mounting slot", plane=body.face(Faces.TOP)) as sketch:
            SlotCenterToCenter2D((-31, 13), (-29, 13), 6)
        return body - sketch.extrude(through_all=True)
