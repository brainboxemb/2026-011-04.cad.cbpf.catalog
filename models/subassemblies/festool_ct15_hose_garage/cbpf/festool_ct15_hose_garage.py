"""Open CT 15 mounting frame with latches at the outer handle rim.

The central carrying grip is not a contact surface. Each jaw enters only
at the outer edge of one finger opening and reaches outward under the lid.
Dimensions are estimates until the actual housing is measured.
"""
from enum import Enum

from cbpf import *
import festool_ct15 as ct15


FRAME_WIDTH_MM = ct15.FRAME_WIDTH_MM + 10
FRAME_DEPTH_MM = 290
FRAME_RADIUS_MM = 15
FRAME_THICKNESS_MM = 8
OPEN_WIDTH_MM = 365
OPEN_DEPTH_MM = 250
OPEN_RADIUS_MM = 12
FRAME_BOTTOM_Z_MM = 40
FRAME_TOP_Z_MM = FRAME_BOTTOM_Z_MM + FRAME_THICKNESS_MM
PAD_HEIGHT_MM = FRAME_BOTTOM_Z_MM - ct15.FRAME_HEIGHT_MM
PAD_WIDTH_MM = 24
PAD_LENGTH_MM = 60
PAD_X_MM = 190
PAD_Y_MM = 75
SIDE_CLEARANCE_MM = 1
LIP_THICKNESS_MM = 4
LIP_DROP_MM = 20
LIP_X_MM = ct15.FRAME_WIDTH_MM / 2 + SIDE_CLEARANCE_MM + LIP_THICKNESS_MM / 2
CORD_CHANNEL_RADIUS_MM = 5

# The arms approach the outside of the handle from the perimeter rails.
# Their staggered X positions avoid the original green lid latch and cord.
REAR_LATCH_X_MM = ct15.HANDLE_X_MM - 52
FRONT_LATCH_X_MM = ct15.HANDLE_X_MM + 49
ARM_WIDTH_MM = 48
ARM_END_Y_MM = 61
ARM_START_Y_MM = OPEN_DEPTH_MM / 2
ARM_LENGTH_MM = ARM_START_Y_MM - ARM_END_Y_MM
PIVOT_Y_MM = 66
PIVOT_HEIGHT_MM = 8
PIVOT_Z_MM = FRAME_TOP_Z_MM + PIVOT_HEIGHT_MM

JAW_WIDTH_MM = 30
CHEEK_GAP_MM = JAW_WIDTH_MM + 1
CHEEK_THICKNESS_MM = 8
CHEEK_X_MM = (CHEEK_GAP_MM + CHEEK_THICKNESS_MM) / 2
CHEEK_DEPTH_MM = 24
CHEEK_HEIGHT_MM = 16
PIVOT_DIAMETER_MM = 8
PIVOT_BORE_MM = 8.2
RELEASE_ANGLE_DEG = 35

# Relative to the pivot: the stem is inside the outer edge of the opening,
# and the toe points outward beneath the rim, away from the central grip.
# The stop at (-4, -8) rests on the top of the arm when the lever is closed.
JAW_SECTION = [
    (-25, -37), (-1, -37), (-1, -29), (-15, -29),
    (-15, -8), (-4, -8), (5, -5), (7, 0), (5, 5),
    (0, 7), (-28, 9), (-31, 5), (-31, -2), (-25, -8),
]


class ClampPosition(Enum):
    LOCKED = "locked"
    RELEASED = "released"


