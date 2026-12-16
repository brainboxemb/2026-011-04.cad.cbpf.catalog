"""Wooden edge strip and a sliding stop, with X along the fence."""
from cbpf import *

STRIP_THICKNESS_MM = 18
PROJECTION_MM = 12
GUIDE_SHOULDER_LENGTH_MM = 100
GUIDE_SHOULDER_HEIGHT_MM = 34
SPACER_LENGTH_MM = 217.1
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


@component
class MFTWoodFenceStrip:
    """Straight-cut rectangular board with countersunk M8 holes."""

    length_mm = 591.9
    worktop_thickness_mm = 18
    projection_mm = 12
    hole_count = 3

    def build(self):
        height_mm = RAIL_DEPTH_MM + self.worktop_thickness_mm + self.projection_mm
        strip = Box(self.length_mm, STRIP_THICKNESS_MM, height_mm,
                    anchor=BOTTOM).move(z=-RAIL_DEPTH_MM)
        for x in mounting_stations(self.length_mm, self.hole_count):
            strip = strip + CountersinkHole(
                d=M8_CLEARANCE_MM, countersink_d=M8_HEAD_MM, through_all=True,
                direction=Vector(0, -1, 0),
            ).at(x, STRIP_THICKNESS_MM/2, RAIL_CENTER_Z_MM)
        return strip


def mounting_stations(length_mm, hole_count):
    """Two end fixings, and a center fixing for the long fence."""
    if hole_count == 3:
        return (-length_mm/2+40, 0, length_mm/2-40)
    return (-length_mm/2+20, length_mm/2-20)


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
