"""Removable CT 15 hose garage mounting interface, first trial.

The plate rests on the vacuum's outer frame. Two sliding hooks pull
against the underside of the carrying grip. The original cord can run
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

# Each hook has a rectangular stem and an inward-projecting foot.
HOOK_X_OFFSET_MM = 40
HOOK_LOCKED_Y_MM = 25
HOOK_WIDTH_MM = 18
HOOK_STEM_DEPTH_MM = 12
HOOK_FOOT_DEPTH_MM = 27
HOOK_FOOT_THICKNESS_MM = 5
HOOK_OUTWARD_TRAVEL_MM = 12
HOOK_DOWNWARD_TRAVEL_MM = 3
HOOK_FLOOR_Z_MM = GRIP_UNDERSIDE_Z_MM - HOOK_FOOT_THICKNESS_MM
HOOK_HEIGHT_MM = PLATE_BOTTOM_Z_MM + PLATE_THICKNESS_MM - 1 - HOOK_FLOOR_Z_MM
GUIDE_CLEARANCE_MM = 1
GUIDE_WIDTH_MM = HOOK_WIDTH_MM + 2 * GUIDE_CLEARANCE_MM
GUIDE_LENGTH_MM = HOOK_STEM_DEPTH_MM + HOOK_OUTWARD_TRAVEL_MM + 2 * GUIDE_CLEARANCE_MM
GUIDE_Y_MM = HOOK_LOCKED_Y_MM + HOOK_OUTWARD_TRAVEL_MM / 2

# Simplified M6 hardware envelopes; no modeled threads or specified torque.
INSERT_DIAMETER_MM = 8.5
INSERT_BORE_MM = 6.2
INSERT_LENGTH_MM = 10
SCREW_DIAMETER_MM = 6
SCREW_LENGTH_MM = 12
KNOB_DIAMETER_MM = 30
KNOB_HEIGHT_MM = 10
WASHER_DIAMETER_MM = 32
WASHER_BORE_MM = 6.5
WASHER_THICKNESS_MM = 2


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
        return self._cut_hook_guides(plate)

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
        """Guide the rectangular stems and stop them turning with the screws."""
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


@component
class CT15SlidingHook:
    """Hook with a rectangular guide stem and a seat for a threaded insert."""

    def build(self):
        # Local +Y points away from the carrying grip.
        # The foot extends toward -Y and catches the underside of the grip.
        foot = Box(
            HOOK_WIDTH_MM, HOOK_FOOT_DEPTH_MM, HOOK_FOOT_THICKNESS_MM,
            anchor=Anchor.BOTTOM,
        ).move(y=(HOOK_STEM_DEPTH_MM - HOOK_FOOT_DEPTH_MM) / 2)
        stem = Box(
            HOOK_WIDTH_MM, HOOK_STEM_DEPTH_MM,
            HOOK_HEIGHT_MM - HOOK_FOOT_THICKNESS_MM, anchor=Anchor.BOTTOM,
        ).move(z=HOOK_FOOT_THICKNESS_MM)
        hook = foot + stem
        insert_seat = Cylinder(
            d=INSERT_DIAMETER_MM, h=INSERT_LENGTH_MM + 1,
            anchor=Anchor.BOTTOM,
        ).move(z=HOOK_HEIGHT_MM - INSERT_LENGTH_MM)
        return hook - insert_seat


@component
class CT15ThreadedInsert:
    """Nominal M6 insert envelope; thread detail is omitted."""

    def build(self):
        sleeve = Cylinder(d=INSERT_DIAMETER_MM, h=INSERT_LENGTH_MM,
                          anchor=Anchor.BOTTOM)
        bore = Cylinder(d=INSERT_BORE_MM, h=INSERT_LENGTH_MM + 2,
                        anchor=Anchor.BOTTOM).move(z=-1)
        return sleeve - bore


@component
class CT15HandScrew:
    """Hand knob and nominal screw shaft, joined as one hardware envelope."""

    def build(self):
        head = Cylinder(d=KNOB_DIAMETER_MM, h=KNOB_HEIGHT_MM,
                        anchor=Anchor.BOTTOM)
        shaft = Cylinder(d=SCREW_DIAMETER_MM, h=SCREW_LENGTH_MM,
                         anchor=Anchor.TOP)
        return head + shaft


@component
class CT15ClampWasher:
    """Wide washer bridging the rectangular guide opening."""

    def build(self):
        washer = Cylinder(d=WASHER_DIAMETER_MM, h=WASHER_THICKNESS_MM,
                          anchor=Anchor.BOTTOM)
        bore = Cylinder(d=WASHER_BORE_MM, h=WASHER_THICKNESS_MM + 2,
                        anchor=Anchor.BOTTOM).move(z=-1)
        return washer - bore


@assembly
class CT15HoseGarageMount:
    """Mount and the unchanged CT 15 housing, in a selected clamp position."""

    def __init__(self, position=ClampPosition.LOCKED):
        self.position = position

    def build(self):
        ct15.FestoolCT15()
        CT15MountingPlate.with_appearance("#3384B5")(
            name="Mounting plate",
        ).at(z=PLATE_BOTTOM_Z_MM)
        self._place_clamps()

    def _place_clamps(self):
        """Show the same hardware in the locked or outward release position."""
        travel = 0
        drop = 0
        if self.position == ClampPosition.RELEASED:
            travel = HOOK_OUTWARD_TRAVEL_MM
            drop = HOOK_DOWNWARD_TRAVEL_MM

        plate_top = PLATE_BOTTOM_Z_MM + PLATE_THICKNESS_MM
        hook_z = HOOK_FLOOR_Z_MM - drop
        for side, label in ((1, "Rear"), (-1, "Front")):
            x = ct15.HANDLE_X_MM - side * HOOK_X_OFFSET_MM
            y = side * (HOOK_LOCKED_Y_MM + travel)
            rotation = (0, 0, 0) if side == 1 else (0, 0, 180)

            CT15SlidingHook.with_appearance("#F3A536").instance(
                name=label + " sliding hook",
            ).at(x=x, y=y, z=hook_z, rotation=rotation)
            CT15ThreadedInsert.with_appearance("#C6A15B").instance(
                name=label + " insert",
            ).at(x=x, y=y, z=hook_z + HOOK_HEIGHT_MM - INSERT_LENGTH_MM)
            CT15ClampWasher.with_appearance("#BCC2C7").instance(
                name=label + " washer",
            ).at(x=x, y=y, z=plate_top)
            CT15HandScrew.with_appearance("#282C30").instance(
                name=label + " hand screw",
            ).at(x=x, y=y, z=plate_top + WASHER_THICKNESS_MM)
