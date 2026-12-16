"""Nominal solid envelopes of the proposed clamp hardware, not supplier CAD."""
from cbpf import *


@component
class MFTVidgaM4Nut:
    """14 x 10.5 x 3 mm sliding nut inside the VIDGA lower channel."""

    def build(self):
        return Box(14, 10.5, 3) - Cylinder(d=4.2, h=3)


@component
class MFTVidgaM4Screw:
    """Low head and plain shank envelope; origin at the underside of the head."""

    def build(self):
        head = Cylinder(d=7.5, h=3, anchor=BOTTOM)
        shank = Cylinder(d=4, h=9.3).move(z=7.55)
        return head + shank


@component
class MFTVidgaM8Nut:
    """20 mm square sliding nut, 6 mm thick; steel lip bearing faces."""

    def build(self):
        return Box(20, 6, 20) - Cylinder(d=8.2, h=6, axis=Axis.Y)


@component
class MFTVidgaM8Screw:
    """M8 x 20 nominal shank and flange head, origin at the bearing face."""

    def build(self):
        shank = Cylinder(d=8, h=20.1, axis=Axis.Y).move(y=-9.95)
        head = Cylinder(d=16, h=5.3, axis=Axis.Y).move(y=2.65)
        return shank + head


@component
class MFTVidgaSeatStrip:
    """Removable support strip with a face aligned with the aluminium fence."""

    length_mm = 100

    def build(self):
        return Box(self.length_mm, 15, 8)
