"""Wooden edge strip and a sliding stop, with X along the fence."""
from enum import Enum
from cbpf import *

STRIP_THICKNESS_MM = 18
PROJECTION_MM = 12
LOW_END_LENGTH_MM = 300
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
    FRONT = "short front"


@component
class MFTWoodFenceStrip:
    """Wood strip with its lower face level with the underside of the MDF."""

    length_mm = 1000
    worktop_thickness_mm = 18
    style = WoodStripStyle.REAR

    def build(self):
        height_mm = self.worktop_thickness_mm + PROJECTION_MM
        strip = Box(self.length_mm, STRIP_THICKNESS_MM, height_mm, anchor=BOTTOM)
        # The right end is flush with the MDF, leaving the saw guide flat.
        if self.style == WoodStripStyle.REAR:
            relief = Box(LOW_END_LENGTH_MM+1, STRIP_THICKNESS_MM+2,
                         PROJECTION_MM+1, anchor=BOTTOM).move(
                x=self.length_mm/2-LOW_END_LENGTH_MM/2+0.5,
                z=self.worktop_thickness_mm)
            strip = strip - relief
            stations, end_margin = (-1, -0.5, 0, 0.5, 1), 50
        else:
            stations, end_margin = (-1, 0, 1), 35
        # Flush screws enter the outside face at the MDF mid-height.
        for station in stations:
            strip = strip + CountersinkHole(
                d=4.5, countersink_d=9, through_all=True,
                direction=Vector(0, -1, 0),
            ).at(station*(self.length_mm/2-end_margin), STRIP_THICKNESS_MM/2,
                 self.worktop_thickness_mm/2)
        return strip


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
