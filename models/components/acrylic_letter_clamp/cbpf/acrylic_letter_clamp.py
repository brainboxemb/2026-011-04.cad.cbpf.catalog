"""Acrylic letter clamp with top, longitudinal and transverse side guides."""
from cbpf import *


# Both dovetail sections widen inward in plan and downward in section.
GUIDE_CUT_EXTENSION_MM = 1
GUIDE_VERTICAL_FLARE_RATIO = 0.5
GUIDE_NECK_SEED_ALLOWANCE_MM = 0.1
GUIDE_KEY_TOP_OVERLAP_MM = 0.5
GUIDE_BOTTOM_CLEARANCE_MM = 0.2
GUIDE_SOCKET_FLOOR_OVERRUN_MM = 0.1
GUIDE_SOCKET_TOP_HALF_MM = 2.1
GUIDE_SOCKET_TOP_EXTENSION_MM = 1
WOOD_SIDE_CLEARANCE_MM = 0.2
GRIP_HEIGHT_MM = 1.5
GRIP_RAMP_MM = 0.5
GRIP_START_MM = 2.7
HOOK_CLEARANCE_MM = 0.2
HOOK_RAMP_WIDTH_MM = 1
HOOK_RAMP_HEIGHT_MM = 1.5
JAW_END_MARGIN_MM = 1
H_CENTER_FROM_BASELINE = 857 / 1493
LIP_OVERLAP_MM = 2
LIP_THICKNESS_MM = 2
ACRYLIC_CLEARANCE_MM = 0.2
SIDE_GUIDE_DEPTH_MM = 3
TRANSVERSE_KEY_PITCH_MM = 20
VERTICAL_TAIL_MOUTH_HALF_MM = 2.4
VERTICAL_TAIL_SLOPE = 0.4
VERTICAL_SOCKET_FLOOR_WEB_MM = 3.0
VERTICAL_STOP_THICKNESS_MM = 1.0
VERTICAL_STOP_HEIGHT_MM = 1.4
SIDE_RAIL_RISE_MM = 2
VERTICAL_RAIL_RISE_MM = 0.5
BRIDGE_CLEARANCE_MM = 0.2
BRIDGE_TAIL_LENGTH_MM = 5
BRIDGE_TAIL_SLOPE = 0.3
SIDE_GUIDE_ROOT_HALF_MM = 2.4
SIDE_GUIDE_MOUTH_HALF_MM = 1.4
SIDE_GUIDE_SLOPE = (SIDE_GUIDE_ROOT_HALF_MM - SIDE_GUIDE_MOUTH_HALF_MM) / SIDE_GUIDE_DEPTH_MM


