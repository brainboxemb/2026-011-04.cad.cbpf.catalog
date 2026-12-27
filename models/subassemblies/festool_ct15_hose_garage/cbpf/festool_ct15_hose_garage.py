"""CT 15 hose garage mounting plate with two wide pivoting latches.

The latches sit near the ends of the carrying grip. Lift each lever
after withdrawing its locking pin. The centre of the plate is open.
All dimensions are trial values until the real vacuum is measured.
"""
from enum import Enum

from cbpf import *
import festool_ct15 as ct15


PLATE_LENGTH_MM = ct15.FRAME_WIDTH_MM + 10
PLATE_DEPTH_MM = 250
PLATE_THICKNESS_MM = 8
PLATE_RADIUS_MM = 15
GRIP_TOP_Z_MM = ct15.LID_CLOSED_Z_MM + ct15.PANEL_TOP_MM + ct15.SURROUND_HEIGHT_MM
GRIP_UNDERSIDE_Z_MM = ct15.LID_CLOSED_Z_MM + ct15.GRIP_BOTTOM_MM
PLATE_BOTTOM_Z_MM = GRIP_TOP_Z_MM + 1.1
PLATE_TOP_Z_MM = PLATE_BOTTOM_Z_MM + PLATE_THICKNESS_MM
PAD_HEIGHT_MM = PLATE_BOTTOM_Z_MM - ct15.FRAME_HEIGHT_MM
PAD_WIDTH_MM = 24
PAD_LENGTH_MM = 60
PAD_X_MM = 190
PAD_Y_MM = 75
SIDE_CLEARANCE_MM = 1
LIP_THICKNESS_MM = 4
LIP_DROP_MM = 20
LIP_X_MM = ct15.FRAME_WIDTH_MM / 2 + SIDE_CLEARANCE_MM + LIP_THICKNESS_MM / 2
CORD_CHANNEL_RADIUS_MM = 5

# Keep the mechanisms at the grip ends, leaving the middle unobstructed.
REAR_LATCH_X_MM = -105
FRONT_LATCH_X_MM = 0
LATCH_Y_MM = 25
JAW_WIDTH_MM = 36
STEM_HALF_DEPTH_MM = 6
JAW_REACH_MM = 21
JAW_FOOT_THICKNESS_MM = 8
SHOULDER_CLEARANCE_MM = 0.5
PIVOT_HEIGHT_MM = 8
PIVOT_Z_MM = PLATE_TOP_Z_MM + PIVOT_HEIGHT_MM
SHOULDER_Z_MM = GRIP_UNDERSIDE_Z_MM - SHOULDER_CLEARANCE_MM - PIVOT_Z_MM
FOOT_BOTTOM_Z_MM = SHOULDER_Z_MM - JAW_FOOT_THICKNESS_MM
RELEASE_ANGLE_DEG = 40
LEVER_LENGTH_MM = 36

# Two fixed bearing cheeks support each pivot on both sides.
CHEEK_THICKNESS_MM = 8
CHEEK_GAP_MM = JAW_WIDTH_MM + 1
CHEEK_X_MM = (CHEEK_GAP_MM + CHEEK_THICKNESS_MM) / 2
CHEEK_DEPTH_MM = 32
CHEEK_HEIGHT_MM = 16
CHEEK_Y_MM = 8
PIVOT_DIAMETER_MM = 8
PIVOT_BORE_MM = 8.2
LOCK_OFFSET_MM = 16
LOCK_DIAMETER_MM = 6
LOCK_BORE_MM = 6.2
LOCK_PIN_LENGTH_MM = 14
LOCK_PIN_TRAVEL_MM = 7
GUIDE_DEPTH_MM = 30
GUIDE_Y_MM = 8


class ClampPosition(Enum):
    LOCKED = "locked"
    RELEASED = "released"


@component
class CT15MountingPlate:
    """Open plate with side lips and two pairs of integral bearing cheeks."""

    def build(self):
        plate = RoundedRectangle2D(
            PLATE_LENGTH_MM, PLATE_DEPTH_MM, radius=PLATE_RADIUS_MM,
        ).extrude(PLATE_THICKNESS_MM)
        plate = self._add_side_supports(plate)
        plate = self._cut_windows(plate)
        plate = self._cut_cord_channels(plate)
        return self._add_latch_bearings(plate)

    def _add_side_supports(self, plate):
        """Seat the plate on the frame and locate it over the side edges."""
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
        """Open the centre between latches and the two outer fields."""
        for width, depth, radius, x in (
            (36, 174, 12, -158),
            (48, 150, 10, -52.5),
            (65, 174, 12, 145),
        ):
            opening = RoundedRectangle2D(width, depth, radius=radius).extrude(
                PLATE_THICKNESS_MM + 2,
            ).move(x=x, z=-1)
            plate = plate - opening
        return plate

    def _cut_cord_channels(self, plate):
        """Guide the original cord above the plate."""
        for side in (-1, 1):
            channel = Cylinder(
                r=CORD_CHANNEL_RADIUS_MM, h=PLATE_DEPTH_MM + 2, axis=Axis.Y,
            ).move(
                x=ct15.CORD_CENTER_X_MM + side * ct15.CORD_SPACING_MM / 2,
                z=PLATE_THICKNESS_MM,
            )
            plate = plate - channel
        return plate

    def _add_latch_bearings(self, plate):
        """Cut the swing openings and support each axle at both ends."""
        for x, side in ((REAR_LATCH_X_MM, 1), (FRONT_LATCH_X_MM, -1)):
            opening = Box(
                CHEEK_GAP_MM, GUIDE_DEPTH_MM, PLATE_THICKNESS_MM + 2,
                anchor=Anchor.BOTTOM,
            ).move(x=x, y=side * (LATCH_Y_MM + GUIDE_Y_MM), z=-1)
            plate = plate - opening
            for edge in (-1, 1):
                cheek_x = x + edge * CHEEK_X_MM
                cheek = Box(
                    CHEEK_THICKNESS_MM, CHEEK_DEPTH_MM, CHEEK_HEIGHT_MM,
                    anchor=Anchor.BOTTOM,
                ).move(
                    x=cheek_x, y=side * (LATCH_Y_MM + CHEEK_Y_MM),
                    z=PLATE_THICKNESS_MM,
                )
                plate = plate + cheek
                for diameter, offset in (
                    (PIVOT_BORE_MM, 0), (LOCK_BORE_MM, LOCK_OFFSET_MM),
                ):
                    bore = Cylinder(
                        d=diameter, h=CHEEK_THICKNESS_MM + 2, axis=Axis.X,
                    ).move(
                        x=cheek_x, y=side * (LATCH_Y_MM + offset),
                        z=PLATE_THICKNESS_MM + PIVOT_HEIGHT_MM,
                    )
                    plate = plate - bore
        return plate


