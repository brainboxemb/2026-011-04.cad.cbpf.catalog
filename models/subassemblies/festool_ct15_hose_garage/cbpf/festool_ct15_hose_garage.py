"""Low-profile CT 15 rotary dog with separate recessed rotary interlock.

The dog turns under the outer handle rim. A second rotary paddle enters
a notch in its actuator. Neither mechanism touches the central grip.
All dimensions are trial estimates, not measurements of the vacuum.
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

# Local +Y points outward, toward the edge of the handle opening.
# Offset the stations so the original green lid latch and cord remain clear.
REAR_X_MM = -6
FRONT_X_MM = -108
STATION_Y_MM = 41
ARM_WIDTH_MM = 64
ARM_END_Y_MM = 21
ARM_START_Y_MM = OPEN_DEPTH_MM / 2
ARM_LENGTH_MM = ARM_START_Y_MM - ARM_END_Y_MM
POCKET_WIDTH_MM = 49
POCKET_DEPTH_MM = 46
POCKET_X_MM = 6.5
POCKET_Y_MM = 6
POCKET_FLOOR_MM = 4
CONTROL_THICKNESS_MM = FRAME_THICKNESS_MM - POCKET_FLOOR_MM
CONTROL_Z_MM = FRAME_BOTTOM_Z_MM + POCKET_FLOOR_MM

DOG_WIDTH_MM = 14
DOG_LENGTH_MM = 32
DOG_RADIUS_MM = 5
DOG_OFFSET_MM = 10
DOG_THICKNESS_MM = 6
DOG_BOTTOM_Z_MM = 20.5
DOG_SHAFT_DIAMETER_MM = 8
DOG_BORE_MM = 8.4
DOG_KEY_MM = 6
DOG_KEY_CLEARANCE_MM = 6.2
DOG_SHAFT_HEIGHT_MM = CONTROL_Z_MM - DOG_BOTTOM_Z_MM - DOG_THICKNESS_MM

LOCK_X_MM = 12
LOCK_Y_MM = 20
LOCK_SHAFT_DIAMETER_MM = 5
LOCK_BORE_MM = 5.4
DETENT_X_MM = 5
DETENT_Y_MM = 1
DETENT_BORE_MM = 2.5
DETENT_SEAT_DIAMETER_MM = 2.8
DETENT_SEAT_DEPTH_MM = 0.8

# In the closed position the notch is open toward +Y and +X.
# The separate lock tongue enters that notch; it leaves via +X when opened.
ACTUATOR_PROFILE = [
    (-15, -3),
    (-13, -5),
    (-5, -5),
    (-5, -11),
    (-3, -13),
    (3, -13),
    (5, -11),
    (5, -5),
    (13, -5),
    (15, -3),
    (15, 1.5),
    (8.5, 1.5),
    (8.5, 5),
    (-13, 5),
    (-15, 3),
]
LOCK_PROFILE = [
    (-3, -17.3),
    (-2.5, -17.8),
    (2.5, -17.8),
    (3, -17.3),
    (3, -2),
    (7, 0),
    (7, 3),
    (5, 5),
    (-5, 5),
    (-7, 3),
    (-7, 0),
    (-3, -2),
]


class ClampPosition(Enum):
    LOCKED = "locked"
    UNLOCKED = "unlocked"
    RELEASED = "released"


@component
class CT15MountingPlate:
    """Open perimeter frame with two recessed rotary latch stations."""

    def build(self):
        outer = RoundedRectangle2D(
            FRAME_WIDTH_MM, FRAME_DEPTH_MM, radius=FRAME_RADIUS_MM,
        ).extrude(FRAME_THICKNESS_MM)
        opening = RoundedRectangle2D(
            OPEN_WIDTH_MM, OPEN_DEPTH_MM, radius=OPEN_RADIUS_MM,
        ).extrude(FRAME_THICKNESS_MM + 2).move(z=-1)
        frame = self._add_side_supports(outer - opening)
        for x, side in ((REAR_X_MM, 1), (FRONT_X_MM, -1)):
            frame = self._add_station(frame, x, side)
        return self._cut_cord_channels(frame)

    def _add_side_supports(self, frame):
        """Locate the mount on the original housing and overlap the sides."""
        for side in (-1, 1):
            for end in (-1, 1):
                pad = Box(
                    PAD_WIDTH_MM, PAD_LENGTH_MM, PAD_HEIGHT_MM,
                    anchor=Anchor.TOP,
                ).move(x=side * PAD_X_MM, y=end * PAD_Y_MM)
                lip = Box(
                    LIP_THICKNESS_MM, PAD_LENGTH_MM, LIP_DROP_MM,
                    anchor=Anchor.TOP,
                ).move(x=side * LIP_X_MM, y=end * PAD_Y_MM)
                frame = frame + pad + lip
        return frame

    def _add_station(self, frame, x, side):
        """Support both shafts in a pocket, without a raised hinge."""
        arm = Box(
            ARM_WIDTH_MM, ARM_LENGTH_MM, FRAME_THICKNESS_MM,
            anchor=Anchor.BOTTOM,
        ).move(x=x, y=side * (ARM_START_Y_MM + ARM_END_Y_MM) / 2)
        frame = frame + arm
        pocket = Box(
            POCKET_WIDTH_MM, POCKET_DEPTH_MM, CONTROL_THICKNESS_MM + 1,
            anchor=Anchor.BOTTOM,
        ).move(
            x=x + side * POCKET_X_MM,
            y=side * (STATION_Y_MM + POCKET_Y_MM), z=POCKET_FLOOR_MM,
        )
        frame = frame - pocket
        # The stop prevents the dog actuator rotating in the wrong direction.
        stop = Box(7, 4.5, CONTROL_THICKNESS_MM, anchor=Anchor.BOTTOM).move(
            x=x - side * 13.5, y=side * (STATION_Y_MM + 7.75),
            z=POCKET_FLOOR_MM,
        )
        frame = frame + stop
        for dx, dy, diameter in (
            (0, 0, DOG_BORE_MM), (LOCK_X_MM, LOCK_Y_MM, LOCK_BORE_MM),
        ):
            bore = Cylinder(
                d=diameter, h=POCKET_FLOOR_MM + 2, anchor=Anchor.BOTTOM,
            ).move(x=x + side * dx, y=side * (STATION_Y_MM + dy), z=-1)
            frame = frame - bore
        # Recesses for a future spring plunger, at the two lock positions.
        for dx, dy in (
            (DETENT_X_MM, DETENT_Y_MM), (-DETENT_Y_MM, DETENT_X_MM),
        ):
            seat = Cylinder(
                d=DETENT_SEAT_DIAMETER_MM, h=DETENT_SEAT_DEPTH_MM + 1,
                anchor=Anchor.BOTTOM,
            ).move(
                x=x + side * (LOCK_X_MM + dx),
                y=side * (STATION_Y_MM + LOCK_Y_MM + dy),
                z=POCKET_FLOOR_MM - DETENT_SEAT_DEPTH_MM,
            )
            frame = frame - seat
        return frame

    def _cut_cord_channels(self, frame):
        """Keep both original elastic paths free across the perimeter rails."""
        for side in (-1, 1):
            groove = Cylinder(
                r=CORD_CHANNEL_RADIUS_MM, h=FRAME_DEPTH_MM + 2, axis=Axis.Y,
            ).move(
                x=ct15.CORD_CENTER_X_MM + side * ct15.CORD_SPACING_MM / 2,
                z=FRAME_THICKNESS_MM,
            )
            frame = frame - groove
        return frame


@component
class CT15RotaryDog:
    """Lower retaining tongue with round shaft and square actuator key."""

    def build(self):
        dog = RoundedRectangle2D(
            DOG_WIDTH_MM, DOG_LENGTH_MM, radius=DOG_RADIUS_MM,
        ).extrude(DOG_THICKNESS_MM).move(y=DOG_OFFSET_MM)
        shaft = Cylinder(
            d=DOG_SHAFT_DIAMETER_MM, h=DOG_SHAFT_HEIGHT_MM,
            anchor=Anchor.BOTTOM,
        ).move(z=DOG_THICKNESS_MM)
        key = Box(
            DOG_KEY_MM, DOG_KEY_MM, CONTROL_THICKNESS_MM,
            anchor=Anchor.BOTTOM,
        ).move(z=DOG_THICKNESS_MM + DOG_SHAFT_HEIGHT_MM)
        return dog + shaft + key


@component
class CT15DogActuator:
    """Flat keyed control with a notch for the separate lock tongue."""

    def build(self):
        paddle = Polygon2D(ACTUATOR_PROFILE).extrude(CONTROL_THICKNESS_MM)
        keyway = Box(
            DOG_KEY_CLEARANCE_MM, DOG_KEY_CLEARANCE_MM,
            CONTROL_THICKNESS_MM + 2, anchor=Anchor.BOTTOM,
        ).move(z=-1)
        return paddle - keyway


@component
class CT15RotaryInterlock:
    """Separate flat paddle that turns into the dog actuator notch."""

    def build(self):
        paddle = Polygon2D(LOCK_PROFILE).extrude(CONTROL_THICKNESS_MM)
        shaft = Cylinder(
            d=LOCK_SHAFT_DIAMETER_MM, h=POCKET_FLOOR_MM,
            anchor=Anchor.TOP,
        )
        plunger_bore = Cylinder(
            d=DETENT_BORE_MM, h=CONTROL_THICKNESS_MM + 2,
            anchor=Anchor.BOTTOM,
        ).move(x=DETENT_X_MM, y=DETENT_Y_MM, z=-1)
        return (paddle + shaft) - plunger_bore


@assembly
class CT15HoseGarageMount:
    """Open frame with independent dog and interlock rotations."""

    def __init__(self, position=ClampPosition.LOCKED, show_vacuum=True):
        self.position = position
        self.show_vacuum = show_vacuum

    def build(self):
        if self.show_vacuum:
            ct15.FestoolCT15()
        CT15MountingPlate.with_appearance("#3384B5")(
            name="Open mounting frame",
        ).at(z=FRAME_BOTTOM_Z_MM)
        dog_angle = 90 if self.position == ClampPosition.RELEASED else 0
        lock_angle = 0 if self.position == ClampPosition.LOCKED else 90
        for x, side, label in (
            (REAR_X_MM, 1, "Rear outer rim"),
            (FRONT_X_MM, -1, "Front outer rim"),
        ):
            azimuth = 0 if side == 1 else 180
            CT15RotaryDog.with_appearance("#F3A536").instance(
                name=label + " lower dog",
            ).at(x=x, y=side * STATION_Y_MM, z=DOG_BOTTOM_Z_MM,
                 rotation=(0, 0, azimuth + dog_angle))
            CT15DogActuator.with_appearance("#F3A536").instance(
                name=label + " dog actuator",
            ).at(x=x, y=side * STATION_Y_MM, z=CONTROL_Z_MM,
                 rotation=(0, 0, azimuth + dog_angle))
            CT15RotaryInterlock.with_appearance("#65CB25").instance(
                name=label + " rotary interlock",
            ).at(x=x + side * LOCK_X_MM,
                 y=side * (STATION_Y_MM + LOCK_Y_MM), z=CONTROL_Z_MM,
                 rotation=(0, 0, azimuth + lock_angle))
