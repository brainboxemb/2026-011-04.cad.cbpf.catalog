"""Wooden edge strip and a sliding stop, with X along the fence."""
from enum import Enum

from cbpf import *

STRIP_THICKNESS_MM = 18
PROJECTION_MM = 20
GUIDE_STOP_LENGTH_MM = 67
GUIDE_STOP_HEAD_WIDTH_MM = 23
GUIDE_STOP_PLATE_MM = 8
GUIDE_STOP_HEAD_DEPTH_MM = 16
GUIDE_STOP_DROP_MM = 34
GUIDE_STOP_ARM_BOTTOM_MM = -20
GUIDE_STOP_ARM_TOP_MM = 0
GUIDE_STOP_CORNER_RADIUS_MM = 2
GUIDE_STOP_CHAMFER_MM = 1
GUIDE_STOP_LIP_CHAMFER_MM = 0.5
GUIDE_STOP_LIP_DEPTH_MM = 3
GUIDE_STOP_END_LIP_WIDTH_MM = 2
GUIDE_SCREW_DIAMETER_MM = 4.5
GUIDE_SCREW_HEAD_MM = 9
GUIDE_JOIN_OVERLAP_MM = 1
LOW_BOARD_FIRST_BOLT_OFFSET_MM = 75
RAIL_DEPTH_MM = 27
RAIL_CENTER_Z_MM = -RAIL_DEPTH_MM/2
CORNER_RELIEF_OFFSET_MM = 151.4
CORNER_RELIEF_DIAMETER_MM = 16
CORNER_RELIEF_DEPTH_MM = 1
M8_CLEARANCE_MM = 8.5
M8_HEAD_MM = 16
M8_CORE_MM = 6.8
STOP_WIDTH_MM = 40
FRONT_WALL_MM = 6
REAR_WALL_MM = 8
STOP_CLEARANCE_MM = 0.5
TOP_CLEARANCE_MM = 0.5
CAP_MM = 5
SCREW_AXIS_Z_MM = PROJECTION_MM / 2
PILOT_DIAMETER_MM = 5.2


class WoodStripStyle(Enum):
    FENCE = "fence"
    BEARING = "bearing"
    BEARING_FRONT = "bearing_front"


class GuideStopSide(Enum):
    REAR = "rear"
    FRONT = "front"


@component
class MFTWoodFenceStrip:
    """Straight-cut rectangular board with countersunk M8 holes."""

    length_mm = 800
    worktop_thickness_mm = 18
    style = WoodStripStyle.FENCE

    def build(self):
        projection_mm = PROJECTION_MM if self.style is WoodStripStyle.FENCE else 0
        height_mm = RAIL_DEPTH_MM + self.worktop_thickness_mm + projection_mm
        strip = Box(self.length_mm, STRIP_THICKNESS_MM, height_mm,
                    anchor=BOTTOM).move(z=-RAIL_DEPTH_MM)
        for x in mounting_stations(self.length_mm, self.style):
            strip = strip + CountersinkHole(
                d=M8_CLEARANCE_MM, countersink_d=M8_HEAD_MM, through_all=True,
                direction=Vector(0, -1, 0),
            ).at(x, STRIP_THICKNESS_MM/2, RAIL_CENTER_Z_MM)
        if self.style is WoodStripStyle.FENCE:
            # The existing left corner insert projects 0.25 mm past the rail.
            # A shallow inside-face recess keeps the board flat on the steel.
            relief = Cylinder(d=CORNER_RELIEF_DIAMETER_MM,
                              h=2*CORNER_RELIEF_DEPTH_MM, axis=Axis.Y).move(
                x=-self.length_mm/2+CORNER_RELIEF_OFFSET_MM,
                y=-STRIP_THICKNESS_MM/2, z=RAIL_CENTER_Z_MM)
            strip = strip - relief
        return strip


def mounting_stations(length_mm, style):
    """Keep the M8 nuts away from the existing corner and seam brackets."""
    if style is WoodStripStyle.FENCE:
        return (-length_mm/2+244.4, 0, length_mm/2-100)
    stations = (-length_mm/2+LOW_BOARD_FIRST_BOLT_OFFSET_MM, length_mm/2-20)
    if style is WoodStripStyle.BEARING_FRONT:
        return (-stations[1], -stations[0])
    return stations


