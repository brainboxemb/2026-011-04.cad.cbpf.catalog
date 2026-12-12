"""Top-mounted frame and removable acrylic edge jaws."""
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
        body = self.cut_center_opening(body)
        return self.cut_dovetails(body)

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

    def cut_dovetails(self, body):
        # Top view: each pocket widens into the side rail.
        # The matching key enters vertically from above.
        edge = self.wood_width / 2 - self.side_margin
        for side in (-1, 1):
            with Sketch("Dovetail pocket", plane=Plane.XY) as pocket:
                Path2D([
                    Start(side * (edge - 1), -2.7),
                    LineTo(side * edge, -2.7),
                    LineTo(side * (edge + 4), -4.2),
                    LineTo(side * (edge + 4), 4.2),
                    LineTo(side * edge, 2.7),
                    LineTo(side * (edge - 1), 2.7),
                    Close(),
                ])
            body = body - pocket.extrude(self.wood_thickness + self.wall + 1)
        return body


@component
class ClampJaw:
    """One edge jaw, with a vertical drop-in key and raised retaining lip."""

    def __init__(self, wood_width_mm, wood_thickness_mm, wall_mm,
                 opening_side_margin_mm, acrylic_thickness_mm):
        self.wood_width = wood_width_mm
        self.wood_thickness = wood_thickness_mm
        self.wall = wall_mm
        self.side_margin = opening_side_margin_mm
        self.acrylic_thickness = acrylic_thickness_mm

    def build(self):
        arm = self.build_retaining_arm()
        return arm + self.build_dovetail_key()

    def build_retaining_arm(self):
        # XZ section, right-hand jaw. Acrylic lies on the arm.
        #                         +-----+ retaining lip
        #                     ----+     |
        #     acrylic edge -->    |     |
        #     +-------------------+     |
        #     +-------------------------+
        #     key enters the frame opening below the arm.
        edge = self.wood_width / 2 - self.side_margin
        acrylic_edge = self.wood_width / 2
        top = self.wood_thickness + self.wall
        inner = acrylic_edge + 0.2
        outer = inner + 3
        support_top = top + 2
        lip_bottom = support_top + self.acrylic_thickness + 0.2
        with Sketch("Raised acrylic jaw", plane=Plane.XZ) as section:
            Path2D([
                Start(edge - 2, top),
                Right(outer - edge + 2),
                Up(lip_bottom + 2 - top),
                Left(outer - acrylic_edge + 2),
                Down(2),
                Right(inner - acrylic_edge + 2),
                Down(lip_bottom - support_top),
                Left(inner - edge + 2),
                Close(),
            ])
        return section.extrude(9, dir=Direction.BOTH)

    def build_dovetail_key(self):
        edge = self.wood_width / 2 - self.side_margin
        # The key stops 0.2 mm above the wood and overlaps the arm.
        plane = Plane.XY.move(z=self.wood_thickness + 0.2)
        with Sketch("Dovetail key", plane=plane) as key:
            Path2D([
                Start(edge - 2, -2.5),
                Right(2),
                LineTo(edge + 3.8, -3.9),
                Up(7.8),
                LineTo(edge, 2.5),
                Left(2),
                Close(),
            ])
        return key.extrude(self.wall + 0.2)


@assembly
class AcrylicLetterClamp:
    """Three separate printed parts, with opposing jaws above the frame."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    clamp_length_mm = 20
    wall_mm = 3
    leg_depth_mm = 8
    opening_side_margin_mm = 6
    opening_end_margin_mm = 4
    acrylic_thickness_mm = 3

    def build(self):
        BaseClamp.with_appearance("#50545B")(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            wall_mm=self.wall_mm,
            leg_depth_mm=self.leg_depth_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            opening_end_margin_mm=self.opening_end_margin_mm,
            name="Base Frame",
        )
        jaw = ClampJaw.with_appearance("#287CBA").instance(
            self.wood_width_mm, self.wood_thickness_mm, self.wall_mm,
            self.opening_side_margin_mm, self.acrylic_thickness_mm,
            name="Right Jaw",
        )
        jaw.copy(name="Left Jaw").rotate(z=180)
