"""Wooden edge strip and a sliding stop, with X along the fence."""
from enum import Enum
from cbpf import *

STRIP_THICKNESS_MM = 18
PROJECTION_MM = 12
REAR_LOW_END_MM = 308.5
GUIDE_SUPPORT_LENGTH_MM = 250
GUIDE_SHOULDER_LENGTH_MM = 32.9
GUIDE_SHOULDER_HEIGHT_MM = 34
SPACER_LENGTH_MM = GUIDE_SUPPORT_LENGTH_MM-GUIDE_SHOULDER_LENGTH_MM
RAIL_DEPTH_MM = 27
RAIL_CENTER_Z_MM = -RAIL_DEPTH_MM/2
M8_CLEARANCE_MM = 8.5
M8_HEAD_MM = 16
M8_CORE_MM = 6.8
STOP_WIDTH_MM = 40
FRONT_WALL_MM = 6
REAR_WALL_MM = 8
STOP_CLEARANCE_MM = 0.5
TOP_CLEARANCE_MM = 0.5
CAP_MM = 5
SCREW_AXIS_Z_MM = 6
PILOT_DIAMETER_MM = 5.2


class WoodStripStyle(Enum):
    REAR = "stepped rear"
    FRONT = "flat guide support"


@component
class MFTWoodFenceStrip:
    """Wood strip covering the side rail and the worktop edge."""

    length_mm = 1000
    worktop_thickness_mm = 18
    style = WoodStripStyle.REAR

    def build(self):
        height_mm = RAIL_DEPTH_MM + self.worktop_thickness_mm
        if self.style == WoodStripStyle.REAR:
            height_mm += PROJECTION_MM
        strip = Box(self.length_mm, STRIP_THICKNESS_MM, height_mm,
                    anchor=BOTTOM).move(z=-RAIL_DEPTH_MM)
        # Fixed seating surface at MDF height; the fixed shoulder locates
        # the guide, while a plain removable offcut sets its height.
        if self.style == WoodStripStyle.REAR:
            relief = Box(REAR_LOW_END_MM+1, STRIP_THICKNESS_MM+2,
                         PROJECTION_MM+1, anchor=BOTTOM).move(
                x=self.length_mm/2-REAR_LOW_END_MM/2+0.5,
                z=self.worktop_thickness_mm)
            strip = strip - relief
        # The front occurrence is rotated 180 degrees in the assembly.
        shoulder_x = self.length_mm/2-GUIDE_SHOULDER_LENGTH_MM/2
        if self.style == WoodStripStyle.REAR:
            shoulder_x = self.length_mm/2-REAR_LOW_END_MM+GUIDE_SHOULDER_LENGTH_MM/2
        shoulder = Box(GUIDE_SHOULDER_LENGTH_MM, STRIP_THICKNESS_MM,
                       GUIDE_SHOULDER_HEIGHT_MM+1, anchor=BOTTOM).move(
            x=shoulder_x, z=self.worktop_thickness_mm-1)
        strip = strip + shoulder
        # The existing corner insert stands 0.25 mm proud of the rail.
        # A shallow pocket keeps the remainder of the wood flat on the rail.
        if self.style == WoodStripStyle.REAR:
            pocket = Box(10, 1.5, 14).move(
                x=-self.length_mm/2+20, y=-STRIP_THICKNESS_MM/2-0.25,
                z=RAIL_CENTER_Z_MM)
            strip = strip - pocket
        # M8 bolts engage channel nuts in the steel rail, not the MDF.
        for x in mounting_stations(self.length_mm, self.style):
            strip = strip + CountersinkHole(
                d=M8_CLEARANCE_MM, countersink_d=M8_HEAD_MM, through_all=True,
                direction=Vector(0, -1, 0),
            ).at(x, STRIP_THICKNESS_MM/2, RAIL_CENTER_Z_MM)
        return strip


def mounting_stations(length_mm, style):
    """Keep the nominal mounting points outside the corner/seam supports."""
    fractions = (-0.375, -0.225, 0, 0.225, 0.45)
    if style == WoodStripStyle.FRONT:
        fractions = (-0.34, 0.34)
    return tuple(length_mm*fraction for fraction in fractions)


@component
class MFTWoodGuideSpacer:
    """Plain rectangular wooden offcut, matching the stock thickness."""

    thickness_mm = 18

    def build(self):
        return Box(SPACER_LENGTH_MM, STRIP_THICKNESS_MM,
                   self.thickness_mm, anchor=BOTTOM)


@component
class MFTWoodRailBolt:
    """Nominal M8 flush bolt with simplified thread core in the channel nut."""

    def build(self):
        head = Cone(d=M8_HEAD_MM, top_d=8, h=4, axis=Vector(0, -1, 0)).move(
            y=7, z=RAIL_CENTER_Z_MM)
        shank = Cylinder(d=8, h=15.35, axis=Axis.Y).move(
            y=-2.575, z=RAIL_CENTER_Z_MM)
        core = Cylinder(d=M8_CORE_MM, h=5.1, axis=Axis.Y).move(
            y=-12.7, z=RAIL_CENTER_Z_MM)
        return head + shank + core


@component
class MFTWoodRailNut:
    """Nominal slide-in M8 channel nut, behind both steel lips."""

    def build(self):
        nut = Box(20, 5, 20).move(y=-12.75, z=RAIL_CENTER_Z_MM)
        bore = Cylinder(d=M8_CORE_MM, h=7, axis=Axis.Y).move(
            y=-12.75, z=RAIL_CENTER_Z_MM)
        return nut - bore


@component
class MFTWoodFenceStop:
    """Open-bottom saddle with a pilot for an M6 screw in its rear wall."""

    def build(self):
        # Local Z=0 is worktop height. The front jaw is the workpiece stop.
        #            cap
        #          +-------+
        # front    |       | rear
        #          | strip | <-- M6
        #          +       +
        gap = STRIP_THICKNESS_MM + STOP_CLEARANCE_MM
        opening_height = PROJECTION_MM + TOP_CLEARANCE_MM
        outer = Box(STOP_WIDTH_MM, gap+FRONT_WALL_MM+REAR_WALL_MM,
                    opening_height+CAP_MM, anchor=BOTTOM).move(
                        y=(REAR_WALL_MM-FRONT_WALL_MM)/2)
        slot = Box(STOP_WIDTH_MM+2, gap, opening_height+1,
                   anchor=BOTTOM).move(z=-1)
        stop = outer - slot
        pilot = Cylinder(d=PILOT_DIAMETER_MM, h=REAR_WALL_MM+1, axis=Axis.Y).move(
            y=gap/2+REAR_WALL_MM/2, z=SCREW_AXIS_Z_MM)
        return stop - pilot


@component
class MFTWoodStopScrew:
    """M6 clamp screw core and knob envelope; threads are not modeled."""

    def build(self):
        shaft = Cylinder(d=PILOT_DIAMETER_MM, h=16.35, axis=Axis.Y).move(
            y=8.75+16.35/2, z=SCREW_AXIS_Z_MM)
        knob = Cylinder(d=22, h=10, axis=Axis.Y).move(
            y=30, z=SCREW_AXIS_Z_MM)
        return shaft + knob