@component
class MFTWoodGuideStop:
    """Sideways T in XZ; X=0 locates the guide and Z=0 seats on the wood."""

    projection_mm = 25
    side = GuideStopSide.REAR

    def build(self):
        outward = 1 if self.side is GuideStopSide.REAR else -1
        stop = self._plate(outward) + self._upright()
        stop = self._end_lip(stop, outward)
        # Existing triangular screw positions, drilled from the outer face.
        for x, z in ((-8, -13), (34, -13), (-8, -26)):
            stop = stop + CountersinkHole(
                d=GUIDE_SCREW_DIAMETER_MM, countersink_d=GUIDE_SCREW_HEAD_MM,
                through_all=True, direction=Vector(0, -outward, 0),
            ).at(x, outward*GUIDE_STOP_PLATE_MM, z)
        return stop

    def _plate(self, outward):
        # Front elevation: upright left, arm right below the guide.
        # Keep the right face of the upright at X=0 and the arm flush at Z=0.
        radius = GUIDE_STOP_CORNER_RADIUS_MM
        arm_length = GUIDE_STOP_LENGTH_MM-GUIDE_STOP_HEAD_WIDTH_MM
        with Sketch("T stop outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(-GUIDE_STOP_HEAD_WIDTH_MM, -GUIDE_STOP_DROP_MM, radius=radius),
                Right(GUIDE_STOP_HEAD_WIDTH_MM),
                Up(GUIDE_STOP_DROP_MM+GUIDE_STOP_ARM_BOTTOM_MM, radius=radius),
                Right(arm_length, radius=radius),
                Up(GUIDE_STOP_ARM_TOP_MM-GUIDE_STOP_ARM_BOTTOM_MM, radius=radius),
                Left(arm_length, radius=radius),
                Up(GUIDE_JOIN_OVERLAP_MM),
                Left(GUIDE_STOP_HEAD_WIDTH_MM),
                Close(),
            ])
        plate = outline.extrude(-outward*GUIDE_STOP_PLATE_MM)
        # Bevel the exposed rim; keep the wood-facing mounting land flat.
        outer_face = Faces.BACK if outward == 1 else Faces.FRONT
        return plate.chamfer(GUIDE_STOP_CHAMFER_MM,
                             edges=Edges.from_faces(outer_face))

    def _upright(self):
        # The upper head straddles the mounting plane: 8 mm over the
        # wood, 8 mm outside. Its underside is at wood height.
        head = Box(GUIDE_STOP_HEAD_WIDTH_MM, GUIDE_STOP_HEAD_DEPTH_MM,
                   self.projection_mm, anchor=BOTTOM).move(
                       x=-GUIDE_STOP_HEAD_WIDTH_MM/2)
        head = head.chamfer(GUIDE_STOP_CHAMFER_MM, edges=Edges.VERTICAL)
        return head.chamfer(GUIDE_STOP_CHAMFER_MM,
                            edges=Edges.from_faces(Faces.TOP))

    def _end_lip(self, stop, outward):
        # Register against the board end without covering its top surface.
        lip_width = GUIDE_STOP_LIP_DEPTH_MM+GUIDE_JOIN_OVERLAP_MM
        lip_y = outward*(GUIDE_JOIN_OVERLAP_MM-GUIDE_STOP_LIP_DEPTH_MM)/2
        end = Box(GUIDE_STOP_END_LIP_WIDTH_MM, lip_width, 14,
                  anchor=BOTTOM).move(
                      x=-GUIDE_STOP_HEAD_WIDTH_MM+GUIDE_STOP_END_LIP_WIDTH_MM/2,
                      y=lip_y, z=GUIDE_STOP_ARM_BOTTOM_MM)
        free_face = Faces.FRONT if outward == 1 else Faces.BACK
        end = end.chamfer(GUIDE_STOP_LIP_CHAMFER_MM,
                          edges=Edges.from_faces(free_face))
        return stop + end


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
