"""One low-profile rotary latch, shown against a simplified CT 15 rim.

The grey parts represent a short section of the original handle. The blue
carrier drops into the opening from the outside edge. The orange knob
rotates the wide lower dog; the green T-shaped paddle locks the knob.
The sample is not a measured model or a load-rated accessory.
"""
from enum import Enum

from cbpf import *
import festool_ct15 as ct15


# Local Y=0 is the inner edge of the outer rim; +Y is outwards.
# Local Z=0 is the underside of the lid.
RIM_TOP = ct15.PANEL_TOP_MM + ct15.SURROUND_HEIGHT_MM
RIM_WIDTH = (ct15.SURROUND_OUTER_DEPTH_MM - ct15.OPENING_DEPTH_MM) / 2
GRIP_Y = -ct15.OPENING_DEPTH_MM / 2
SAMPLE_WIDTH = 100
AXIS_Y = -19.5
LOCK_X = 32
FLOOR_TOP = RIM_TOP - 4
FLOOR_BOTTOM = FLOOR_TOP - 5
DOG_Z = -7
DOG_THICKNESS = 6
SHAFT_HEIGHT = FLOOR_TOP - DOG_Z - DOG_THICKNESS
KEY_HEIGHT = 1.5
KNOB_THICKNESS = 4

# The notch follows the path of the green tongue as it rotates out.
# The opening is intentionally asymmetric because the lock opens one way.
KNOB_NOTCH = [
    (8.521, 2.927), (8.627, 3.644), (8.821, 3.858),
    (10, 4.4), (17, 4.4), (17, -18.303), (16.994, -18.299),
    (15.28, -16.747), (13.701, -15.006), (12.324, -13.148),
    (11.134, -11.164), (10.144, -9.074), (9.352, -6.861),
    (8.79, -4.616), (8.452, -2.306), (8.341, -0.005),
]

# Broad paddle and short locking tongue, not a miniature slide switch.
LOCK_PROFILE = [
    (-23, -3.5), (-22, -4), (-6, -4), (-5, -10),
    (-1, -13), (9, -13), (13, -9), (13, 9),
    (9, 13), (-1, 13), (-5, 10), (-6, 4),
    (-22, 4), (-23, 3.5),
]


class ClampPosition(Enum):
    LOCKED = "locked"
    UNLOCKED = "unlocked"
    RELEASED = "released"


@component
class HandleRimSample:
    """Short section of the outer handle rim and adjoining lid."""

    def build(self):
        rim = Box(SAMPLE_WIDTH, RIM_WIDTH, RIM_TOP,
                  anchor=Anchor.BOTTOM).move(y=RIM_WIDTH / 2)
        lid = Box(SAMPLE_WIDTH, 15, ct15.PANEL_TOP_MM,
                  anchor=Anchor.BOTTOM).move(y=RIM_WIDTH + 7.5)
        return rim + lid


@component
class GripSample:
    """Separate middle grip sample to show the space left free."""

    def build(self):
        return Box(SAMPLE_WIDTH, ct15.GRIP_DEPTH_MM, ct15.GRIP_HEIGHT_MM,
                   anchor=Anchor.BOTTOM)


@component
class LatchCarrier:
    """Stepped support with two low pivot seats inside the finger opening."""

    def build(self):
        # The lower ledge supports both controls below the rim top.
        ledge = Box(68, 26.5, 5, anchor=Anchor.BOTTOM).move(
            x=14, y=-13.75, z=FLOOR_BOTTOM,
        )
        # The thin wall connects the ledge to the mounting flange.
        wall = Box(68, 2, 4, anchor=Anchor.BOTTOM).move(
            x=14, y=-1.5, z=FLOOR_TOP,
        )
        flange = Box(68, 16.5, 4, anchor=Anchor.BOTTOM).move(
            x=14, y=5.75, z=RIM_TOP,
        )
        carrier = ledge + wall + flange
        for x, diameter in ((0, 10.4), (LOCK_X, 4)):
            bore = Cylinder(d=diameter, h=7, anchor=Anchor.BOTTOM).move(
                x=x, y=AXIS_Y, z=FLOOR_BOTTOM - 1,
            )
            carrier = carrier - bore
        return carrier


