"""Top-mounted frame, double dovetail jaws and wooden slat."""
from cbpf import *


# Both dovetail sections widen outward in plan and downward in section.
GUIDE_INNER_TOP_HALF_MM = 2.2
GUIDE_FLARE_RATIO = 0.25
GUIDE_VERTICAL_FLARE_RATIO = 0.5
GUIDE_CLEARANCE_MM = 0.2
GUIDE_JOIN_OVERLAP_MM = 0.5
WOOD_SIDE_CLEARANCE_MM = 0.2
GRIP_HEIGHT_MM = 1.5
GRIP_RAMP_MM = 0.5
GRIP_BOTTOM_OFFSET_MM = 0.7
JAW_LENGTH_MM = 12
LIP_OVERLAP_MM = 2
LIP_THICKNESS_MM = 2
ACRYLIC_CLEARANCE_MM = 0.2


def dovetail_section(name, x, bottom, top, upper_half, lower_half):
    """Trapezoidal YZ section shared by the socket and its matching key."""
    with Sketch(name, plane=Plane.YZ, offset=x) as section:
        Path2D([
            Start(-lower_half, bottom),
            Right(2 * lower_half),
            LineTo(upper_half, top),
            Left(2 * upper_half),
            Close(),
        ])
    return section


@component
class BaseClamp:
    """Open frame with two wood-gripping legs and double dovetail sockets."""

    def __init__(self, wood_width_mm=60, wood_thickness_mm=10,
                 clamp_length_mm=20, wall_mm=3, leg_depth_mm=8,
                 opening_side_margin_mm=6, opening_end_margin_mm=4,
                 fillet_radius_mm=0.2):
        self.wood_width = wood_width_mm
        self.wood_thickness = wood_thickness_mm
        self.length = clamp_length_mm
        self.wall = wall_mm
        self.leg_depth = leg_depth_mm
        self.side_margin = opening_side_margin_mm
        self.end_margin = opening_end_margin_mm
        self.fillet_radius = fillet_radius_mm

    def build(self):
        body = self.build_top_clip()
        body = body.fillet(self.fillet_radius, edges=Edges.ALL)
        body = self.cut_center_opening(body)
        return self.cut_dovetails(body)

    def build_top_clip(self):
        # XZ section. Small inward pads grip the wood above its underside.
        #     +-------------------------+
        #     | +---------------------+ |
        #     |> |       wood        | <|
        #     +--+                   +--+
        #        +-------------------+    Z = 0
        half_width = self.wood_width / 2
        inner = half_width + WOOD_SIDE_CLEARANCE_MM
        outer = inner + self.wall
        bottom = self.wood_thickness - self.leg_depth
        ramp_start = bottom + GRIP_BOTTOM_OFFSET_MM
        grip_start = ramp_start + GRIP_RAMP_MM
        grip_end = grip_start + GRIP_HEIGHT_MM
        ramp_end = grip_end + GRIP_RAMP_MM
        with Sketch("Inverted U with grip pads", plane=Plane.XZ) as section:
            Path2D([
                Start(-outer, bottom),
                Right(self.wall),
                Up(GRIP_BOTTOM_OFFSET_MM),
                LineTo(-half_width, grip_start),
                Up(GRIP_HEIGHT_MM),
                LineTo(-inner, ramp_end),
                LineTo(-inner, self.wood_thickness),
                Right(2 * inner),
                LineTo(inner, ramp_end),
                LineTo(half_width, grip_end),
                Down(GRIP_HEIGHT_MM),
                LineTo(inner, ramp_start),
                Down(GRIP_BOTTOM_OFFSET_MM),
                Right(self.wall),
                Up(self.leg_depth + self.wall),
                Left(2 * outer),
                Close(),
            ])
        return section.extrude(self.length, dir=Direction.BOTH)

    def cut_center_opening(self, body):
        # The end crossbars support the acrylic directly.
        with Sketch("Open center", plane=Plane.XY) as opening:
            RoundedRectangle2D(self.wood_width - 2 * self.side_margin,
                               self.length - 2 * self.end_margin,
                               radius=self.fillet_radius)
        return body - opening.extrude(self.wood_thickness + self.wall + 1)

    def cut_dovetails(self, body):
        # Both pockets run out through the exterior side of the frame.
        inner = self.wood_width / 2 - self.side_margin - 2
        outer = self.wood_width / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall + 1
        top = self.wood_thickness + self.wall
        lower_flare = self.wall * GUIDE_VERTICAL_FLARE_RATIO
        outer_half = GUIDE_INNER_TOP_HALF_MM + (outer - inner) * GUIDE_FLARE_RATIO
        for side in (-1, 1):
            start = dovetail_section(
                "Inner socket", side * inner, self.wood_thickness, top,
                GUIDE_INNER_TOP_HALF_MM, GUIDE_INNER_TOP_HALF_MM + lower_flare,
            )
            end = dovetail_section(
                "Outer socket", side * outer, self.wood_thickness, top,
                outer_half, outer_half + lower_flare,
            )
            body = body - Loft([start, end])
        return body


