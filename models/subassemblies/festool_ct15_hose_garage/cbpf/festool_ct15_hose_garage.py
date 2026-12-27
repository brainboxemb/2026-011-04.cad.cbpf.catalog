"""Removable CT 15 hose garage mount with automatic snap latches.

The plate rests on the vacuum's outer frame. Two spring-loaded catches
snap under the carrying grip when the plate is lowered. The original cord can run
over the plate without moving its anchor points.
"""
from enum import Enum

from cbpf import *
import festool_ct15 as ct15


# Trial dimensions, in mm. The CT 15 reference is not yet measured.
PLATE_LENGTH_MM = ct15.FRAME_WIDTH_MM + 10
PLATE_DEPTH_MM = 250
PLATE_THICKNESS_MM = 8
PLATE_RADIUS_MM = 15
GRIP_TOP_Z_MM = ct15.LID_CLOSED_Z_MM + ct15.PANEL_TOP_MM + ct15.SURROUND_HEIGHT_MM
GRIP_UNDERSIDE_Z_MM = ct15.LID_CLOSED_Z_MM + ct15.GRIP_BOTTOM_MM
PLATE_BOTTOM_Z_MM = GRIP_TOP_Z_MM + 1.1
PAD_HEIGHT_MM = PLATE_BOTTOM_Z_MM - ct15.FRAME_HEIGHT_MM
PAD_WIDTH_MM = 24
PAD_LENGTH_MM = 60
PAD_X_MM = 190
PAD_Y_MM = 75
SIDE_CLEARANCE_MM = 1
LIP_THICKNESS_MM = 4
LIP_DROP_MM = 20
LIP_X_MM = ct15.FRAME_WIDTH_MM / 2 + SIDE_CLEARANCE_MM + LIP_THICKNESS_MM / 2

WINDOW_WIDTH_MM = 65
WINDOW_LENGTH_MM = 174
WINDOW_RADIUS_MM = 12
WINDOW_X_MM = 145
CORD_CHANNEL_RADIUS_MM = 5

# The two catches slide in opposite directions, across the grip.
HOOK_X_OFFSET_MM = 40
HOOK_LOCKED_Y_MM = 25
HOOK_WIDTH_MM = 18
HOOK_STEM_DEPTH_MM = 12
HOOK_TOE_DEPTH_MM = 21
HOOK_SHOULDER_Z_MM = 5
HOOK_RAMP_TIP_Z_MM = 3
HOOK_RAMP_BOTTOM_Z_MM = -7
HOOK_OUTWARD_TRAVEL_MM = 12
HOOK_VERTICAL_CLEARANCE_MM = 0.5
HOOK_BASE_Z_MM = GRIP_UNDERSIDE_Z_MM - HOOK_SHOULDER_Z_MM - HOOK_VERTICAL_CLEARANCE_MM
PLATE_TOP_Z_MM = PLATE_BOTTOM_Z_MM + PLATE_THICKNESS_MM
HOOK_STEM_TOP_MM = PLATE_TOP_Z_MM - HOOK_BASE_Z_MM
GUIDE_CLEARANCE_MM = 1
GUIDE_WIDTH_MM = HOOK_WIDTH_MM + 2 * GUIDE_CLEARANCE_MM
GUIDE_LENGTH_MM = HOOK_STEM_DEPTH_MM + HOOK_OUTWARD_TRAVEL_MM + 2 * GUIDE_CLEARANCE_MM
GUIDE_Y_MM = HOOK_LOCKED_Y_MM + HOOK_OUTWARD_TRAVEL_MM / 2

CARRIAGE_WIDTH_MM = 28
CARRIAGE_DEPTH_MM = 16
CARRIAGE_HEIGHT_MM = 8
THUMB_WIDTH_MM = 10
THUMB_DEPTH_MM = 10
THUMB_HEIGHT_MM = 8

