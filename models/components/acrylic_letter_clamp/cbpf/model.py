"""Top-mounted base clamp for a wooden slat."""
from cbpf import *


@component
class BaseClamp:
    def __init__(self, wood_width_mm=60, wood_thickness_mm=10,
                 clamp_length_mm=20, wall_mm=3, leg_depth_mm=8,
                 opening_side_margin_mm=6, opening_end_margin_mm=4):
        self.wood_width = wood_width_mm
        self.wood_thickness = wood_thickness_mm
        self.length = clamp_length_mm
        self.wall = wall_mm
        self.leg_depth = leg_depth_mm
        self.side_margin = opening_side_margin_mm
        self.end_margin = opening_end_margin_mm

    def build(self):
        body = self.build_top_clip()
        return self.cut_center_opening(body)

    def build_top_clip(self):
        # XZ section: the clip is pressed down onto the slat.
        #     +-----------------------+  top bridge
        #     | +-------------------+ |
        #     | |       wood        | |  legs stop above underside
        #       +-------------------+    Z = 0
        outer_half = self.wood_width / 2 + self.wall
        with Sketch("Inverted U section", plane=Plane.XZ) as section:
            Path2D([
                Start(-outer_half, self.wood_thickness - self.leg_depth),
                Right(self.wall),
                Up(self.leg_depth),
                Right(self.wood_width),
                Down(self.leg_depth),
                Right(self.wall),
                Up(self.leg_depth + self.wall),
                Left(self.wood_width + 2 * self.wall),
                Close(),
            ])
        return section.extrude(self.length, dir=Direction.BOTH)

    def cut_center_opening(self, body):
        # Keep a crossbar at each end, joining both side legs.
        with Sketch("Open center", plane=Plane.XY) as opening:
            Rectangle2D(self.wood_width - 2 * self.side_margin,
                        self.length - 2 * self.end_margin)
        return body - opening.extrude(self.wood_thickness + self.wall + 1)


model = BaseClamp().with_appearance("#50545B")
