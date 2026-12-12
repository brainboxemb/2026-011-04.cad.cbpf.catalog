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
JAW_END_MARGIN_MM = 8
DOVETAIL_COUNT = 3  # Source choice: 2 or 3 keys on each jaw.
H_CENTER_FROM_BASELINE = 857 / 1493
LIP_OVERLAP_MM = 2
LIP_THICKNESS_MM = 2
ACRYLIC_CLEARANCE_MM = 0.2


@assembly
class AcrylicLetterClamp:
    """Three separate printed parts installed on the wooden slat."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wood_length_mm = 100
    clamp_length_mm = 70
    dovetail_pitch_mm = 20
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    brace_end_mm = 5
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
            brace_width_mm=self.brace_width_mm,
            brace_end_mm=self.brace_end_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            dovetail_count=DOVETAIL_COUNT,
            dovetail_pitch_mm=self.dovetail_pitch_mm,
            name="Base Frame",
        )
        jaw = ClampJaw.with_appearance("#287CBA").instance(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            wall_mm=self.wall_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            acrylic_thickness_mm=self.acrylic_thickness_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            clamp_length_mm=self.clamp_length_mm,
            dovetail_count=DOVETAIL_COUNT,
            dovetail_pitch_mm=self.dovetail_pitch_mm,
            name="Right Jaw",
        )
        jaw.copy(name="Left Jaw").rotate(z=180)
        WoodenSlat.with_appearance("#C79B65")(
            width_mm=self.wood_width_mm,
            thickness_mm=self.wood_thickness_mm,
            length_mm=self.wood_length_mm,
            name="Wooden Slat",
        )

        AcrylicCharacter(
            character=self.character,
            width_mm=self.wood_width_mm,
            thickness_mm=self.acrylic_thickness_mm,
            support_z_mm=self.wood_thickness_mm + self.wall_mm,
            character_offset_mm=self.character_offset_mm,
            name="Acrylic Character",
        ).rotate(z=90)


@component
class BaseClamp:
    """Open frame with two wood-gripping legs and double dovetail sockets."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    clamp_length_mm = 70
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    brace_end_mm = 5
    fillet_radius_mm = 0.2
    dovetail_count = DOVETAIL_COUNT
    dovetail_pitch_mm = 20

    def build(self):
        body = self._build_top_clip()
        body = body.fillet(self.fillet_radius_mm, edges=Edges.ALL)
        body = self._cut_x_brace_openings(body)
        return self._cut_dovetails(body)

    def _build_top_clip(self):
        # XZ section: draw the left half and reflect it across X=0.
        #     +-------------------------+
        #     | +---------------------+ |
        #     | |       wood          | |
        #     | +---------------------+ |
        #     +-----+             +-----+
        #         4 mm  open 52 mm  4 mm
        half_width = self.wood_width_mm / 2
        inner = half_width + WOOD_SIDE_CLEARANCE_MM
        outer = inner + self.wall_mm
        tip = half_width - self.underlap_mm
        hook_top = -HOOK_CLEARANCE_MM
        bottom = hook_top - self.wall_mm
        ramp_start = GRIP_START_MM
        grip_start = ramp_start + GRIP_RAMP_MM
        grip_end = grip_start + GRIP_HEIGHT_MM
        ramp_end = grip_end + GRIP_RAMP_MM
        with Sketch("Inverted U with retaining hooks", plane=Plane.XZ) as section:
            half = Path2D([
                Start(-outer, bottom),
                Right(outer - tip - HOOK_RAMP_WIDTH_MM),
                LineTo(-tip, hook_top - HOOK_RAMP_HEIGHT_MM),
                Up(HOOK_RAMP_HEIGHT_MM),
                Left(inner - tip),
                Up(ramp_start - hook_top),
                LineTo(-half_width, grip_start),
                Up(GRIP_HEIGHT_MM),
                LineTo(-inner, ramp_end),
                LineTo(-inner, self.wood_thickness_mm),
                Right(inner),
                Up(self.wall_mm),
                Left(outer),
                Close(),
            ])
            section.mirror(half, Axis.Y)
        return section.extrude(self.clamp_length_mm, dir=Direction.BOTH)

    def _cut_x_brace_openings(self, body):
        # XY top view: keep two diagonal ribs and short corner connections.
        #    +--\\          /--+
        #    |   \\        /   |
        #    |    \\      /    |
        #    |     \\    /     |
        #    |      \\  /      |
        #    |       XX       |
        #    |      /  \\      |
        #    |     /    \\     |
        #    +----/      \\----+
        # Narrow the X to leave the inward travel of the keys unobstructed.
        half_width = self.wood_width_mm / 2 - self.opening_side_margin_mm
        half_length = self.clamp_length_mm / 2
        slope = half_length / (half_width / 2)
        offset = self.brace_width_mm / 2 * cadmath.sqrt(1 + slope * slope)
        end_y = half_length - self.brace_end_mm
        corner_x = (end_y + offset) / slope
        cut_end_y = half_length + 1
        cut_end_x = (cut_end_y - offset) / slope
        radius = self.fillet_radius_mm

        with Sketch("X brace openings", plane=Plane.XY,
                    offset=self.wood_thickness_mm) as opening:
            side = Path2D([
                Start(offset / slope, 0),
                LineTo(corner_x, -end_y, radius=radius),
                LineTo(half_width, -end_y, radius=radius),
                LineTo(half_width, end_y, radius=radius),
                LineTo(corner_x, end_y, radius=radius),
                Close(radius=radius),
            ])
            side.copy().mirror(Axis.Y)
            end = Path2D([
                Start(0, offset),
                LineTo(cut_end_x, cut_end_y, radius=radius),
                LineTo(-cut_end_x, cut_end_y, radius=radius),
                Close(radius=radius),
            ])
            end.copy().mirror(Axis.X)
        return body - opening.extrude(self.wall_mm + 1)

    def _cut_dovetails(self, body):
        # The wide mouth faces the central opening; the narrow tip faces outside.
        # Insert the jaw from the central opening towards the outside.
        inner = self.wood_width_mm / 2 - self.opening_side_margin_mm - 2
        outer = (self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall_mm
                 + GUIDE_CUT_EXTENSION_MM)
        top = self.wood_thickness_mm + self.wall_mm
        lower_flare = self.wall_mm * GUIDE_VERTICAL_FLARE_RATIO
        outer_half = GUIDE_OUTER_TOP_HALF_MM - GUIDE_CUT_EXTENSION_MM * GUIDE_FLARE_RATIO
        inner_half = outer_half + (outer - inner) * GUIDE_FLARE_RATIO
        for center_y in _guide_centers(self.dovetail_count, self.dovetail_pitch_mm):
            for side in (-1, 1):
                start = _dovetail_section(
                    "Inner socket", side * inner, self.wood_thickness_mm, top,
                    inner_half, inner_half + lower_flare, center_y,
                )
                end = _dovetail_section(
                    "Outer socket", side * outer, self.wood_thickness_mm, top,
                    outer_half, outer_half + lower_flare, center_y,
                )
                body = body - Loft([start, end])
        return body