@component
class CT15MountingPlate:
    """Perimeter frame, side lips and two local outer-rim latch arms."""

    def build(self):
        outer = RoundedRectangle2D(
            FRAME_WIDTH_MM, FRAME_DEPTH_MM, radius=FRAME_RADIUS_MM,
        ).extrude(FRAME_THICKNESS_MM)
        opening = RoundedRectangle2D(
            OPEN_WIDTH_MM, OPEN_DEPTH_MM, radius=OPEN_RADIUS_MM,
        ).extrude(FRAME_THICKNESS_MM + 2).move(z=-1)
        frame = outer - opening
        frame = self._add_side_supports(frame)
        frame = self._add_latch_arms(frame)
        return self._cut_cord_channels(frame)

    def _add_side_supports(self, frame):
        """Locate the mount on the original outer housing."""
        for side in (-1, 1):
            for end in (-1, 1):
                pad = Box(
                    PAD_WIDTH_MM, PAD_LENGTH_MM, PAD_HEIGHT_MM,
                    anchor=Anchor.TOP,
                ).move(x=side * PAD_X_MM, y=end * PAD_Y_MM)
                frame = frame + pad
                lip = Box(
                    LIP_THICKNESS_MM, PAD_LENGTH_MM, LIP_DROP_MM,
                    anchor=Anchor.TOP,
                ).move(x=side * LIP_X_MM, y=end * PAD_Y_MM)
                frame = frame + lip
        return frame

    def _add_latch_arms(self, frame):
        """Support each axle from a perimeter rail, outside the grip."""
        for x, side in ((REAR_LATCH_X_MM, 1), (FRONT_LATCH_X_MM, -1)):
            arm = Box(
                ARM_WIDTH_MM, ARM_LENGTH_MM, FRAME_THICKNESS_MM,
                anchor=Anchor.BOTTOM,
            ).move(
                x=x, y=side * (ARM_START_Y_MM + ARM_END_Y_MM) / 2,
            )
            frame = frame + arm
            for edge in (-1, 1):
                cheek_x = x + edge * CHEEK_X_MM
                cheek = Box(
                    CHEEK_THICKNESS_MM, CHEEK_DEPTH_MM, CHEEK_HEIGHT_MM,
                    anchor=Anchor.BOTTOM,
                ).move(
                    x=cheek_x, y=side * PIVOT_Y_MM, z=FRAME_THICKNESS_MM,
                )
                frame = frame + cheek
                bore = Cylinder(
                    d=PIVOT_BORE_MM, h=CHEEK_THICKNESS_MM + 2,
                    axis=Axis.X,
                ).move(
                    x=cheek_x, y=side * PIVOT_Y_MM,
                    z=FRAME_THICKNESS_MM + PIVOT_HEIGHT_MM,
                )
                frame = frame - bore
        return frame

    def _cut_cord_channels(self, frame):
        """Keep the original two elastic paths open across the rails."""
        for side in (-1, 1):
            groove = Cylinder(
                r=CORD_CHANNEL_RADIUS_MM, h=FRAME_DEPTH_MM + 2,
                axis=Axis.Y,
            ).move(
                x=ct15.CORD_CENTER_X_MM + side * ct15.CORD_SPACING_MM / 2,
                z=FRAME_THICKNESS_MM,
            )
            frame = frame - groove
        return frame


@component
class CT15RotaryJaw:
    """Wide lifting lever with an outward-facing retaining toe."""

    def build(self):
        section = Polygon2D(JAW_SECTION)
        jaw = section.extrude((-JAW_WIDTH_MM / 2, JAW_WIDTH_MM / 2)).rotate(
            x=90, z=90,
        )
        bore = Cylinder(d=PIVOT_BORE_MM, h=JAW_WIDTH_MM + 2, axis=Axis.X)
        return jaw - bore


@component
class CT15PivotPin:
    """Metal axle envelope; final axle retention is not yet specified."""

    def build(self):
        span = CHEEK_GAP_MM + 2 * CHEEK_THICKNESS_MM
        pin = Cylinder(d=PIVOT_DIAMETER_MM, h=span, axis=Axis.X)
        for side in (-1, 1):
            head = Cylinder(d=12, h=3, axis=Axis.X).move(
                x=side * (span / 2 + 1.5),
            )
            pin = pin + head
        return pin


@assembly
class CT15HoseGarageMount:
    """Open frame on the unchanged CT 15, with two outer-rim levers."""

    def __init__(self, position=ClampPosition.LOCKED):
        self.position = position

    def build(self):
        ct15.FestoolCT15()
        CT15MountingPlate.with_appearance("#3384B5")(
            name="Open mounting frame",
        ).at(z=FRAME_BOTTOM_Z_MM)
        angle = 0
        if self.position == ClampPosition.RELEASED:
            angle = -RELEASE_ANGLE_DEG
        for x, side, label in (
            (REAR_LATCH_X_MM, 1, "Rear outer rim"),
            (FRONT_LATCH_X_MM, -1, "Front outer rim"),
        ):
            azimuth = 0 if side == 1 else 180
            CT15RotaryJaw.with_appearance("#F3A536").instance(
                name=label + " jaw",
            ).at(x=x, y=side * PIVOT_Y_MM, z=PIVOT_Z_MM,
                 rotation=(angle, 0, azimuth))
            CT15PivotPin.with_appearance("#B9BFC4").instance(
                name=label + " axle",
            ).at(x=x, y=side * PIVOT_Y_MM, z=PIVOT_Z_MM)