# Local +Y is the release direction. A fixed cover traps the carriage
# between its roof and the plate while leaving the thumb tab accessible.
COVER_WIDTH_MM = 36
COVER_INNER_WIDTH_MM = 29
COVER_INNER_HEIGHT_MM = 9
COVER_HEIGHT_MM = 12
COVER_INNER_Y_MIN_MM = -CARRIAGE_DEPTH_MM / 2
COVER_INNER_Y_MAX_MM = 46
COVER_Y_MIN_MM = -12
COVER_Y_MAX_MM = 50
COVER_FLANGE_WIDTH_MM = 6
COVER_FLANGE_HEIGHT_MM = 4
COVER_SCREW_X_MM = 21
COVER_SCREW_Y_MM = (0, 38)
COVER_CLEARANCE_BORE_MM = 3.5
PLATE_PILOT_DIAMETER_MM = 2.5
PLATE_PILOT_DEPTH_MM = 5

# Spring envelopes only: the wire diameter and spring force are not known.
SPRING_OD_MM = 8
SPRING_ID_MM = 5
SPRING_PIN_DIAMETER_MM = 4
SPRING_PIN_LENGTH_MM = 8
SPRING_Z_MM = CARRIAGE_HEIGHT_MM / 2


class ClampPosition(Enum):
    LOCKED = "locked"
    RELEASED = "released"


@component
class CT15MountingPlate:
    """Wide plate with four support pads and four locating lips."""

    def build(self):
        plate = RoundedRectangle2D(
            PLATE_LENGTH_MM, PLATE_DEPTH_MM, radius=PLATE_RADIUS_MM,
        ).extrude(PLATE_THICKNESS_MM)
        plate = self._add_side_supports(plate)
        plate = self._cut_windows(plate)
        plate = self._cut_cord_channels(plate)
        plate = self._cut_hook_guides(plate)
        return self._cut_cover_pilots(plate)

    def _add_side_supports(self, plate):
        """Seat the plate on the frame and locate it over the side edges."""
        # Cross-section at a support station:
        # plate  =========================
        #                pad |gap| lip
        # frame   ===========|   |
        #                         |  <- lip extends below the frame top
        for side in (-1, 1):
            for end in (-1, 1):
                pad = Box(
                    PAD_WIDTH_MM, PAD_LENGTH_MM, PAD_HEIGHT_MM,
                    anchor=Anchor.TOP,
                ).move(x=side * PAD_X_MM, y=end * PAD_Y_MM)
                plate = plate + pad
                lip = Box(
                    LIP_THICKNESS_MM, PAD_LENGTH_MM, LIP_DROP_MM,
                    anchor=Anchor.TOP,
                ).move(x=side * LIP_X_MM, y=end * PAD_Y_MM)
                plate = plate + lip
        return plate

    def _cut_windows(self, plate):
        """Remove material at either end without cutting the support pads."""
        for side in (-1, 1):
            opening = RoundedRectangle2D(
                WINDOW_WIDTH_MM, WINDOW_LENGTH_MM, radius=WINDOW_RADIUS_MM,
            ).extrude(PLATE_THICKNESS_MM + 2).move(x=side * WINDOW_X_MM, z=-1)
            plate = plate - opening
        return plate

    def _cut_cord_channels(self, plate):
        """Leave two open channels running between the original cord anchors."""
        for side in (-1, 1):
            channel = Cylinder(
                r=CORD_CHANNEL_RADIUS_MM, h=PLATE_DEPTH_MM + 2, axis=Axis.Y,
            ).move(
                x=ct15.CORD_CENTER_X_MM + side * ct15.CORD_SPACING_MM / 2,
                z=PLATE_THICKNESS_MM,
            )
            plate = plate - channel
        return plate

    def _cut_hook_guides(self, plate):
        """Allow the catch stems to move away from the grip."""
        for side in (-1, 1):
            guide = Box(
                GUIDE_WIDTH_MM, GUIDE_LENGTH_MM, PLATE_THICKNESS_MM + 2,
                anchor=Anchor.BOTTOM,
            ).move(
                x=ct15.HANDLE_X_MM - side * HOOK_X_OFFSET_MM,
                y=side * GUIDE_Y_MM, z=-1,
            )
            plate = plate - guide
        return plate

    def _cut_cover_pilots(self, plate):
        """Locate the fixed covers with four blind pilot holes each."""
        for side in (-1, 1):
            for edge in (-1, 1):
                for station in COVER_SCREW_Y_MM:
                    bore = Cylinder(
                        d=PLATE_PILOT_DIAMETER_MM,
                        h=PLATE_PILOT_DEPTH_MM + 1,
                        anchor=Anchor.BOTTOM,
                    ).move(
                        x=ct15.HANDLE_X_MM - side * HOOK_X_OFFSET_MM + edge * COVER_SCREW_X_MM,
                        y=side * (HOOK_LOCKED_Y_MM + station),
                        z=PLATE_THICKNESS_MM - PLATE_PILOT_DEPTH_MM,
                    )
                    plate = plate - bore
        return plate


