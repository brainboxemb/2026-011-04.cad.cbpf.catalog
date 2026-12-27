"""CT 15 retaining dog with a vertical Systainer-style rotary lock.

The grey parts represent a short section of the original handle. The blue
carrier drops into the opening from the outside edge. The orange knob
rotates the lower dog about Z. The green lock turns in the vertical XZ
plane and its curved rear rib blocks the orange knob.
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
LOCK_X = 29
LOCK_Y = -35
LOCK_Z = -2.5
FLOOR_TOP = RIM_TOP - 4
FLOOR_BOTTOM = FLOOR_TOP - 5
DOG_Z = -7
DOG_THICKNESS = 6
SHAFT_HEIGHT = FLOOR_TOP - DOG_Z - DOG_THICKNESS
KEY_HEIGHT = 1.5
KNOB_THICKNESS = 4

# The two controls have perpendicular axes.
# The orange disk rotates around Z. The T-Loc front faces -Y, and its
# curved rear rib rotates around Y into the disk's edge recess.
LOCK_FACE_THICKNESS = 4
LOCK_HUB_DEPTH = 2
LOCK_RIB_DEPTH = 12
LOCK_RIB_RADIUS = 17
LOCK_RIB_START = (-13.9255847529, 9.75079941796)
LOCK_RIB_SWEEP = 12
LOCK_RIB_WIDTH = 5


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
        # Open the ledge where the rear locking rib passes down through it.
        slot = Box(15, 7, 7, anchor=Anchor.BOTTOM).move(
            x=16.5, y=-24.5, z=FLOOR_BOTTOM - 1,
        )
        ledge = ledge - slot
        # The vertical lock turns on a horizontal shoulder screw.
        bearing = Box(12, 8, 13.9, anchor=Anchor.BOTTOM).move(
            x=LOCK_X, y=-29, z=-7.5,
        )
        carrier = ledge + wall + flange + bearing
        dog_bore = Cylinder(d=10.4, h=7, anchor=Anchor.BOTTOM).move(
            y=AXIS_Y, z=FLOOR_BOTTOM - 1,
        )
        lock_bore = Cylinder(d=4.2, h=10, axis=Axis.Y).move(
            x=LOCK_X, y=-29, z=LOCK_Z,
        )
        return carrier - dog_bore - lock_bore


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
        # The rear rib of the upright T-Loc drops into this edge recess.
        notch = Box(9, 16, 6, anchor=Anchor.BOTTOM).move(
            x=13.5, y=-10.5, z=-1,
        )
        keyway = Box(7.2, 7.2, 2.5, anchor=Anchor.BOTTOM).move(z=-1)
        through = Cylinder(d=4.2, h=6, anchor=Anchor.BOTTOM).move(z=-1)
        head_seat = Cylinder(d=8, h=2.5, anchor=Anchor.BOTTOM).move(z=2.5)
        return ((knob - notch) - keyway) - through - head_seat


@component
class RotaryTLock:
    """Rounded Systainer-style front, central hub and rear curved rib.

    The front is built in local XY; the installed face is vertical.
    Positive local Z points toward the person operating the lock.
    """

    def build(self):
        # Wide rounded upper edge, sloping shoulders and rounded lower lobe.
        # This is an independently dimensioned, scaled shape inspired by the
        # supplied T-Loc photos, not a dimensionally interchangeable spare.
        outline = Path2D([
            Start(-18, 13, radius=3),
            LineTo(18, 13),
            LineTo(18, 1, radius=3),
            LineTo(8, -7, radius=3),
            LineTo(6, -14, radius=2),
            LineTo(-6, -14, radius=3),
            LineTo(-8, -7, radius=3),
            LineTo(-18, 1, radius=2),
            Close(radius=3),
        ])
        front = outline.extrude(LOCK_FACE_THICKNESS)
        hub = Cylinder(d=10, h=LOCK_HUB_DEPTH, anchor=Anchor.TOP)
        # A curved raised rib on the back of the lock enters the disk notch.
        # Its axis is the same as the central hub, so it leaves the recess
        # by moving downward when the front is turned a quarter turn.
        rib = SlotArcCenter2D(
            (0, 0), LOCK_RIB_START, LOCK_RIB_WIDTH,
            sweep=LOCK_RIB_SWEEP,
        ).extrude(-LOCK_RIB_DEPTH)
        lock = front + hub + rib
        shoulder_bore = Cylinder(d=5.2, h=8, anchor=Anchor.BOTTOM).move(z=-3)
        head_seat = Cylinder(d=9, h=2.8, anchor=Anchor.BOTTOM).move(z=2.2)
        return lock - shoulder_bore - head_seat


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
        shaft = Cylinder(d=4, h=8, anchor=Anchor.BOTTOM).move(z=-10)
        shoulder = Cylinder(d=5, h=4.2, anchor=Anchor.BOTTOM).move(z=-2)
        head = Cylinder(d=8.6, h=1.6, anchor=Anchor.BOTTOM).move(z=2.2)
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
        # Separate the parts along their axes for the exploded view.
        dog_drop = 20 if self.exploded else 0
        control_lift = 12 if self.exploded else 0
        screw_lift = 24 if self.exploded else 0
        lock_lift = 28 if self.exploded else 0
        lock_pull = 16 if self.exploded else 0
        lock_screw_pull = 32 if self.exploded else 0
        LowerRotaryDog.with_appearance("#F3A536")(
            name="Lower rotating tongue",
        ).at(y=AXIS_Y, z=DOG_Z - dog_drop, rotation=(0, 0, dog_angle))
        DogControl.with_appearance("#F3A536")(
            name="Orange rotary knob",
        ).at(y=AXIS_Y, z=FLOOR_TOP + control_lift,
             rotation=(0, 0, dog_angle))
        RotaryTLock.with_appearance("#65CB25")(
            name="Vertical green T-Loc",
        ).at(x=LOCK_X, y=LOCK_Y - lock_pull, z=LOCK_Z + lock_lift,
             rotation=(90, -lock_angle, 0))
        DogFastener.with_appearance("#BCC2C7")(
            name="Knob screw",
        ).at(y=AXIS_Y, z=FLOOR_TOP - 4.5 + screw_lift)
        LockFastener.with_appearance("#BCC2C7")(
            name="Lock shoulder screw",
        ).at(x=LOCK_X, y=LOCK_Y - lock_screw_pull, z=LOCK_Z + lock_lift,
             rotation=(90, 0, 0))
