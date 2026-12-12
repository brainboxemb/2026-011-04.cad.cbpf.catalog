"""Flat acrylic clamp with two sliding jaws on a wooden slat."""
from cbpf import *

@component
class BaseClamp:
    def __init__(self, wood_width_mm, wood_thickness_mm, length_mm,
                 wall_mm, clearance_mm, rail_depth_mm):
        self.width = wood_width_mm
        self.thickness = wood_thickness_mm
        self.length = length_mm
        self.wall = wall_mm
        self.clearance = clearance_mm
        self.rail_depth = rail_depth_mm

    def build(self):
        # XZ section, viewed along the slat:
        #    rail                     rail
        #    | |      open top        | |
        #    | +----------------------+ |  wood
        #    +--------------------------+
        half_width = self.width / 2 + self.clearance
        outer = half_width + self.wall
        top = self.thickness + self.rail_depth + self.clearance
        with Sketch("Open wood bracket", plane=Plane.XZ) as section:
            Path2D([
                Start(-outer, -self.wall - self.clearance),
                Right(2 * outer),
                Up(top + self.wall + self.clearance),
                Left(self.wall),
                Down(top + self.clearance),
                Left(2 * half_width),
                Up(top + self.clearance),
                Left(self.wall),
                Close(),
            ])
        body = section.extrude(self.length, dir=Direction.BOTH)
        return self.cut_rails(body, half_width, top)

    def cut_rails(self, body, half_width, top):
        # Female dovetail opens upwards; the jaw slides along Y.
        for side in (-1, 1):
            center = side * (half_width + self.wall / 2)
            with Sketch("Dovetail channel", plane=Plane.XZ) as channel:
                Path2D([
                    Start(center - 1.5 - self.clearance, top - self.rail_depth),
                    Right(3 + 2 * self.clearance),
                    LineTo(center + 0.8 + self.clearance, top),
                    Up(1),
                    Left(1.6 + 2 * self.clearance),
                    Down(1),
                    Close(),
                ])
            body = body - channel.extrude(self.length + 2, dir=Direction.BOTH)
        return body


@component
class ClampJaw:
    def __init__(self, wood_width_mm, wood_thickness_mm, acrylic_width_mm,
                 acrylic_thickness_mm, length_mm, wall_mm, clearance_mm,
                 rail_depth_mm, side):
        self.wood_width = wood_width_mm
        self.wood_thickness = wood_thickness_mm
        self.acrylic_width = acrylic_width_mm
        self.acrylic_thickness = acrylic_thickness_mm
        self.length = length_mm
        self.wall = wall_mm
        self.clearance = clearance_mm
        self.rail_depth = rail_depth_mm
        self.side = side

    def build(self):
        # The jaw reaches inward over the flat acrylic edge.
        center = self.wood_width / 2 + self.clearance + self.wall / 2
        top = self.wood_thickness + self.rail_depth + self.clearance
        lip_bottom = self.wood_thickness + self.acrylic_thickness + self.clearance
        lip_end = self.acrylic_width / 2 - 2
        outer = center + self.wall / 2
        inner = self.acrylic_width / 2 + self.clearance
        with Sketch("Sliding jaw and retaining lip", plane=Plane.XZ) as section:
            Path2D([
                Start(self.side * (center - 1.5), top - self.rail_depth + 0.1),
                LineTo(self.side * (center + 1.5), top - self.rail_depth + 0.1),
                LineTo(self.side * (center + 0.8), top),
                LineTo(self.side * outer, top),
                LineTo(self.side * outer, lip_bottom + 2),
                LineTo(self.side * lip_end, lip_bottom + 2),
                LineTo(self.side * lip_end, lip_bottom),
                LineTo(self.side * inner, lip_bottom),
                LineTo(self.side * inner, self.wood_thickness),
                LineTo(self.side * (center - self.wall / 2), self.wood_thickness),
                LineTo(self.side * (center - self.wall / 2), top),
                LineTo(self.side * (center - 0.8), top),
                Close(),
            ])
        return section.extrude(self.length, dir=Direction.BOTH)


@component
class WoodenSlat:
    def __init__(self, width_mm, thickness_mm):
        self.width = width_mm
        self.thickness = thickness_mm

    def build(self):
        return Box(self.width, 100, self.thickness, anchor=Anchor.BOTTOM)


@component
class AcrylicWitness:
    def __init__(self, width_mm, thickness_mm, wood_thickness_mm):
        self.width = width_mm
        self.thickness = thickness_mm
        self.wood_thickness = wood_thickness_mm

    def build(self):
        return Box(self.width, 70, self.thickness, anchor=Anchor.BOTTOM).move(
            z=self.wood_thickness
        )


@assembly
class AcrylicLetterClamp:
    def __init__(self, wood_width_mm=60, wood_thickness_mm=10,
                 acrylic_width_mm=50, acrylic_thickness_mm=3,
                 clamp_length_mm=20, wall_mm=5, clearance_mm=0.2,
                 rail_depth_mm=2):
        self.wood_width = wood_width_mm
        self.wood_thickness = wood_thickness_mm
        self.acrylic_width = acrylic_width_mm
        self.acrylic_thickness = acrylic_thickness_mm
        self.length = clamp_length_mm
        self.wall = wall_mm
        self.clearance = clearance_mm
        self.rail_depth = rail_depth_mm

    def build(self):
        BaseClamp(self.wood_width, self.wood_thickness, self.length,
                  self.wall, self.clearance, self.rail_depth).with_appearance("#50545B")
        for side in (-1, 1):
            ClampJaw(self.wood_width, self.wood_thickness, self.acrylic_width,
                     self.acrylic_thickness, self.length, self.wall,
                     self.clearance, self.rail_depth, side,
                     name="Left Jaw" if side < 0 else "Right Jaw").with_appearance("#287CBA")
        WoodenSlat(self.wood_width, self.wood_thickness).with_appearance("#C79B65")
        AcrylicWitness(self.acrylic_width, self.acrylic_thickness,
                       self.wood_thickness).with_appearance("#D3E5ED")


model = AcrylicLetterClamp()
