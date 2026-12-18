"""A screw-free square for the non-cutting edge of a Festool guide rail."""
from math import cos, radians, sin, tan

from cbpf import *
from component import GuideRail, GuideRailProfile
from materials import ALUMINIUM

# X across the rail, Y along the rail, Z up.
# Workpiece begins at Y=0, with its top at Z=0.
# Section across the two guides (not to scale):
#     +-----------------------+  grey jaw
#     |    / \       / \      |
#     +---/   \-----/   \-----+  jaw underside
#   +----/_____\---/_____\---------+  white base, top Z=0
#   |                              |
#   +------------------------------+
# Two downward male keys run in open-ended female slots.
GUIDE_ANGLE_DEG = 3
GUIDE_CENTER_Y_MM = -45
GUIDE_STATIONS_X_MM = (-65, -27)
GUIDE_MOUTH_WIDTH_MM = 12
GUIDE_DEPTH_MM = 5
GUIDE_FLANK_SLOPE = 0.6
GUIDE_TOOL_EXTENSION_MM = 1
FLANK_CLEARANCE_MM = 0.3
GUIDE_FLOOR_CLEARANCE_MM = 0.3
JAW_BOTTOM_CLEARANCE_MM = 0.25

RAIL_SHIFT_X_MM = 0.25
BASE_LEFT_X_MM = -90
BASE_RIGHT_X_MM = 100
BASE_LENGTH_MM = 90
BASE_THICKNESS_MM = 12
JAW_WIDTH_MM = 86
JAW_LENGTH_MM = 64
JAW_THICKNESS_MM = 12
JAW_CENTER_Y_MM = -35
JAW_KEY_LENGTH_MM = 60
EDGE_CHAMFER_MM = 2

# The rectangular locator bears on the left lip of the rail slot.
# Catalog section opening X=51.969..60.397, before the rail shift.
LOCATOR_LEFT_X_MM = 51.969 + RAIL_SHIFT_X_MM
LOCATOR_WIDTH_MM = 8
LOCATOR_LENGTH_MM = 60
LOCATOR_HEIGHT_MM = 4


def _dovetail_prism(name, station_x_mm, center_y_mm, length_mm,
                    clearance_mm=0, floor_clearance_mm=0):
    """Extrude a constant downward-widening section along the guide axis."""
    depth_mm = GUIDE_DEPTH_MM + floor_clearance_mm
    half_mouth_mm = GUIDE_MOUTH_WIDTH_MM / 2 + clearance_mm
    half_head_mm = half_mouth_mm + depth_mm * GUIDE_FLANK_SLOPE
    half_top_mm = half_mouth_mm - GUIDE_TOOL_EXTENSION_MM * GUIDE_FLANK_SLOPE
    # Both the socket tool and the mating key share this oblique plane.
    plane = Plane.XZ.rotate(z=-GUIDE_ANGLE_DEG).move(
        x=station_x_mm, y=center_y_mm,
    )
    with Sketch(name, plane=plane) as section:
        Path2D([
            Start(-half_head_mm, -depth_mm),
            Right(2 * half_head_mm),
            LineTo(half_top_mm, GUIDE_TOOL_EXTENSION_MM),
            Left(2 * half_top_mm),
            Close(),
        ])
    return section.extrude(length_mm, dir=Direction.BOTH)


@component
class GuideRailSquareBase:
    """White base with recessed guides and a rectangular rail locator."""

    def build(self):
        base = self._build_square_plate()
        base = self._cut_dovetail_slots(base)
        return self._add_rail_locator(base)

    def _build_square_plate(self):
        return Box(
            BASE_RIGHT_X_MM - BASE_LEFT_X_MM, BASE_LENGTH_MM,
            BASE_THICKNESS_MM, anchor=Anchor.BOTTOM,
        ).chamfer(EDGE_CHAMFER_MM, edges=Edges.VERTICAL).at(
            x=(BASE_LEFT_X_MM + BASE_RIGHT_X_MM) / 2,
            y=-BASE_LENGTH_MM / 2, z=-BASE_THICKNESS_MM,
        )

    def _cut_dovetail_slots(self, base):
        for station_x_mm in GUIDE_STATIONS_X_MM:
            socket = _dovetail_prism(
                "Through dovetail groove", station_x_mm, GUIDE_CENTER_Y_MM,
                BASE_LENGTH_MM + 10,
                clearance_mm=FLANK_CLEARANCE_MM,
                floor_clearance_mm=GUIDE_FLOOR_CLEARANCE_MM,
            )
            base = base - socket
        return base

    def _add_rail_locator(self, base):
        # A plain block is sufficient for lateral location; it does not hook
        # under the aluminium lips or prevent vertical separation.
        locator = Box(
            LOCATOR_WIDTH_MM, LOCATOR_LENGTH_MM, LOCATOR_HEIGHT_MM + 1,
            anchor=Anchor.BOTTOM,
        ).at(
            x=LOCATOR_LEFT_X_MM + LOCATOR_WIDTH_MM / 2,
            y=GUIDE_CENTER_Y_MM, z=-1,
        )
        return base + locator


@component
class GuideRailSquareJaw:
    """Wide sliding jaw with two male dovetails underneath."""

    def build(self):
        jaw = Box(
            JAW_WIDTH_MM, JAW_LENGTH_MM, JAW_THICKNESS_MM,
            anchor=Anchor.BOTTOM,
        ).chamfer(EDGE_CHAMFER_MM, edges=Edges.VERTICAL).at(
            x=RAIL_SHIFT_X_MM - JAW_WIDTH_MM / 2,
            y=JAW_CENTER_Y_MM, z=JAW_BOTTOM_CLEARANCE_MM,
        )
        return self._add_dovetail_keys(jaw)

    def _add_dovetail_keys(self, jaw):
        # Move the shorter keys along the same axes as the through grooves.
        offset_x_mm = (
            (JAW_CENTER_Y_MM - GUIDE_CENTER_Y_MM)
            * tan(radians(GUIDE_ANGLE_DEG))
        )
        for station_x_mm in GUIDE_STATIONS_X_MM:
            key = _dovetail_prism(
                "Downward dovetail key", station_x_mm + offset_x_mm,
                JAW_CENTER_Y_MM, JAW_KEY_LENGTH_MM,
            )
            jaw = jaw + key
        return jaw


@assembly
class GuideRailSquare:
    """Show the two printable parts and the existing aluminium rail."""

    slide_travel_mm = 0

    def build(self):
        GuideRailSquareBase.with_appearance("#ECEAE2").instance(name="Square Base")
        angle = radians(GUIDE_ANGLE_DEG)
        GuideRailSquareJaw.with_appearance("#515861").instance(
            name="Sliding Jaw",
        ).at(
            x=-self.slide_travel_mm * sin(angle),
            y=-self.slide_travel_mm * cos(angle),
        )
        GuideRail.with_material(ALUMINIUM).instance(
            name="Festool Guide Rail", profile=GuideRailProfile.FESTOOL,
            length_mm=300,
        ).at(x=RAIL_SHIFT_X_MM, y=75)