@component
class ClampJaw:
    """Side-inserted key with an upper retaining lip, but no lower shelf."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wall_mm = 3
    opening_side_margin_mm = 6
    acrylic_thickness_mm = 3
    fillet_radius_mm = 0.2
    clamp_length_mm = 70
    dovetail_count = DOVETAIL_COUNT
    dovetail_pitch_mm = 20

    def build(self):
        arm = self._build_retaining_arm()
        arm = arm.fillet(self.fillet_radius_mm, edges=Edges.ALL)
        for center_y in _guide_centers(self.dovetail_count, self.dovetail_pitch_mm):
            arm = arm + self._build_dovetail_key(center_y)
        return self._trim_key_tops(arm)

    def _build_retaining_arm(self):
        # XZ section, right-hand jaw. The letter sits on the frame.
        #                         +-----+ upper retaining lip
        #                     ----+     |
        #      flat acrylic       |     |
        #      ===================+-----+ frame top
        #                         key below
        edge = self.wood_width_mm / 2
        top = self.wood_thickness_mm + self.wall_mm
        inner = edge + ACRYLIC_CLEARANCE_MM
        lip_bottom = top + self.acrylic_thickness_mm + ACRYLIC_CLEARANCE_MM
        with Sketch("Raised acrylic jaw", plane=Plane.XZ) as section:
            Path2D([
                Start(inner, top),
                Right(self.wall_mm),
                Up(lip_bottom + LIP_THICKNESS_MM - top),
                Left(self.wall_mm + ACRYLIC_CLEARANCE_MM + LIP_OVERLAP_MM),
                Down(LIP_THICKNESS_MM),
                Right(ACRYLIC_CLEARANCE_MM + LIP_OVERLAP_MM),
                Close(),
            ])
        return section.extrude(
            self.clamp_length_mm - 2 * JAW_END_MARGIN_MM, dir=Direction.BOTH,
        )

    def _build_dovetail_key(self, center_y):
        # Stop at the opening edge: no blue shelf extends into the center.
        inner = self.wood_width_mm / 2 - self.opening_side_margin_mm
        outer = self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall_mm
        bottom = self.wood_thickness_mm + GUIDE_CLEARANCE_MM
        top = self.wood_thickness_mm + self.wall_mm + GUIDE_JOIN_OVERLAP_MM
        upper_half = (GUIDE_OUTER_TOP_HALF_MM
                      - GUIDE_JOIN_OVERLAP_MM * GUIDE_VERTICAL_FLARE_RATIO
                      - GUIDE_CLEARANCE_MM)
        lower_half = upper_half + (top - bottom) * GUIDE_VERTICAL_FLARE_RATIO
        flare = (outer - inner) * GUIDE_FLARE_RATIO
        start = _dovetail_section("Inner key", inner, bottom, top,
                                 upper_half + flare, lower_half + flare, center_y)
        end = _dovetail_section("Outer key", outer, bottom, top,
                               upper_half, lower_half, center_y)
        return Loft([start, end])


    def _trim_key_tops(self, body):
        # Leave the connection to the vertical arm, but clear the acrylic.
        inner = self.wood_width_mm / 2 + ACRYLIC_CLEARANCE_MM
        top = self.wood_thickness_mm + self.wall_mm
        length = self.clamp_length_mm - 2 * JAW_END_MARGIN_MM
        with Sketch("Flush acrylic support", plane=Plane.XY, offset=top) as trim:
            Rectangle2D(inner, length).move(x=inner / 2)
        return body - trim.extrude(GUIDE_JOIN_OVERLAP_MM)


@component
class WoodenSlat:
    """Nominal rectangular fit reference, not a printed part."""

    width_mm = 60
    thickness_mm = 10
    length_mm = 100

    def build(self):
        return Box(self.width_mm, self.length_mm, self.thickness_mm, anchor=Anchor.BOTTOM)


@component
class AcrylicCharacter:
    """One flat letter or digit with its nominal width tied to the wood."""

    character = "H"
    width_mm = 60
    thickness_mm = 3
    support_z_mm = 13
    character_offset_mm = 0

    def build(self):
        # Local text height becomes the width across the slat after rotation.
        # H is centered by its font baseline; other glyphs may need an offset.
        with Sketch("Acrylic character", plane=Plane.XY,
                    offset=self.support_z_mm) as sketch:
            Text2D(
                self.character, height=self.width_mm, font="DejaVu Sans Bold",
            ).move(
                x=self.character_offset_mm - H_CENTER_FROM_BASELINE * self.width_mm,
                y=-self.width_mm / 2,
            )
        sketch.extrude(self.thickness_mm)


def _guide_centers(count, pitch_mm):
    """Fixed loft layout; variable additive loft patterns are not supported."""
    if count == 2:
        return (-pitch_mm / 2, pitch_mm / 2)
    if count == 3:
        return (-pitch_mm, 0, pitch_mm)
    raise ValueError("Choose 2 or 3 dovetails per jaw.")


def _dovetail_section(name, x_mm, bottom_mm, top_mm,
                      upper_half_mm, lower_half_mm, center_y_mm):
    """Shared YZ profile for the two sections of a dovetail loft."""
    with Sketch(name, plane=Plane.YZ, offset=x_mm) as section:
        Path2D([
            Start(center_y_mm - lower_half_mm, bottom_mm),
            Right(2 * lower_half_mm),
            LineTo(center_y_mm + upper_half_mm, top_mm),
            Left(2 * upper_half_mm),
            Close(),
        ])
    return section


model = AcrylicLetterClamp()