@component
class ClampJaw:
    """Side-inserted key with an upper retaining lip, but no lower shelf."""

    def __init__(self, wood_width_mm, wood_thickness_mm, wall_mm,
                 opening_side_margin_mm, acrylic_thickness_mm, fillet_radius_mm):
        self.wood_width = wood_width_mm
        self.wood_thickness = wood_thickness_mm
        self.wall = wall_mm
        self.side_margin = opening_side_margin_mm
        self.acrylic_thickness = acrylic_thickness_mm
        self.fillet_radius = fillet_radius_mm

    def build(self):
        arm = self.build_retaining_arm()
        arm = arm.fillet(self.fillet_radius, edges=Edges.ALL)
        return arm + self.build_dovetail_key()

    def build_retaining_arm(self):
        # XZ section, right-hand jaw. The letter sits on the frame.
        #                         +-----+ upper retaining lip
        #                     ----+     |
        #      flat acrylic       |     |
        #      ===================+-----+ frame top
        #                         key below
        edge = self.wood_width / 2
        top = self.wood_thickness + self.wall
        inner = edge + ACRYLIC_CLEARANCE_MM
        lip_bottom = top + self.acrylic_thickness + ACRYLIC_CLEARANCE_MM
        with Sketch("Raised acrylic jaw", plane=Plane.XZ) as section:
            Path2D([
                Start(inner, top),
                Right(self.wall),
                Up(lip_bottom + LIP_THICKNESS_MM - top),
                Left(self.wall + ACRYLIC_CLEARANCE_MM + LIP_OVERLAP_MM),
                Down(LIP_THICKNESS_MM),
                Right(ACRYLIC_CLEARANCE_MM + LIP_OVERLAP_MM),
                Close(),
            ])
        return section.extrude(JAW_LENGTH_MM, dir=Direction.BOTH)

    def build_dovetail_key(self):
        # Stop at the opening edge: no blue shelf extends into the center.
        inner = self.wood_width / 2 - self.side_margin
        outer = self.wood_width / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall
        bottom = self.wood_thickness + GUIDE_CLEARANCE_MM
        top = self.wood_thickness + self.wall + GUIDE_JOIN_OVERLAP_MM
        upper_half = (GUIDE_INNER_TOP_HALF_MM + 2 * GUIDE_FLARE_RATIO
                      - GUIDE_JOIN_OVERLAP_MM * GUIDE_VERTICAL_FLARE_RATIO
                      - GUIDE_CLEARANCE_MM)
        lower_half = upper_half + (top - bottom) * GUIDE_VERTICAL_FLARE_RATIO
        flare = (outer - inner) * GUIDE_FLARE_RATIO
        start = dovetail_section("Inner key", inner, bottom, top,
                                 upper_half, lower_half)
        end = dovetail_section("Outer key", outer, bottom, top,
                               upper_half + flare, lower_half + flare)
        return Loft([start, end])


@component
class WoodenSlat:
    """Nominal rectangular fit reference, not a printed part."""

    def __init__(self, width_mm, thickness_mm, length_mm):
        self.width = width_mm
        self.thickness = thickness_mm
        self.length = length_mm

    def build(self):
        return Box(self.width, self.length, self.thickness, anchor=Anchor.BOTTOM)


@assembly
class AcrylicLetterClamp:
    """Three separate printed parts installed on the wooden slat."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wood_length_mm = 100
    clamp_length_mm = 20
    wall_mm = 3
    leg_depth_mm = 8
    opening_side_margin_mm = 6
    opening_end_margin_mm = 4
    acrylic_thickness_mm = 3
    fillet_radius_mm = 0.2

    def build(self):
        BaseClamp.with_appearance("#50545B")(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            wall_mm=self.wall_mm,
            leg_depth_mm=self.leg_depth_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            opening_end_margin_mm=self.opening_end_margin_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            name="Base Frame",
        )
        jaw = ClampJaw.with_appearance("#287CBA").instance(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            wall_mm=self.wall_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            acrylic_thickness_mm=self.acrylic_thickness_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            name="Right Jaw",
        )
        jaw.copy(name="Left Jaw").rotate(z=180)
        WoodenSlat.with_appearance("#C79B65")(
            width_mm=self.wood_width_mm,
            thickness_mm=self.wood_thickness_mm,
            length_mm=self.wood_length_mm,
            name="Wooden Slat",
        )


model = AcrylicLetterClamp()
