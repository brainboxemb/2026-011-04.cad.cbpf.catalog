"""Stepped equipment-shaped reference solid with raised polarity markings."""

from cbpf import *


@component
class SteppedBlock:
    """The original reference does not identify the equipment or material."""

    def __init__(self, width_mm=196, depth_mm=164, base_height_mm=149):
        self.width_mm = width_mm
        self.depth_mm = depth_mm
        self.base_height_mm = base_height_mm

    def build(self):
        body = Box(self.width_mm, self.depth_mm, self.base_height_mm, anchor=Anchor.BOTTOM)
        body = body + self._upper_section()
        body = body + self._positive_mark()
        return body + self._negative_mark()

    def _upper_section(self):
        # 3 mm inset on the sides/front; central tab reaches the rear face.
        LIP_MM = 3
        TAB_WIDTH_MM = 108
        TAB_DEPTH_MM = 49
        TOP_HEIGHT_MM = 20
        left = -self.width_mm / 2 + LIP_MM
        right = self.width_mm / 2 - LIP_MM
        front = -self.depth_mm / 2 + LIP_MM
        rear = self.depth_mm / 2
        shoulder = rear - TAB_DEPTH_MM
        profile = Path2D([
            Start(left, front),
            LineTo(right, front),
            LineTo(right, shoulder),
            LineTo(TAB_WIDTH_MM / 2, shoulder),
            LineTo(TAB_WIDTH_MM / 2, rear),
            LineTo(-TAB_WIDTH_MM / 2, rear),
            LineTo(-TAB_WIDTH_MM / 2, shoulder),
            LineTo(left, shoulder),
            Close(),
        ])
        return profile.extrude(TOP_HEIGHT_MM).move(z=self.base_height_mm)

    def _positive_mark(self):
        # Preserve the measured asymmetric strokes rather than substitute a font.
        # Distances are relative to the lower-left of the horizontal stroke.
        left = -81.495121562
        bottom = self.depth_mm / 2 - 24.183735051
        x0 = left
        x1 = left + 3.609999898
        x2 = left + 4.778100465
        x3 = left + 8.401651414
        y0 = bottom - 3.488040442
        y1 = bottom
        y2 = bottom + 1.178941408
        y3 = bottom + 4.650720589
        profile = Path2D([
            Start(x0, y1), LineTo(x1, y1), LineTo(x1, y0),
            LineTo(x2, y0), LineTo(x2, y1), LineTo(x3, y1),
            LineTo(x3, y2), LineTo(x2, y2), LineTo(x2, y3),
            LineTo(x1, y3), LineTo(x1, y2), LineTo(x0, y2), Close(),
        ])
        return profile.extrude(20).move(z=self.base_height_mm)

    def _negative_mark(self):
        return Box(4.483722580, 1.388375636, 20, anchor=Anchor.BOTTOM).move(
            x=74.719256381, y=self.depth_mm / 2 - 27.286057907,
            z=self.base_height_mm,
        )
