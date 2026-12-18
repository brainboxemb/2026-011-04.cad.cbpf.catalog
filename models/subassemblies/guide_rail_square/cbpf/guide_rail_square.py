"""A screw-free square for the non-cutting edge of a Festool guide rail."""
from math import cos, radians, sin

from cbpf import *
from component import GuideRail, GuideRailProfile
from materials import ALUMINIUM

# X across the rail, Y along the rail, Z up.
# Workpiece starts at Y=0, with its top at Z=0.
# Top view (not to scale):
#               workpiece
#  Y=0  -----------------------------  square datum
#       |  /  /   |       rail      |
#       | /  /    |       +Y ^      |
#       | sliding |      T-key      |
#       +---------+-----------------+
#            -> +X        cutting edge farther right
#
# The jaw travels along the inclined axes, not along its contact face.
GUIDE_ANGLE_DEG = 3
GUIDE_LENGTH_MM = 76
GUIDE_CENTER_Y_MM = -40
GUIDE_STATIONS_X_MM = (-65, -27)
GUIDE_ROOT_WIDTH_MM = 6
GUIDE_HEAD_WIDTH_MM = 18
GUIDE_ROOT_Z_MM = -1
GUIDE_TOP_Z_MM = 5
FLANK_CLEARANCE_MM = 0.5
GUIDE_TOP_CLEARANCE_MM = 0.3
JAW_BOTTOM_CLEARANCE_MM = 0.25
RAIL_SHIFT_X_MM = 0.25
BASE_LEFT_X_MM = -85
BASE_RIGHT_X_MM = 100
BASE_LENGTH_MM = 80
BASE_THICKNESS_MM = 8
JAW_WIDTH_MM = 80
JAW_LENGTH_MM = 48
JAW_THICKNESS_MM = 10
EDGE_CHAMFER_MM = 1

# Measured Festool underside slot, catalog section X=50.063..62.303.
# The fixed tongue touches its left wall when the jaw closes.
TONGUE_LEFT_X_MM = 50.063 + RAIL_SHIFT_X_MM
TONGUE_HEAD_WIDTH_MM = 11.6
TONGUE_STEM_CENTER_X_MM = 56.43
TONGUE_STEM_WIDTH_MM = 7.5
TONGUE_SHOULDER_Z_MM = 2.2
TONGUE_TOP_Z_MM = 5.5
TONGUE_LENGTH_MM = 60


def _dovetail_prism(name, station_x_mm, length_mm, clearance_mm=0,
                    top_clearance_mm=0):
    """Extrude a straight 45-degree dovetail on an oblique vertical plane."""
    # Section is constant along the track; the angle belongs to the plane.
    root_half_mm = GUIDE_ROOT_WIDTH_MM / 2 + clearance_mm
    head_half_mm = GUIDE_HEAD_WIDTH_MM / 2 + clearance_mm + top_clearance_mm
    plane = Plane.XZ.rotate(z=-GUIDE_ANGLE_DEG).move(
        x=station_x_mm, y=GUIDE_CENTER_Y_MM,
    )
    with Sketch(name, plane=plane) as section:
        Path2D([
            Start(-root_half_mm, GUIDE_ROOT_Z_MM),
            Right(2 * root_half_mm),
            LineTo(head_half_mm, GUIDE_TOP_Z_MM + top_clearance_mm),
            Left(2 * head_half_mm),
            Close(),
        ])
    return section.extrude(length_mm, dir=Direction.BOTH)


@component
class GuideRailSquareBase:
    """Horizontal square with two fixed tracks and an underside rail key."""

    def build(self):
        base = self._build_square_plate()
        base = self._add_dovetail_tracks(base)
        return self._add_rail_key(base)

    def _build_square_plate(self):
        # The front face at Y=0 is the workpiece datum, below the rail.
        return Box(
            BASE_RIGHT_X_MM - BASE_LEFT_X_MM, BASE_LENGTH_MM,
            BASE_THICKNESS_MM, anchor=Anchor.BOTTOM,
        ).chamfer(EDGE_CHAMFER_MM, edges=Edges.VERTICAL).at(
            x=(BASE_LEFT_X_MM + BASE_RIGHT_X_MM) / 2,
            y=-BASE_LENGTH_MM / 2, z=-BASE_THICKNESS_MM,
        )

    def _add_dovetail_tracks(self, base):
        for station_x_mm in GUIDE_STATIONS_X_MM:
            track = _dovetail_prism(
                "Constant section track", station_x_mm, GUIDE_LENGTH_MM,
            )
            base = base + track
        return base

    def _add_rail_key(self, base):
        # T-section slides into the open end of the aluminium rail slot.
        stem_left = TONGUE_STEM_CENTER_X_MM - TONGUE_STEM_WIDTH_MM / 2
        head_right = TONGUE_LEFT_X_MM + TONGUE_HEAD_WIDTH_MM
        with Sketch("Rail slot key", plane=Plane.XZ.move(y=GUIDE_CENTER_Y_MM)) as section:
            Path2D([
                Start(stem_left, -1),
                Right(TONGUE_STEM_WIDTH_MM),
                Up(TONGUE_SHOULDER_Z_MM + 1),
                LineTo(head_right, TONGUE_SHOULDER_Z_MM),
                Up(TONGUE_TOP_Z_MM - TONGUE_SHOULDER_Z_MM),
                Left(TONGUE_HEAD_WIDTH_MM),
                Down(TONGUE_TOP_Z_MM - TONGUE_SHOULDER_Z_MM),
                LineTo(stem_left, TONGUE_SHOULDER_Z_MM),
                Close(),
            ])
        return base + section.extrude(TONGUE_LENGTH_MM, dir=Direction.BOTH)


@component
class GuideRailSquareJaw:
    """Sliding jaw with two matching open-ended dovetail sockets."""

    def build(self):
        # Keep the contact face parallel to Y, irrespective of track angle.
        jaw = Box(
            JAW_WIDTH_MM, JAW_LENGTH_MM, JAW_THICKNESS_MM,
            anchor=Anchor.BOTTOM,
        ).chamfer(EDGE_CHAMFER_MM, edges=Edges.VERTICAL).at(
            x=RAIL_SHIFT_X_MM - JAW_WIDTH_MM / 2,
            y=GUIDE_CENTER_Y_MM, z=JAW_BOTTOM_CLEARANCE_MM,
        )
        for station_x_mm in GUIDE_STATIONS_X_MM:
            socket = _dovetail_prism(
                "Through dovetail socket", station_x_mm, GUIDE_LENGTH_MM,
                clearance_mm=FLANK_CLEARANCE_MM,
                top_clearance_mm=GUIDE_TOP_CLEARANCE_MM,
            )
            jaw = jaw - socket
        return jaw


@assembly
class GuideRailSquare:
    """Show the two printable parts and the existing aluminium rail."""

    slide_travel_mm = 0

    def build(self):
        GuideRailSquareBase.with_appearance("#ECEAE2").instance(name="Square Base")
        # A positive opening distance moves the jaw backwards along both guides.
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
