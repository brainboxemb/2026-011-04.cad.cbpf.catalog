"""Top-mounted frame, double dovetail jaws and wooden slat."""
from cbpf import *


# Both dovetail sections widen inward in plan and downward in section.
GUIDE_OUTER_TOP_HALF_MM = 2.7
GUIDE_FLARE_RATIO = 0.25
GUIDE_CUT_EXTENSION_MM = 1
GUIDE_VERTICAL_FLARE_RATIO = 0.5
GUIDE_CLEARANCE_MM = 0.2
GUIDE_JOIN_OVERLAP_MM = 0.5
WOOD_SIDE_CLEARANCE_MM = 0.2
GRIP_HEIGHT_MM = 1.5
GRIP_RAMP_MM = 0.5
GRIP_START_MM = 2.7
HOOK_CLEARANCE_MM = 0.2
HOOK_RAMP_WIDTH_MM = 1
HOOK_RAMP_HEIGHT_MM = 1.5
JAW_LENGTH_MM = 18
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
                 clamp_length_mm=30, wall_mm=3, underlap_mm=4,
                 opening_side_margin_mm=6, opening_end_margin_mm=4,
                 fillet_radius_mm=0.2):
        self.wood_width = wood_width_mm
        self.wood_thickness = wood_thickness_mm
        self.length = clamp_length_mm
        self.wall = wall_mm
        self.underlap = underlap_mm
        self.side_margin = opening_side_margin_mm
        self.end_margin = opening_end_margin_mm
        self.fillet_radius = fillet_radius_mm

    def build(self):
        body = self.build_top_clip()
        body = body.fillet(self.fillet_radius, edges=Edges.ALL)
        body = self.cut_center_opening(body)
        return self.cut_dovetails(body)

    def build_top_clip(self):
        # XZ section: two short retaining hooks, no lower crossbar.
        #     +-------------------------+
        #     | +---------------------+ |
        #     | |       wood          | |
        #     | +---------------------+ |
        #     +-----+             +-----+
        #         4 mm  open 52 mm  4 mm
        half_width = self.wood_width / 2
        inner = half_width + WOOD_SIDE_CLEARANCE_MM
        outer = inner + self.wall
        tip = half_width - self.underlap
        hook_top = -HOOK_CLEARANCE_MM
        bottom = hook_top - self.wall
        ramp_start = GRIP_START_MM
        grip_start = ramp_start + GRIP_RAMP_MM
        grip_end = grip_start + GRIP_HEIGHT_MM
        ramp_end = grip_end + GRIP_RAMP_MM
        with Sketch("Inverted U with retaining hooks", plane=Plane.XZ) as section:
            Path2D([
                Start(-outer, bottom),
                Right(outer - tip - HOOK_RAMP_WIDTH_MM),
                LineTo(-tip, hook_top - HOOK_RAMP_HEIGHT_MM),
                Up(HOOK_RAMP_HEIGHT_MM),
                Left(inner - tip),
                Up(ramp_start - hook_top),
                LineTo(-half_width, grip_start),
                Up(GRIP_HEIGHT_MM),
                LineTo(-inner, ramp_end),
                LineTo(-inner, self.wood_thickness),
                Right(2 * inner),
                LineTo(inner, ramp_end),
                LineTo(half_width, grip_end),
                Down(GRIP_HEIGHT_MM),
                LineTo(inner, ramp_start),
                Down(ramp_start - hook_top),
                Left(inner - tip),
                Down(HOOK_RAMP_HEIGHT_MM),
                LineTo(tip + HOOK_RAMP_WIDTH_MM, bottom),
                Right(outer - tip - HOOK_RAMP_WIDTH_MM),
                Up(self.wood_thickness + self.wall - bottom),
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
        # The wide mouth faces the central opening; the narrow tip faces outside.
        # Insert the jaw from the central opening towards the outside.
        inner = self.wood_width / 2 - self.side_margin - 2
        outer = (self.wood_width / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall
                 + GUIDE_CUT_EXTENSION_MM)
        top = self.wood_thickness + self.wall
        lower_flare = self.wall * GUIDE_VERTICAL_FLARE_RATIO
        outer_half = GUIDE_OUTER_TOP_HALF_MM - GUIDE_CUT_EXTENSION_MM * GUIDE_FLARE_RATIO
        inner_half = outer_half + (outer - inner) * GUIDE_FLARE_RATIO
        for side in (-1, 1):
            start = dovetail_section(
                "Inner socket", side * inner, self.wood_thickness, top,
                inner_half, inner_half + lower_flare,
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
        upper_half = (GUIDE_OUTER_TOP_HALF_MM
                      - GUIDE_JOIN_OVERLAP_MM * GUIDE_VERTICAL_FLARE_RATIO
                      - GUIDE_CLEARANCE_MM)
        lower_half = upper_half + (top - bottom) * GUIDE_VERTICAL_FLARE_RATIO
        flare = (outer - inner) * GUIDE_FLARE_RATIO
        start = dovetail_section("Inner key", inner, bottom, top,
                                 upper_half + flare, lower_half + flare)
        end = dovetail_section("Outer key", outer, bottom, top,
                               upper_half, lower_half)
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


# DejaVu Sans Bold outline bounds in font units (xmin, xmax, ymin, ymax).
# Keep these fixed font metrics in the source so Remote needs no font library.
FONT_CAP_HEIGHT = 1493
GLYPH_BOUNDS = {
    "A": (10, 1575, 0, 1493), "B": (188, 1417, 0, 1493),
    "C": (102, 1372, -29, 1520), "D": (188, 1593, 0, 1493),
    "E": (188, 1249, 0, 1493), "F": (188, 1227, 0, 1493),
    "G": (102, 1530, -29, 1520), "H": (188, 1526, 0, 1493),
    "I": (188, 573, 0, 1493), "J": (-115, 573, -410, 1493),
    "K": (188, 1649, 0, 1493), "L": (188, 1249, 0, 1493),
    "M": (188, 1849, 0, 1493), "N": (188, 1526, 0, 1493),
    "O": (102, 1638, -29, 1520), "P": (188, 1417, 0, 1493),
    "Q": (102, 1638, -299, 1520), "R": (188, 1536, 0, 1493),
    "S": (147, 1325, -29, 1520), "T": (10, 1386, 0, 1493),
    "U": (188, 1475, -29, 1493), "V": (10, 1575, 0, 1493),
    "W": (61, 2195, 0, 1493), "X": (39, 1538, 0, 1493),
    "Y": (-20, 1503, 0, 1493), "Z": (92, 1393, 0, 1493),
    "0": (98, 1327, -29, 1520), "1": (231, 1284, 0, 1493),
    "2": (162, 1247, 0, 1520), "3": (137, 1262, -29, 1520),
    "4": (92, 1331, 0, 1493), "5": (158, 1282, -29, 1493),
    "6": (127, 1315, -29, 1518), "7": (137, 1262, 0, 1493),
    "8": (125, 1298, -29, 1520), "9": (106, 1294, -29, 1518),
}


@component
class AcrylicCharacter:
    """One flat letter or digit with its nominal width tied to the wood."""

    def __init__(self, character, width_mm, thickness_mm, support_z_mm,
                 character_offset_mm):
        self.character = character
        self.width = width_mm
        self.thickness = thickness_mm
        self.support_z = support_z_mm
        self.offset = character_offset_mm

    def build(self):
        if self.character not in GLYPH_BOUNDS:
            raise ValueError("Choose one character A-Z or 0-9.")
        xmin, xmax, ymin, ymax = GLYPH_BOUNDS[self.character]
        width_units = xmax - xmin
        height = self.width * (FONT_CAP_HEIGHT / width_units)
        x = self.width * (-(xmin + xmax) / (2 * width_units))
        y = self.offset - self.width * ((ymin + ymax) / (2 * width_units))
        with Sketch("Acrylic character", plane=Plane.XY,
                    offset=self.support_z) as sketch:
            Text2D(self.character, height=height,
                   font="DejaVu Sans Bold").move(x=x, y=y)
        # Independent text extrusion: retain its generated letter body.
        sketch.extrude(self.thickness)


@assembly
class AcrylicLetterClamp:
    """Three separate printed parts installed on the wooden slat."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wood_length_mm = 100
    clamp_length_mm = 30
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    opening_end_margin_mm = 4
    acrylic_thickness_mm = 3
    character = "H"  # Change to A-Z or 0-9 and run again.
    character_offset_mm = 0
    fillet_radius_mm = 0.2

    def build(self):
        BaseClamp.with_appearance("#50545B")(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            wall_mm=self.wall_mm,
            underlap_mm=self.underlap_mm,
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

        AcrylicCharacter.with_appearance("#D3E5ED")(
            character=self.character,
            width_mm=self.wood_width_mm,
            thickness_mm=self.acrylic_thickness_mm,
            support_z_mm=self.wood_thickness_mm + self.wall_mm,
            character_offset_mm=self.character_offset_mm,
            name="Acrylic Character",
        )


model = AcrylicLetterClamp()