@component
class LowerRotaryDog:
    """Rounded retaining tongue, with shaft and keyed knob connection."""

    def build(self):
        # The tongue reaches outward under the rim in the closed position.
        tongue = RoundedRectangle2D(18, 40, radius=5).extrude(
            DOG_THICKNESS,
        ).move(y=11)
        shaft = Cylinder(d=10, h=SHAFT_HEIGHT, anchor=Anchor.BOTTOM).move(
            z=DOG_THICKNESS,
        )
        key = Box(7, 7, KEY_HEIGHT, anchor=Anchor.BOTTOM).move(
            z=DOG_THICKNESS + SHAFT_HEIGHT,
        )
        # Blind pilot for the axial knob fastener. Threads are not modeled.
        top = DOG_THICKNESS + SHAFT_HEIGHT + KEY_HEIGHT
        pilot = Cylinder(d=3.3, h=7, anchor=Anchor.BOTTOM).move(z=top - 6)
        return (tongue + shaft + key) - pilot


@component
class DogControl:
    """Broad round knob, keyed to the lower retaining dog."""

    def build(self):
        knob = Cylinder(d=30, h=KNOB_THICKNESS, anchor=Anchor.BOTTOM)
        notch = Polygon2D(KNOB_NOTCH).extrude(6).move(z=-1)
        keyway = Box(7.2, 7.2, 2.5, anchor=Anchor.BOTTOM).move(z=-1)
        through = Cylinder(d=4.2, h=6, anchor=Anchor.BOTTOM).move(z=-1)
        head_seat = Cylinder(d=8, h=2.5, anchor=Anchor.BOTTOM).move(z=2.5)
        return ((knob - notch) - keyway) - through - head_seat


@component
class RotaryTLock:
    """Wide green paddle with a tongue that blocks the orange knob."""

    def build(self):
        lock = Polygon2D(LOCK_PROFILE).extrude(KNOB_THICKNESS)
        shoulder_bore = Cylinder(d=5.2, h=6, anchor=Anchor.BOTTOM).move(z=-1)
        head_seat = Cylinder(d=9, h=2.8, anchor=Anchor.BOTTOM).move(z=2.2)
        return (lock - shoulder_bore) - head_seat


@component
class DogFastener:
    """Axial screw envelope; recessed head and unthreaded core only."""

    def build(self):
        shaft = Cylinder(d=3.3, h=7, anchor=Anchor.BOTTOM)
        head = Cylinder(d=7.5, h=1.3, anchor=Anchor.BOTTOM).move(z=7)
        return shaft + head


@component
class LockFastener:
    """Shoulder screw envelope, allowing the green paddle to rotate."""

    def build(self):
        shaft = Cylinder(d=4, h=5, anchor=Anchor.BOTTOM)
        shoulder = Cylinder(d=5, h=2.2, anchor=Anchor.BOTTOM).move(z=5)
        head = Cylinder(d=8.6, h=1.6, anchor=Anchor.BOTTOM).move(z=7.2)
        return shaft + shoulder + head


@assembly
class CT15LatchStudy:
    """One latch and a small handle section, in three operating positions."""

    def __init__(self, position=ClampPosition.LOCKED, exploded=False):
        self.position = position
        self.exploded = exploded

    def build(self):
        HandleRimSample.with_appearance("#4C5053")(
            name="Outer handle rim",
        ).at(x=15)
        GripSample.with_appearance("#4C5053")(
            name="Central grip - not clamped",
        ).at(x=15, y=GRIP_Y, z=ct15.GRIP_BOTTOM_MM)
        LatchCarrier.with_appearance("#3384B5")(name="Recessed carrier")
        dog_angle = 90 if self.position == ClampPosition.RELEASED else 0
        lock_angle = 0 if self.position == ClampPosition.LOCKED else 90
        # The exploded view separates the parts vertically, without changing
        # their horizontal alignment or confusing the opening sequence.
        dog_drop = 20 if self.exploded else 0
        control_lift = 12 if self.exploded else 0
        screw_lift = 24 if self.exploded else 0
        LowerRotaryDog.with_appearance("#F3A536")(
            name="Lower rotating tongue",
        ).at(y=AXIS_Y, z=DOG_Z - dog_drop, rotation=(0, 0, dog_angle))
        DogControl.with_appearance("#F3A536")(
            name="Orange rotary knob",
        ).at(y=AXIS_Y, z=FLOOR_TOP + control_lift,
             rotation=(0, 0, dog_angle))
        RotaryTLock.with_appearance("#65CB25")(
            name="Green T-lock",
        ).at(x=LOCK_X, y=AXIS_Y, z=FLOOR_TOP + control_lift,
             rotation=(0, 0, lock_angle))
        DogFastener.with_appearance("#BCC2C7")(
            name="Knob screw",
        ).at(y=AXIS_Y, z=FLOOR_TOP - 4.5 + screw_lift)
        LockFastener.with_appearance("#BCC2C7")(
            name="Lock shoulder screw",
        ).at(x=LOCK_X, y=AXIS_Y, z=FLOOR_BOTTOM + screw_lift)