@assembly
class AcrylicLetterClamp:
    """Three separate printed parts installed on the wooden slat."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wood_length_mm = 100
    clamp_length_mm = 56
    dovetail_count = 3
    dovetail_pitch_mm = 20
    dovetail_draft_ratio = 0.1
    dovetail_edge_land_mm = 0.5
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    clip_pad_length_mm = 8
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
            clip_pad_length_mm=self.clip_pad_length_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            dovetail_count=self.dovetail_count,
            dovetail_pitch_mm=self.dovetail_pitch_mm,
            dovetail_draft_ratio=self.dovetail_draft_ratio,
            dovetail_edge_land_mm=self.dovetail_edge_land_mm,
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
            dovetail_count=self.dovetail_count,
            dovetail_pitch_mm=self.dovetail_pitch_mm,
            dovetail_draft_ratio=self.dovetail_draft_ratio,
            dovetail_edge_land_mm=self.dovetail_edge_land_mm,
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


@assembly
class SideAcrylicLetterClamp:
    """Three separate printed parts installed on the wooden slat."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wood_length_mm = 100
    clamp_length_mm = 56
    rail_extension_mm = 4
    brace_station_mm = 10
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    clip_pad_length_mm = 8
    acrylic_thickness_mm = 3
    character = "H"  # Change to A-Z or 0-9 and run again.
    character_offset_mm = 0
    fillet_radius_mm = 0.2

    def build(self):
        SideBaseClamp.with_appearance("#50545B")(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            wall_mm=self.wall_mm,
            underlap_mm=self.underlap_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            brace_width_mm=self.brace_width_mm,
            clip_pad_length_mm=self.clip_pad_length_mm,
            brace_station_mm=self.brace_station_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            rail_extension_mm=self.rail_extension_mm,
            name="Base Frame",
        )
        jaw = SideClampJaw.with_appearance("#287CBA").instance(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            wall_mm=self.wall_mm,
            acrylic_thickness_mm=self.acrylic_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            rail_extension_mm=self.rail_extension_mm,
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

        AcrylicCharacter(
            character=self.character,
            width_mm=self.wood_width_mm,
            thickness_mm=self.acrylic_thickness_mm,
            support_z_mm=self.wood_thickness_mm + self.wall_mm,
            character_offset_mm=self.character_offset_mm,
            name="Acrylic Character",
        ).rotate(z=90)


@assembly
class TransverseAcrylicLetterClamp:
    """Two side rails connected by an independent X-shaped bridge."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wood_length_mm = 100
    clamp_length_mm = 56
    side_wall_mm = 5
    dovetail_side_clearance_mm = 0.24
    brace_station_mm = 10
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    clip_pad_length_mm = 8
    acrylic_thickness_mm = 3
    character = "H"  # Change to A-Z or 0-9 and run again.
    character_offset_mm = 0
    fillet_radius_mm = 0.2

    def build(self):
        rail = TransverseSideRail.with_appearance("#50545B").instance(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            wall_mm=self.wall_mm,
            underlap_mm=self.underlap_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            brace_width_mm=self.brace_width_mm,
            clip_pad_length_mm=self.clip_pad_length_mm,
            brace_station_mm=self.brace_station_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            side_wall_mm=self.side_wall_mm,
            name="Right Rail",
        )
        rail.copy(name="Left Rail").rotate(z=180)
        TransverseBridge.with_appearance("#737A82")(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            wall_mm=self.wall_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            brace_station_mm=self.brace_station_mm,
            brace_width_mm=self.brace_width_mm,
            fillet_radius_mm=self.fillet_radius_mm,
            name="Center Bridge",
        )
        jaw = TransverseClampJaw.with_appearance("#287CBA").instance(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            wall_mm=self.wall_mm,
            acrylic_thickness_mm=self.acrylic_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            side_wall_mm=self.side_wall_mm,
            dovetail_side_clearance_mm=self.dovetail_side_clearance_mm,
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
    clamp_length_mm = 56
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    clip_pad_length_mm = 8
    fillet_radius_mm = 0.2
    dovetail_count = 3
    dovetail_pitch_mm = 20
    dovetail_draft_ratio = 0.1
    dovetail_edge_land_mm = 0.5

    def build(self):
        body = self._build_top_clip()
        body = body.fillet(self.fillet_radius_mm, edges=Edges.ALL)
        body = self._cut_x_brace_openings(body)
        body = self._cut_between_clip_pads(body)
        body = self._cut_dovetails(body)
        return self._relieve_dovetail_edges(body)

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
        return _cut_x_brace_openings(
            body, wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            station_mm=self.dovetail_pitch_mm / 2, brace_width_mm=self.brace_width_mm,
            wall_mm=self.wall_mm, fillet_radius_mm=self.fillet_radius_mm,
        )

    def _cut_between_clip_pads(self, body):
        width = self.wood_width_mm + 2 * (
            self.wall_mm + WOOD_SIDE_CLEARANCE_MM + 1
        )
        return _cut_between_clip_pads(
            body, wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            station_mm=self.dovetail_pitch_mm / 2, clip_pad_length_mm=self.clip_pad_length_mm,
            wall_mm=self.wall_mm, width=width,
        )

    def _cut_dovetails(self, body):
        # YZ section at the outer edge; draft only the two sloping flanks.
        #      +-----+       narrow opening at the top
        #     /       \\
        #    +---------+     wider foot
        inner = self.wood_width_mm / 2 - self.opening_side_margin_mm
        outer = self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall_mm
        top = self.wood_thickness_mm + self.wall_mm
        depth_mm = outer - inner + 3 * GUIDE_CUT_EXTENSION_MM
        # The wood supports the opening; no printed socket floor is needed.
        bottom_mm = self.wood_thickness_mm - GUIDE_SOCKET_FLOOR_OVERRUN_MM
        cutter = _socket_dovetail(
            "Socket",
            x_mm=outer + GUIDE_CUT_EXTENSION_MM,
            center_y_mm=-self.dovetail_pitch_mm,
            bottom_mm=bottom_mm,
            top_mm=top + GUIDE_SOCKET_TOP_EXTENSION_MM,
            upper_half_mm=GUIDE_SOCKET_TOP_HALF_MM,
            depth_mm=depth_mm,
            taper_deg=cadmath.atan(self.dovetail_draft_ratio),
        )
        body = body - cutter
        body = body.linear_pattern(
            cutter, count=self.dovetail_count,
            spacing=2 * self.dovetail_pitch_mm / (self.dovetail_count - 1),
            direction=Axis.Y,
        )
        return body.mirror(Plane.YZ, source=[cutter, body])

    def _relieve_dovetail_edges(self, body):
        # Remove the thin upper corners of each socket.
        # YZ section through the opening, with a vertical land:
        #      |     |       0.5 mm straight edge
        #     /       \\
        #    +---------+     retained dovetail
        inner_mm = (self.wood_width_mm / 2 - self.opening_side_margin_mm
                    - 2 * GUIDE_CUT_EXTENSION_MM)
        outer_mm = (self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM
                    + self.wall_mm + GUIDE_CUT_EXTENSION_MM)
        center_y_mm = -self.dovetail_pitch_mm
        outer_half_mm = (
            GUIDE_SOCKET_TOP_HALF_MM
            + (GUIDE_SOCKET_TOP_EXTENSION_MM + self.dovetail_edge_land_mm)
            * GUIDE_VERTICAL_FLARE_RATIO
        )
        inner_half_mm = outer_half_mm + (
            (outer_mm - inner_mm) * self.dovetail_draft_ratio
            * cadmath.sqrt(1 + GUIDE_VERTICAL_FLARE_RATIO ** 2)
        )
        relief_z_mm = (self.wood_thickness_mm + self.wall_mm
                       - self.dovetail_edge_land_mm)
        with Sketch("Dovetail edge relief", plane=Plane.XY,
                    offset=relief_z_mm) as sketch:
            right = Path2D([
                Start(outer_mm, center_y_mm - outer_half_mm),
                Up(2 * outer_half_mm),
                LineTo(inner_mm, center_y_mm + inner_half_mm),
                Down(2 * inner_half_mm),
                Close(),
            ])
            right.copy().mirror(Axis.Y)
        relief = sketch.extrude(self.dovetail_edge_land_mm + 1)
        body = body - relief
        return body.linear_pattern(
            relief, count=self.dovetail_count,
            spacing=2 * self.dovetail_pitch_mm / (self.dovetail_count - 1),
            direction=Axis.Y,
        )


@component
class ClampJaw:
    """Side-inserted key with an upper retaining lip, but no lower shelf."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wall_mm = 3
    opening_side_margin_mm = 6
    acrylic_thickness_mm = 3
    fillet_radius_mm = 0.2
    clamp_length_mm = 56
    dovetail_count = 3
    dovetail_pitch_mm = 20
    dovetail_draft_ratio = 0.1
    dovetail_edge_land_mm = 0.5

    def build(self):
        arm = self._build_retaining_arm()
        arm = arm.fillet(self.fillet_radius_mm, edges=Edges.ALL)
        arm = self._add_dovetails(arm)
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

    def _add_dovetails(self, arm):
        # Match the socket's vertical neck and sloping retaining flanks.
        #      |     |    neck
        #     /       \\
        #    +---------+  foot, kept parallel to the wood
        inner_mm = self.wood_width_mm / 2 - self.opening_side_margin_mm
        outer_mm = self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall_mm
        top_mm = self.wood_thickness_mm + self.wall_mm
        bottom_mm = self.wood_thickness_mm + GUIDE_BOTTOM_CLEARANCE_MM
        shoulder_mm = top_mm - 1.5 * self.dovetail_edge_land_mm
        neck_half_mm = (
            GUIDE_SOCKET_TOP_HALF_MM
            + (GUIDE_SOCKET_TOP_EXTENSION_MM + self.dovetail_edge_land_mm)
            * GUIDE_VERTICAL_FLARE_RATIO - GUIDE_NECK_SEED_ALLOWANCE_MM
        )
        foot_half_mm = neck_half_mm + (
            shoulder_mm - bottom_mm
        ) * GUIDE_VERTICAL_FLARE_RATIO
        center_y_mm = -self.dovetail_pitch_mm
        with Sketch("Male dovetail", plane=Plane.YZ, offset=outer_mm) as section:
            Path2D([
                Start(center_y_mm - foot_half_mm, bottom_mm),
                Right(2 * foot_half_mm, name="bottom"),
                LineTo(center_y_mm + neck_half_mm, shoulder_mm, name="right_flank"),
                Up(top_mm + GUIDE_KEY_TOP_OVERLAP_MM - shoulder_mm, name="right_neck"),
                Left(2 * neck_half_mm, name="top"),
                Down(top_mm + GUIDE_KEY_TOP_OVERLAP_MM - shoulder_mm, name="left_neck"),
                Close(name="left_flank"),
            ])
        key = section.extrude(outer_mm - inner_mm, dir=Direction.NEGATIVE)
        # Keep the horizontal wood clearance and overlap faces fixed.
        key = key.draft(
            angle_deg=-cadmath.atan(self.dovetail_draft_ratio),
            faces=(
                key.segments["right_flank"], key.segments["right_neck"],
                key.segments["left_neck"], key.segments["left_flank"],
            ),
            neutral_plane=Plane.YZ.move(x=outer_mm),
            pull=-Axis.X,
        )
        arm = arm + key
        return arm.linear_pattern(
            key, count=self.dovetail_count,
            spacing=2 * self.dovetail_pitch_mm / (self.dovetail_count - 1),
            direction=Axis.Y,
        )

    def _trim_key_tops(self, body):
        # Leave the connection to the vertical arm, but clear the acrylic.
        inner = self.wood_width_mm / 2 + ACRYLIC_CLEARANCE_MM
        top = self.wood_thickness_mm + self.wall_mm
        length = self.clamp_length_mm - 2 * JAW_END_MARGIN_MM
        with Sketch("Flush acrylic support", plane=Plane.XY, offset=top) as trim:
            Rectangle2D(inner, length).move(x=inner / 2)
        return body - trim.extrude(self.wall_mm)


@component
class SideBaseClamp:
    """Open X frame with longitudinal guides outside the wood."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    clamp_length_mm = 56
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    clip_pad_length_mm = 8
    brace_station_mm = 10
    fillet_radius_mm = 0.2
    rail_extension_mm = 4

    def build(self):
        body = self._build_top_clip()
        body = self._cut_x_brace_openings(body)
        body = self._cut_between_clip_pads(body)
        body = self._cut_side_guides(body)
        return body.fillet(self.fillet_radius_mm, edges=Edges.ALL)

    def _build_top_clip(self):
        return _build_raised_clip(
            wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm, wall_mm=self.wall_mm,
            underlap_mm=self.underlap_mm, rail_extension_mm=self.rail_extension_mm,
        )

    def _cut_x_brace_openings(self, body):
        return _cut_x_brace_openings(
            body, wood_width_mm=self.wood_width_mm,
            wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            opening_side_margin_mm=self.opening_side_margin_mm,
            station_mm=self.brace_station_mm, brace_width_mm=self.brace_width_mm,
            wall_mm=self.wall_mm, fillet_radius_mm=None,
        )

    def _cut_between_clip_pads(self, body):
        width = self.wood_width_mm + 2 * (
            self.wall_mm + WOOD_SIDE_CLEARANCE_MM + self.rail_extension_mm + 1
        )
        return _cut_between_clip_pads(
            body, wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            station_mm=self.brace_station_mm, clip_pad_length_mm=self.clip_pad_length_mm,
            wall_mm=self.wall_mm, width=width,
        )

    def _cut_side_guides(self, body):
        # XZ: widest at the guide root; opening faces outward.
        # Sliding direction is Y, along the wooden slat.
        mouth = self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall_mm + self.rail_extension_mm
        root = mouth - SIDE_GUIDE_DEPTH_MM
        z = self.wood_thickness_mm + SIDE_RAIL_RISE_MM / 2
        root_half = SIDE_GUIDE_ROOT_HALF_MM
        outer_half = SIDE_GUIDE_MOUTH_HALF_MM - SIDE_GUIDE_SLOPE * GUIDE_CUT_EXTENSION_MM
        with Sketch("Longitudinal side guides", plane=Plane.XZ) as section:
            right = Path2D([
                Start(root, z - root_half),
                LineTo(mouth + GUIDE_CUT_EXTENSION_MM, z - outer_half),
                Up(2 * outer_half),
                LineTo(root, z + root_half),
                Close(),
            ])
            right.copy().mirror(Axis.Y)
        return body - section.extrude(
            self.clamp_length_mm + 2 * GUIDE_CUT_EXTENSION_MM,
            dir=Direction.BOTH,
        )


@component
class TransverseSideRail:
    """One full-height hooked side, with upper jaw and bridge sockets."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    clamp_length_mm = 56
    wall_mm = 3
    underlap_mm = 4
    opening_side_margin_mm = 6
    brace_width_mm = 6
    clip_pad_length_mm = 8
    brace_station_mm = 10
    fillet_radius_mm = 0.2
    side_wall_mm = 5

    def build(self):
        rail = self._build_side()
        rail = self._cut_between_clip_pads(rail)
        rail = self._cut_transverse_sockets(rail)
        rail = self._cut_bridge_sockets(rail)
        return rail.fillet(self.fillet_radius_mm, edges=Edges.ALL)

    def _build_side(self):
        half_width = self.wood_width_mm / 2
        inner = half_width + WOOD_SIDE_CLEARANCE_MM
        outer = inner + self.side_wall_mm
        deck_edge = half_width - self.opening_side_margin_mm
        tip = half_width - self.underlap_mm
        hook_top = -HOOK_CLEARANCE_MM
        bottom = hook_top - self.wall_mm
        with Sketch("Flush right side rail", plane=Plane.XZ) as section:
            Path2D([
                Start(outer, bottom),
                Left(outer - tip - HOOK_RAMP_WIDTH_MM),
                LineTo(tip, hook_top - HOOK_RAMP_HEIGHT_MM),
                Up(HOOK_RAMP_HEIGHT_MM),
                Right(inner - tip),
                # Straight wood-facing surface; no material behind the tails.
                Up(self.wood_thickness_mm - hook_top),
                Left(inner - deck_edge),
                Up(self.wall_mm),
                Right(inner - deck_edge),
                Up(VERTICAL_RAIL_RISE_MM),
                Right(self.side_wall_mm),
                Close(),
            ])
        return section.extrude(self.clamp_length_mm, dir=Direction.BOTH)

    def _cut_between_clip_pads(self, rail):
        width = self.wood_width_mm + 2 * (
            WOOD_SIDE_CLEARANCE_MM + self.side_wall_mm + 1
        )
        return _cut_between_clip_pads(
            rail, wood_thickness_mm=self.wood_thickness_mm,
            clamp_length_mm=self.clamp_length_mm,
            station_mm=self.brace_station_mm, clip_pad_length_mm=self.clip_pad_length_mm,
            wall_mm=self.wall_mm, width=width,
            cut_top=(self.wood_thickness_mm / 2 - ACRYLIC_CLEARANCE_MM
                     - VERTICAL_SOCKET_FLOOR_WEB_MM),
        )

    def _cut_transverse_sockets(self, rail):
        mouth = self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.side_wall_mm
        rail_top = self.wood_thickness_mm + self.wall_mm + VERTICAL_RAIL_RISE_MM
        bottom = self.wood_thickness_mm / 2 - ACRYLIC_CLEARANCE_MM
        # Cut from the inner deck to the back of the lower outer stop.
        # The second, shallower slot exposes the blue tooth above the lip.
        # X: inside deck ---- socket ---- |stop| outside
        deck_edge = self.wood_width_mm / 2 - self.opening_side_margin_mm
        stop_inner = mouth - VERTICAL_STOP_THICKNESS_MM
        entry = deck_edge - GUIDE_CUT_EXTENSION_MM
        rail = rail - _vertical_socket_row(
            "Inner jaw entries", stop_inner, bottom, rail_top,
            stop_inner - entry, Direction.NEGATIVE,
        )
        return rail - _vertical_socket_row(
            "Outer visible dovetails", mouth + GUIDE_CUT_EXTENSION_MM,
            bottom + VERTICAL_STOP_HEIGHT_MM, rail_top,
            VERTICAL_STOP_THICKNESS_MM + GUIDE_CUT_EXTENSION_MM,
            Direction.NEGATIVE,
        )

    def _cut_bridge_sockets(self, rail):
        # XY dovetail, open upwards: the bridge drops between fixed rails.
        root = self.wood_width_mm / 2 - self.opening_side_margin_mm - BRIDGE_CLEARANCE_MM
        neck = self.brace_width_mm / 2 + BRIDGE_CLEARANCE_MM
        length = BRIDGE_TAIL_LENGTH_MM + BRIDGE_CLEARANCE_MM
        foot = neck + length * BRIDGE_TAIL_SLOPE
        end = root + length
        with Sketch("Vertical bridge sockets", plane=Plane.XY,
                    offset=self.wood_thickness_mm - BRIDGE_CLEARANCE_MM) as sockets:
            for center in (-self.brace_station_mm, self.brace_station_mm):
                Path2D([
                    Start(root - BRIDGE_CLEARANCE_MM, center - neck),
                    LineTo(end, center - foot),
                    Up(2 * foot),
                    LineTo(root - BRIDGE_CLEARANCE_MM, center + neck),
                    Close(),
                ])
        return rail - sockets.extrude(self.wall_mm + 2 * BRIDGE_CLEARANCE_MM)


@component
class TransverseBridge:
    """Independent X-shaped connector with straight vertical dovetail ends."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wall_mm = 3
    opening_side_margin_mm = 6
    brace_station_mm = 10
    brace_width_mm = 6
    fillet_radius_mm = 0.2

    def build(self):
        half_rib = self.brace_width_mm / 2
        station = self.brace_station_mm
        inner_y = station - half_rib
        outer_y = station + half_rib
        tip = half_rib * cadmath.sqrt(2)
        root = self.wood_width_mm / 2 - self.opening_side_margin_mm - BRIDGE_CLEARANCE_MM
        end = root + BRIDGE_TAIL_LENGTH_MM
        flare = BRIDGE_TAIL_LENGTH_MM * BRIDGE_TAIL_SLOPE
        # The XY tails prevent outward rail motion. All sections share
        # the same outline along Z, so the rails need not move at assembly.
        quadrant = [
            (tip, 0), (station, inner_y), (root, inner_y),
            (end, inner_y - flare), (end, outer_y + flare),
            (root, outer_y), (station, outer_y), (0, tip),
        ]
        upper = quadrant + [(-x, y) for x, y in reversed(quadrant[:-1])]
        outline = upper + [(x, -y) for x, y in reversed(upper[1:-1])]
        with Sketch("X bridge with four dovetails", plane=Plane.XY,
                    offset=self.wood_thickness_mm) as profile:
            Path2D([
                Start(*outline[0]),
                *(LineTo(*point) for point in outline[1:]),
                Close(),
            ])
        return profile.extrude(self.wall_mm).fillet(self.fillet_radius_mm, edges=Edges.ALL)


@component
class TransverseClampJaw:
    """Continuous retaining jaw with three exposed downward dovetails."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wall_mm = 3
    acrylic_thickness_mm = 3
    clamp_length_mm = 56
    side_wall_mm = 5
    dovetail_side_clearance_mm = 0.24
    fillet_radius_mm = 0.2

    def build(self):
        jaw = self._build_retaining_jaw()
        jaw = self._add_vertical_teeth(jaw)
        jaw = self._notch_outer_stop(jaw)
        return jaw.fillet(self.fillet_radius_mm, edges=Edges.ALL)

    def _notch_outer_stop(self, jaw):
        """Clear the retaining lip with 0.2 mm axial and vertical gaps."""
        mouth = self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.side_wall_mm
        bottom = self.wood_thickness_mm / 2
        # The tooth foot ends just inside the outer stop. The visible
        # upper part of the tooth still reaches the outside rail face.
        with Sketch("Outer stop clearance", plane=Plane.XZ) as notch:
            Path2D([
                Start(mouth - VERTICAL_STOP_THICKNESS_MM - ACRYLIC_CLEARANCE_MM,
                      bottom - GUIDE_CUT_EXTENSION_MM),
                Right(VERTICAL_STOP_THICKNESS_MM + ACRYLIC_CLEARANCE_MM
                      + GUIDE_CUT_EXTENSION_MM),
                Up(VERTICAL_STOP_HEIGHT_MM + GUIDE_CUT_EXTENSION_MM),
                Left(VERTICAL_STOP_THICKNESS_MM + ACRYLIC_CLEARANCE_MM
                     + GUIDE_CUT_EXTENSION_MM),
                Close(),
            ])
        return jaw - notch.extrude(
            self.clamp_length_mm + 2 * GUIDE_CUT_EXTENSION_MM, dir=Direction.BOTH,
        )

    def _build_retaining_jaw(self):
        # XZ: continuous side face and inner wall capture the acrylic.
        #                    +-----------+ Z lip top
        # acrylic +----------+           |
        #         |          +           | outer face flush with frame
        #         |          |           |
        # support +----------+-----------+ jaw bottom clears the rail
        mouth = (self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM
                 + self.side_wall_mm)
        inner = self.wood_width_mm / 2 + ACRYLIC_CLEARANCE_MM
        lip_inner = self.wood_width_mm / 2 - LIP_OVERLAP_MM
        rail_top = self.wood_thickness_mm + self.wall_mm + VERTICAL_RAIL_RISE_MM
        bottom = rail_top + ACRYLIC_CLEARANCE_MM
        lip_bottom = (self.wood_thickness_mm + self.wall_mm
                      + self.acrylic_thickness_mm + ACRYLIC_CLEARANCE_MM)
        lip_top = lip_bottom + LIP_THICKNESS_MM
        with Sketch("Continuous retaining jaw", plane=Plane.XZ) as section:
            Path2D([
                Start(inner, bottom),
                Right(mouth - inner),
                Up(lip_top - bottom),
                Left(mouth - lip_inner),
                Down(LIP_THICKNESS_MM),
                Right(inner - lip_inner),
                Close(),
            ])
        return section.extrude(
            self.clamp_length_mm - 2 * JAW_END_MARGIN_MM, dir=Direction.BOTH,
        )

    def _add_vertical_teeth(self, jaw):
        # YZ: a straight taper joins the wider foot to the continuous jaw.
        #     ===============  retaining jaw
        #          /   \\
        #         /     \\
        #        +-------+
        # Teeth and rail have the same outer X face.
        mouth = (self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM
                 + self.side_wall_mm)
        rail_top = self.wood_thickness_mm + self.wall_mm + VERTICAL_RAIL_RISE_MM
        bottom = self.wood_thickness_mm / 2
        # Horizontal clearance per flank; the socket stays unchanged.
        neck_half = VERTICAL_TAIL_MOUTH_HALF_MM - self.dovetail_side_clearance_mm
        foot_half = neck_half + (rail_top - bottom) * VERTICAL_TAIL_SLOPE
        top = rail_top + ACRYLIC_CLEARANCE_MM + GUIDE_KEY_TOP_OVERLAP_MM
        top_half = neck_half - (top - rail_top) * VERTICAL_TAIL_SLOPE
        # Three fixed teeth; an editable straight contour join pattern is open in #475.
        for center_y in (-TRANSVERSE_KEY_PITCH_MM, 0, TRANSVERSE_KEY_PITCH_MM):
            with Sketch("Vertical male dovetail", plane=Plane.YZ, offset=mouth) as section:
                Path2D([
                    Start(center_y - foot_half, bottom),
                    Right(2 * foot_half),
                    LineTo(center_y + top_half, top),
                    Left(2 * top_half),
                    Close(),
                ])
            tooth = section.extrude(
                self.side_wall_mm,
                dir=Direction.NEGATIVE,
            )
            jaw = jaw + tooth
        return jaw


@component
class SideClampJaw:
    """One constant-section key and acrylic retaining lip."""

    wood_width_mm = 60
    wood_thickness_mm = 10
    wall_mm = 3
    acrylic_thickness_mm = 3
    clamp_length_mm = 56
    rail_extension_mm = 4
    fillet_radius_mm = 0.2

    def build(self):
        # XZ: one profile combines the key and the retaining arm.
        #                 +-----------+ top lip extends inward
        #                 +-------+   |
        #                         |   |
        #                  /------+   |
        #     rail groove <           |
        #                  \----------+
        mouth = self.wood_width_mm / 2 + WOOD_SIDE_CLEARANCE_MM + self.wall_mm + self.rail_extension_mm
        face = mouth + ACRYLIC_CLEARANCE_MM
        root = mouth - SIDE_GUIDE_DEPTH_MM + ACRYLIC_CLEARANCE_MM
        z = self.wood_thickness_mm + SIDE_RAIL_RISE_MM / 2
        root_half = SIDE_GUIDE_ROOT_HALF_MM - SIDE_GUIDE_SLOPE * ACRYLIC_CLEARANCE_MM - ACRYLIC_CLEARANCE_MM
        neck_half = SIDE_GUIDE_MOUTH_HALF_MM - SIDE_GUIDE_SLOPE * ACRYLIC_CLEARANCE_MM - ACRYLIC_CLEARANCE_MM
        lip_inner = self.wood_width_mm / 2 - LIP_OVERLAP_MM
        # The lip follows the acrylic support, not the guide center.
        lip_bottom = (self.wood_thickness_mm + self.wall_mm
                      + self.acrylic_thickness_mm + ACRYLIC_CLEARANCE_MM)
        lip_top = lip_bottom + LIP_THICKNESS_MM
        with Sketch("Side sliding jaw", plane=Plane.XZ) as section:
            Path2D([
                Start(root, z - root_half),
                LineTo(face, z - neck_half),
                Right(self.wall_mm),
                Up(lip_top - z + neck_half),
                Left(face + self.wall_mm - lip_inner),
                Down(LIP_THICKNESS_MM),
                Right(face - lip_inner),
                Down(lip_bottom - z - neck_half),
                LineTo(root, z + root_half),
                Close(),
            ])
        jaw = section.extrude(
            self.clamp_length_mm - 2 * JAW_END_MARGIN_MM, dir=Direction.BOTH,
        )
        return jaw.fillet(self.fillet_radius_mm, edges=Edges.ALL)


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


def _socket_dovetail(name, x_mm, center_y_mm, bottom_mm, top_mm,
              upper_half_mm, depth_mm, taper_deg):
    """Make the drafted trapezoidal socket."""
    lower_half = upper_half_mm + (top_mm - bottom_mm) * GUIDE_VERTICAL_FLARE_RATIO
    with Sketch(name, plane=Plane.YZ, offset=x_mm) as section:
        Path2D([
            Start(center_y_mm - lower_half, bottom_mm),
            Right(2 * lower_half, name="bottom"),
            LineTo(center_y_mm + upper_half_mm, top_mm, name="right_flank"),
            Left(2 * upper_half_mm, name="top"),
            Close(name="left_flank"),
        ])
    cutter = section.extrude(depth_mm, dir=Direction.NEGATIVE)
    return cutter.draft(
        angle_deg=-taper_deg,
        faces=(cutter.segments["right_flank"], cutter.segments["left_flank"]),
        neutral_plane=Plane.YZ.move(x=x_mm),
        pull=-Axis.X,
    )


def _cut_x_brace_openings(body, *, wood_width_mm, wood_thickness_mm,
                          clamp_length_mm, opening_side_margin_mm,
                          station_mm, brace_width_mm, wall_mm, fillet_radius_mm):
    """Open the four regions around the X brace and retaining pads."""
    # XY: the diagonal ribs meet the side rails at Y +/- station_mm.
    #   |-----\\    /-----|   +station
    #   |       XX       |
    #   |-----/    \\-----|   -station
    half_width = wood_width_mm / 2 - opening_side_margin_mm
    half_length = clamp_length_mm / 2
    station = station_mm
    half_rib = brace_width_mm / 2
    tip = half_rib * cadmath.sqrt(2)
    inner_y = station - half_rib
    outer_y = station + half_rib
    end_y = half_length + 1
    radius = fillet_radius_mm

    with Sketch("Compact X openings", plane=Plane.XY,
                offset=wood_thickness_mm) as opening:
        side = Path2D([
            Start(tip, 0),
            LineTo(station, -inner_y, radius=radius),
            LineTo(half_width, -inner_y, radius=radius),
            LineTo(half_width, inner_y, radius=radius),
            LineTo(station, inner_y, radius=radius),
            Close(radius=radius),
        ])
        side.copy().mirror(Axis.Y)
        end = Path2D([
            Start(0, tip),
            LineTo(station, outer_y, radius=radius),
            LineTo(half_width, outer_y, radius=radius),
            LineTo(half_width, end_y, radius=radius),
            LineTo(-half_width, end_y, radius=radius),
            LineTo(-half_width, outer_y, radius=radius),
            LineTo(-station, outer_y, radius=radius),
            Close(radius=radius),
        ])
        end.copy().mirror(Axis.X)
    return body - opening.extrude(wall_mm + 1)


def _cut_between_clip_pads(body, *, wood_thickness_mm, clamp_length_mm,
                           station_mm, clip_pad_length_mm, wall_mm, width,
                           cut_top=None):
    """Leave two retaining hooks per side at the X brace stations."""
    station = station_mm
    half_pad = clip_pad_length_mm / 2
    half_length = clamp_length_mm / 2
    bottom = -HOOK_CLEARANCE_MM - wall_mm - 1
    if cut_top is None:
        cut_top = wood_thickness_mm - wall_mm
    outer_start = station + half_pad
    outer_end = half_length + 1

    with Sketch("Separate retaining pads", plane=Plane.XY,
                offset=bottom) as opening:
        Rectangle2D(width, 2 * (station - half_pad))
        Rectangle2D(width, outer_end - outer_start).move(
            y=(outer_start + outer_end) / 2,
        )
        Rectangle2D(width, outer_end - outer_start).move(
            y=-(outer_start + outer_end) / 2,
        )
    return body - opening.extrude(cut_top - bottom)


def _build_raised_clip(*, wood_width_mm, wood_thickness_mm, clamp_length_mm,
                       wall_mm, underlap_mm, rail_extension_mm,
                       rail_rise_mm=SIDE_RAIL_RISE_MM):
    # XZ section: widen the upper rail outward, not over the wood.
    #     +-------------------------+
    #     | +---------------------+ |
    #     | |       wood          | |
    #     | +---------------------+ |
    #     +-----+             +-----+
    #         4 mm  open 52 mm  4 mm
    half_width = wood_width_mm / 2
    inner = half_width + WOOD_SIDE_CLEARANCE_MM
    outer = inner + wall_mm
    tip = half_width - underlap_mm
    hook_top = -HOOK_CLEARANCE_MM
    bottom = hook_top - wall_mm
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
            LineTo(-inner, wood_thickness_mm),
            Right(inner),
            Up(wall_mm),
            Left(outer),
            Up(rail_rise_mm),
            Left(rail_extension_mm),
            Down(2 * wall_mm + rail_rise_mm),
            Right(rail_extension_mm),
            Close(),
        ])
        section.mirror(half, Axis.Y)
    return section.extrude(clamp_length_mm, dir=Direction.BOTH)


def _vertical_socket_row(name, x, bottom, rail_top, depth, direction):
    """Three top-open female dovetail contours in the YZ plane."""
    top = rail_top + GUIDE_CUT_EXTENSION_MM
    lower_half = (VERTICAL_TAIL_MOUTH_HALF_MM
                  + (rail_top - bottom) * VERTICAL_TAIL_SLOPE)
    upper_half = (VERTICAL_TAIL_MOUTH_HALF_MM
                  - GUIDE_CUT_EXTENSION_MM * VERTICAL_TAIL_SLOPE)
    with Sketch(name, plane=Plane.YZ, offset=x) as section:
        for center_y in (-TRANSVERSE_KEY_PITCH_MM, 0, TRANSVERSE_KEY_PITCH_MM):
            Path2D([
                Start(center_y - lower_half, bottom),
                Right(2 * lower_half),
                LineTo(center_y + upper_half, top),
                Left(2 * upper_half),
                Close(),
            ])
    return section.extrude(depth, dir=direction)