@component
class CT15SlidingHook:
    """Ramped catch, sliding carriage and integral thumb tab."""

    def build(self):
        catch = self._build_ramped_foot()
        stem = Box(
            HOOK_WIDTH_MM, HOOK_STEM_DEPTH_MM,
            HOOK_STEM_TOP_MM - HOOK_SHOULDER_Z_MM,
            anchor=Anchor.BOTTOM,
        ).move(z=HOOK_SHOULDER_Z_MM)
        catch = catch + stem
        carriage = Box(
            CARRIAGE_WIDTH_MM, CARRIAGE_DEPTH_MM, CARRIAGE_HEIGHT_MM,
            anchor=Anchor.BOTTOM,
        ).move(z=HOOK_STEM_TOP_MM)
        catch = catch + carriage
        thumb = Box(
            THUMB_WIDTH_MM, THUMB_DEPTH_MM, THUMB_HEIGHT_MM,
            anchor=Anchor.BOTTOM,
        ).move(z=HOOK_STEM_TOP_MM + CARRIAGE_HEIGHT_MM)
        catch = catch + thumb
        pin = Cylinder(
            d=SPRING_PIN_DIAMETER_MM, h=SPRING_PIN_LENGTH_MM,
            axis=Axis.Y,
        ).move(
            y=CARRIAGE_DEPTH_MM / 2 + SPRING_PIN_LENGTH_MM / 2,
            z=HOOK_STEM_TOP_MM + SPRING_Z_MM,
        )
        return catch + pin

    def _build_ramped_foot(self):
        """Form the inclined entry face and flat upper retaining shoulder.

        Section in the YZ plane (+Y points away from the grip):
        the inward toe is thin; the ramp slopes down to the stem.
        The flat upper face resists upward removal.
        """
        half_stem = HOOK_STEM_DEPTH_MM / 2
        section = Polygon2D([
            (-HOOK_TOE_DEPTH_MM, HOOK_RAMP_TIP_Z_MM),
            (-HOOK_TOE_DEPTH_MM, HOOK_SHOULDER_Z_MM),
            (half_stem, HOOK_SHOULDER_Z_MM),
            (half_stem, HOOK_RAMP_BOTTOM_Z_MM),
            (-half_stem, HOOK_RAMP_BOTTOM_Z_MM),
        ])
        # Map section X/Y to physical Y/Z and extrude across physical X.
        return section.extrude((-HOOK_WIDTH_MM / 2, HOOK_WIDTH_MM / 2)).rotate(
            x=90, z=90,
        )