@component
class CT15RotaryJaw:
    """Wide hook and lifting lever with separate pivot and lock bores."""

    def build(self):
        # Local YZ section, pivot at (0, 0); +Y is away from the grip.
        # The lower toe extends under the grip, and the upper lever
        # extends outward. Raising the lever swings the toe out and down.
        section = Polygon2D([
            (-JAW_REACH_MM, FOOT_BOTTOM_Z_MM),
            (STEM_HALF_DEPTH_MM, FOOT_BOTTOM_Z_MM),
            (STEM_HALF_DEPTH_MM, -8),
            (14, -8),
            (LEVER_LENGTH_MM, -4),
            (LEVER_LENGTH_MM, 4),
            (14, 8),
            (-8, 8),
            (-8, -8),
            (-STEM_HALF_DEPTH_MM, -8),
            (-STEM_HALF_DEPTH_MM, SHOULDER_Z_MM),
            (-JAW_REACH_MM, SHOULDER_Z_MM),
        ])
        jaw = section.extrude((-JAW_WIDTH_MM / 2, JAW_WIDTH_MM / 2)).rotate(
            x=90, z=90,
        )
        for diameter, offset in (
            (PIVOT_BORE_MM, 0), (LOCK_BORE_MM, LOCK_OFFSET_MM),
        ):
            bore = Cylinder(
                d=diameter, h=JAW_WIDTH_MM + 2, axis=Axis.X,
            ).move(y=offset)
            jaw = jaw - bore
        return jaw


@component
class CT15PivotPin:
    """Axle envelope with end heads; final removable retainer not selected."""

    def build(self):
        span = CHEEK_GAP_MM + 2 * CHEEK_THICKNESS_MM
        pin = Cylinder(d=PIVOT_DIAMETER_MM, h=span, axis=Axis.X)
        for side in (-1, 1):
            head = Cylinder(d=12, h=3, axis=Axis.X).move(
                x=side * (span / 2 + 1.5),
            )
            pin = pin + head
        return pin


@component
class CT15LockPin:
    """Short transverse pull pin; the final captive retainer is not modeled."""

    def build(self):
        pin = Cylinder(d=LOCK_DIAMETER_MM, h=LOCK_PIN_LENGTH_MM, axis=Axis.X)
        knob = Cylinder(d=12, h=5, axis=Axis.X).move(
            x=LOCK_PIN_LENGTH_MM / 2 + 2.5,
        )
        return pin + knob


@assembly
class CT15HoseGarageMount:
    """Mount and unchanged vacuum with both levers down or raised."""

    def __init__(self, position=ClampPosition.LOCKED):
        self.position = position

    def build(self):
        ct15.FestoolCT15()
        CT15MountingPlate.with_appearance("#3384B5")(
            name="Mounting plate",
        ).at(z=PLATE_BOTTOM_Z_MM)
        self._place_latches()

    def _place_latches(self):
        """Rotate the jaws about their fixed pins and withdraw the lock pins."""
        angle = 0
        withdrawal = 0
        if self.position == ClampPosition.RELEASED:
            angle = RELEASE_ANGLE_DEG
            withdrawal = LOCK_PIN_TRAVEL_MM

        for x, side, label in (
            (REAR_LATCH_X_MM, 1, "Rear"),
            (FRONT_LATCH_X_MM, -1, "Front"),
        ):
            azimuth = 0 if side == 1 else 180
            CT15RotaryJaw.with_appearance("#F3A536").instance(
                name=label + " rotating jaw",
            ).at(x=x, y=side * LATCH_Y_MM, z=PIVOT_Z_MM,
                 rotation=(angle, 0, azimuth))
            CT15PivotPin.with_appearance("#B9BFC4").instance(
                name=label + " pivot",
            ).at(x=x, y=side * LATCH_Y_MM, z=PIVOT_Z_MM)
            # Pull the pin toward the middle of the plate, away from the cord.
            pin_x = x + side * (
                CHEEK_GAP_MM / 2 + CHEEK_THICKNESS_MM
                - LOCK_PIN_LENGTH_MM / 2 + withdrawal
            )
            CT15LockPin.with_appearance("#65CB25").instance(
                name=label + " locking pin",
            ).at(x=pin_x, y=side * (LATCH_Y_MM + LOCK_OFFSET_MM),
                 z=PIVOT_Z_MM, rotation=(0, 0, azimuth))