@component
class CT15LatchCover:
    """Fixed open-bottom cover with guide surfaces, spring seat and flanges."""

    def build(self):
        cover = self._build_guide()
        cover = self._add_mounting_flange(cover)
        pin = Cylinder(
            d=SPRING_PIN_DIAMETER_MM, h=SPRING_PIN_LENGTH_MM,
            axis=Axis.Y,
        ).move(
            y=COVER_INNER_Y_MAX_MM - SPRING_PIN_LENGTH_MM / 2,
            z=SPRING_Z_MM,
        )
        return cover + pin

    def _build_guide(self):
        """Keep the carriage inside the cover while its tab slides on top."""
        cover = Box(
            COVER_WIDTH_MM, COVER_Y_MAX_MM - COVER_Y_MIN_MM,
            COVER_HEIGHT_MM, anchor=Anchor.BOTTOM,
        ).move(y=(COVER_Y_MIN_MM + COVER_Y_MAX_MM) / 2)
        cavity = Box(
            COVER_INNER_WIDTH_MM, COVER_INNER_Y_MAX_MM - COVER_INNER_Y_MIN_MM,
            COVER_INNER_HEIGHT_MM + 1, anchor=Anchor.BOTTOM,
        ).move(
            y=(COVER_INNER_Y_MAX_MM + COVER_INNER_Y_MIN_MM) / 2, z=-1,
        )
        cover = cover - cavity
        # The outer edge of the opening limits release travel to 12 mm.
        slot_min = -THUMB_DEPTH_MM / 2 - 1
        slot_max = THUMB_DEPTH_MM / 2 + HOOK_OUTWARD_TRAVEL_MM
        slot = Box(
            THUMB_WIDTH_MM + 2, slot_max - slot_min,
            COVER_HEIGHT_MM - COVER_INNER_HEIGHT_MM + 2,
            anchor=Anchor.BOTTOM,
        ).move(
            y=(slot_min + slot_max) / 2, z=COVER_INNER_HEIGHT_MM - 1,
        )
        return cover - slot

    def _add_mounting_flange(self, cover):
        """Provide four clearance holes for cover assembly screws."""
        for side in (-1, 1):
            flange = Box(
                COVER_FLANGE_WIDTH_MM, COVER_Y_MAX_MM - COVER_Y_MIN_MM,
                COVER_FLANGE_HEIGHT_MM, anchor=Anchor.BOTTOM,
            ).move(
                x=side * (COVER_WIDTH_MM + COVER_FLANGE_WIDTH_MM) / 2,
                y=(COVER_Y_MIN_MM + COVER_Y_MAX_MM) / 2,
            )
            cover = cover + flange
            for station in COVER_SCREW_Y_MM:
                bore = Cylinder(
                    d=COVER_CLEARANCE_BORE_MM,
                    h=COVER_FLANGE_HEIGHT_MM + 2, anchor=Anchor.BOTTOM,
                ).move(x=side * COVER_SCREW_X_MM, y=station, z=-1)
                cover = cover - bore
        return cover


@component
class CT15SpringEnvelope:
    """Space occupied by a compression spring at the selected length."""

    def __init__(self, length_mm):
        self.length_mm = length_mm

    def build(self):
        outer = Cylinder(d=SPRING_OD_MM, h=self.length_mm, axis=Axis.Y)
        inner = Cylinder(d=SPRING_ID_MM, h=self.length_mm + 2, axis=Axis.Y)
        return outer - inner


@assembly
class CT15HoseGarageMount:
    """Mount and unchanged CT 15 housing, with the catches in one position."""

    def __init__(self, position=ClampPosition.LOCKED):
        self.position = position

    def build(self):
        ct15.FestoolCT15()
        CT15MountingPlate.with_appearance("#3384B5")(
            name="Mounting plate",
        ).at(z=PLATE_BOTTOM_Z_MM)
        self._place_latches()

    def _place_latches(self):
        """Keep the covers fixed while both catches slide against their springs."""
        travel = 0
        if self.position == ClampPosition.RELEASED:
            travel = HOOK_OUTWARD_TRAVEL_MM
        spring_start = CARRIAGE_DEPTH_MM / 2 + travel
        spring_length = COVER_INNER_Y_MAX_MM - spring_start

        for side, label in ((1, "Rear"), (-1, "Front")):
            x = ct15.HANDLE_X_MM - side * HOOK_X_OFFSET_MM
            rotation = (0, 0, 0) if side == 1 else (0, 0, 180)

            CT15SlidingHook.with_appearance("#F3A536").instance(
                name=label + " snap catch",
            ).at(x=x, y=side * (HOOK_LOCKED_Y_MM + travel),
                 z=HOOK_BASE_Z_MM, rotation=rotation)
            CT15LatchCover.with_appearance("#39434B").instance(
                name=label + " fixed guide cover",
            ).at(x=x, y=side * HOOK_LOCKED_Y_MM,
                 z=PLATE_TOP_Z_MM, rotation=rotation)
            CT15SpringEnvelope.with_appearance("#B9BFC4").instance(
                length_mm=spring_length, name=label + " spring envelope",
            ).at(x=x, y=side * (HOOK_LOCKED_Y_MM + spring_start + spring_length / 2),
                 z=PLATE_TOP_Z_MM + SPRING_Z_MM, rotation=rotation)
