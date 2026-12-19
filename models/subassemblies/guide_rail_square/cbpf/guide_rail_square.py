"""A screw-free square for Festool/Makita-style guide rails."""
from math import atan2, cos, degrees, radians, sin, sqrt

from cbpf import *
from component import GuideRail, GuideRailProfile
from materials import ALUMINIUM

# Nominal assembly (plan, not to scale):
#
# X -->   -90       -65       -27       0.25    50.313     100
# Y=0     +----------/---------/----------+-------|--------+
#         |         /         /           |       |        |
# Y=-80   +--------/---------/------------+-------|--------+
#                  guides (3 deg)         rail    locator
# Y=0 is the workpiece edge; Z=0 is its upper surface.
# The jaw slides along the oblique guides, towards the rail.
GUIDE_ANGLE_DEG = 3
GUIDE_STATIONS_X_MM = (-65, -27)
GUIDE_MOUTH_WIDTH_MM = 12
GUIDE_DEPTH_MM = 5
GUIDE_NECK_DEPTH_MM = 1
GUIDE_FLANK_SLOPE = 0.6
GUIDE_SHOULDER_RADIUS_MM = 0.6
GUIDE_FOOT_RADIUS_MM = 0.8
GUIDE_ENTRY_RADIUS_MM = 0.5
GUIDE_TOOL_EXTENSION_MM = 1
GUIDE_END_EXTENSION_MM = 10
FLANK_CLEARANCE_MM = 0.35
GUIDE_FLOOR_CLEARANCE_MM = 0.4
JAW_BOTTOM_CLEARANCE_MM = 0.25

RAIL_SHIFT_X_MM = 0.25
BASE_LEFT_X_MM = -90
BASE_RIGHT_X_MM = 100
BASE_LENGTH_MM = 80
GUIDE_CENTER_Y_MM = -BASE_LENGTH_MM / 2
BASE_THICKNESS_MM = 12
JAW_WIDTH_MM = 86
JAW_LENGTH_MM = BASE_LENGTH_MM
JAW_THICKNESS_MM = 12
JAW_CENTER_Y_MM = GUIDE_CENTER_Y_MM
JAW_KEY_END_INSET_MM = 3
JAW_KEY_LENGTH_MM = JAW_LENGTH_MM - 2 * JAW_KEY_END_INSET_MM
JAW_KEY_LEAD_IN_MM = 1.5
EDGE_CHAMFER_MM = 1

# Recesses leave a continuous web with transverse and diagonal ribs.
RIB_HEIGHT_MM = 5
RIB_FOOT_WIDTH_MM = 5
RIB_CREST_WIDTH_MM = 3
RIB_ROOT_RADIUS_MM = 1
RIB_TOP_CHAMFER_MM = 0.5
RIB_PITCH_MM = 10
RIB_RECESS_COUNT = 7
RIB_CUT_EXTENSION_MM = 1
RIB_END_INSET_MM = 4
RIB_JOIN_MM = 0.5
JAW_GRIP_WALL_MM = 8
# Preserve full-length lands for both dovetails and the rail locator.
BASE_GUIDE_LAND_HALF_MM = 13
BASE_LOCATOR_LAND_LEFT_MM = 46
BASE_LOCATOR_LAND_RIGHT_MM = 65
BASE_RIB_SPANS_MM = (
    (BASE_LEFT_X_MM + RIB_END_INSET_MM,
     GUIDE_STATIONS_X_MM[0] - BASE_GUIDE_LAND_HALF_MM),
    (GUIDE_STATIONS_X_MM[0] + BASE_GUIDE_LAND_HALF_MM,
     GUIDE_STATIONS_X_MM[1] - BASE_GUIDE_LAND_HALF_MM),
    (GUIDE_STATIONS_X_MM[1] + BASE_GUIDE_LAND_HALF_MM,
     BASE_LOCATOR_LAND_LEFT_MM),
    (BASE_LOCATOR_LAND_RIGHT_MM, BASE_RIGHT_X_MM - RIB_END_INSET_MM),
)
BASE_CROSS_SPAN_MM = BASE_RIB_SPANS_MM[2]
# Full-depth lands around the two oblique key roots.
JAW_KEY_LAND_HALF_MM = 10
JAW_RIB_SPANS_MM = (
    (RAIL_SHIFT_X_MM - JAW_WIDTH_MM + RIB_END_INSET_MM,
     GUIDE_STATIONS_X_MM[0] - JAW_KEY_LAND_HALF_MM),
    (GUIDE_STATIONS_X_MM[0] + JAW_KEY_LAND_HALF_MM,
     GUIDE_STATIONS_X_MM[1] - JAW_KEY_LAND_HALF_MM),
    (GUIDE_STATIONS_X_MM[1] + JAW_KEY_LAND_HALF_MM,
     RAIL_SHIFT_X_MM - JAW_GRIP_WALL_MM),
)
JAW_CROSS_SPAN_MM = JAW_RIB_SPANS_MM[1]

# Festool CAD reference section (physical compatibility is untested).
# The locator grows towards the inner wall above the lip, at 45 degrees
# to the build plate. All coordinates include the rail occurrence shift.
REFERENCE_CHANNEL_INNER_X_MM = 50.063
REFERENCE_CHANNEL_LIP_X_MM = 51.969
LOCATOR_LIP_CLEARANCE_MM = 0.25
LOCATOR_OUTER_X_MM = 59.969
LOCATOR_LEFT_X_MM = REFERENCE_CHANNEL_INNER_X_MM + RAIL_SHIFT_X_MM
LOCATOR_NECK_LEFT_X_MM = (
    REFERENCE_CHANNEL_LIP_X_MM + LOCATOR_LIP_CLEARANCE_MM + RAIL_SHIFT_X_MM
)
LOCATOR_RIGHT_X_MM = LOCATOR_OUTER_X_MM + RAIL_SHIFT_X_MM
LOCATOR_LENGTH_MM = BASE_LENGTH_MM
LOCATOR_HEIGHT_MM = 7.8
LOCATOR_RAMP_START_MM = 2.1
LOCATOR_JOIN_MM = 1
REFERENCE_RAIL_LENGTH_MM = 300
LOCATOR_RAMP_END_MM = (
    LOCATOR_RAMP_START_MM + LOCATOR_NECK_LEFT_X_MM - LOCATOR_LEFT_X_MM
)


@assembly
class GuideRailSquare:
    """Assemble the base, sliding jaw and reference rail."""

    slide_travel_mm = 0

    def build(self):
        GuideRailSquareBase.with_appearance("#ECEAE2").instance(name="Square Base")
        angle_rad = radians(GUIDE_ANGLE_DEG)
        GuideRailSquareJaw.with_appearance("#515861").instance(
            name="Sliding Jaw",
        ).at(
            x=-self.slide_travel_mm * sin(angle_rad),
            y=-self.slide_travel_mm * cos(angle_rad),
        )
        GuideRail.with_material(ALUMINIUM).instance(
            name="Reference Guide Rail", profile=GuideRailProfile.FESTOOL,
            length_mm=REFERENCE_RAIL_LENGTH_MM,
        ).at(x=RAIL_SHIFT_X_MM, y=REFERENCE_RAIL_LENGTH_MM / 2 - BASE_LENGTH_MM)


@component
class GuideRailSquareBase:
    """Fixed square with recessed guides and a rail locator."""

    def build(self):
        base = self._build_square_plate()
        base = _reinforce_underside(
            base, -BASE_THICKNESS_MM, BASE_RIB_SPANS_MM, BASE_CROSS_SPAN_MM,
        )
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
                "Through dovetail groove", station_x_mm,
                BASE_LENGTH_MM + GUIDE_END_EXTENSION_MM,
                clearance_mm=FLANK_CLEARANCE_MM,
                floor_clearance_mm=GUIDE_FLOOR_CLEARANCE_MM,
                entry_radius_mm=GUIDE_ENTRY_RADIUS_MM,
            )
            base = base - socket
        return base

    def _add_rail_locator(self, base):
        # Print with the base flat on the bed: no horizontal undercut.
        # The 45-degree transition clears the lip and reaches the inner wall.
        foot = self._locator_section(
            "Locator neck", LOCATOR_NECK_LEFT_X_MM, -LOCATOR_JOIN_MM,
        )
        base = base + foot.extrude(LOCATOR_RAMP_START_MM + LOCATOR_JOIN_MM)
        ramp_start = self._locator_section(
            "Locator ramp start", LOCATOR_NECK_LEFT_X_MM, LOCATOR_RAMP_START_MM,
        )
        ramp_end = self._locator_section(
            "Locator ramp end", LOCATOR_LEFT_X_MM, LOCATOR_RAMP_END_MM,
        )
        base = base + Loft([ramp_start, ramp_end])
        bearing = self._locator_section(
            "Locator bearing face", LOCATOR_LEFT_X_MM, LOCATOR_RAMP_END_MM,
        )
        return base + bearing.extrude(LOCATOR_HEIGHT_MM - LOCATOR_RAMP_END_MM)

    def _locator_section(self, name, left_mm, z_mm):
        right_mm = LOCATOR_RIGHT_X_MM
        rear_mm = -LOCATOR_LENGTH_MM
        corner_mm = EDGE_CHAMFER_MM
        with Sketch(name, plane=Plane.XY, offset=z_mm) as section:
            Polygon2D([
                (left_mm + corner_mm, rear_mm),
                (right_mm - corner_mm, rear_mm),
                (right_mm, rear_mm + corner_mm),
                (right_mm, -corner_mm),
                (right_mm - corner_mm, 0),
                (left_mm + corner_mm, 0),
                (left_mm, -corner_mm),
                (left_mm, rear_mm + corner_mm),
            ])
        return section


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
        jaw = _reinforce_underside(
            jaw, JAW_BOTTOM_CLEARANCE_MM, JAW_RIB_SPANS_MM, JAW_CROSS_SPAN_MM,
        )
        return self._add_dovetail_keys(jaw)

    def _add_dovetail_keys(self, jaw):
        for station_x_mm in GUIDE_STATIONS_X_MM:
            key = _dovetail_prism(
                "Downward dovetail key", station_x_mm, JAW_LENGTH_MM + GUIDE_END_EXTENSION_MM,
            )
            key = key & self._key_end_envelope(station_x_mm)
            jaw = jaw + key
        return jaw

    def _key_end_envelope(self, station_x_mm):
        # End faces parallel to the jaw edges, independent of the guide angle.
        rear_mm = -JAW_LENGTH_MM + JAW_KEY_END_INSET_MM
        front_mm = rear_mm + JAW_KEY_LENGTH_MM
        foot_mm = -GUIDE_DEPTH_MM
        lead_mm = JAW_KEY_LEAD_IN_MM
        with Sketch("Square ends with insertion bevels",
                    plane=Plane.YZ.move(x=station_x_mm)) as section:
            Polygon2D([
                (rear_mm, foot_mm + lead_mm),
                (rear_mm + lead_mm, foot_mm),
                (front_mm - lead_mm, foot_mm),
                (front_mm, foot_mm + lead_mm),
                (front_mm, GUIDE_TOOL_EXTENSION_MM + 1),
                (rear_mm, GUIDE_TOOL_EXTENSION_MM + 1),
            ])
        return section.extrude(JAW_WIDTH_MM, dir=Direction.BOTH)


def _dovetail_prism(name, station_x_mm, length_mm,
                    clearance_mm=0, floor_clearance_mm=0, entry_radius_mm=0):
    """Constant section with straight neck, rounded shoulders and foot."""
    depth_mm = GUIDE_DEPTH_MM + floor_clearance_mm
    neck_half_mm = GUIDE_MOUTH_WIDTH_MM / 2 + clearance_mm
    foot_half_mm = neck_half_mm + (
        depth_mm - GUIDE_NECK_DEPTH_MM
    ) * GUIDE_FLANK_SLOPE
    plane = Plane.XZ.rotate(z=-GUIDE_ANGLE_DEG).move(
        x=station_x_mm, y=GUIDE_CENTER_Y_MM,
    )
    outline = [
        Start(-foot_half_mm, -depth_mm, radius=GUIDE_FOOT_RADIUS_MM),
        Right(2 * foot_half_mm),
        LineTo(neck_half_mm, -GUIDE_NECK_DEPTH_MM,
               radius=GUIDE_FOOT_RADIUS_MM),
    ]
    if entry_radius_mm:
        # Quarter-circle relief tangent to the top face and straight neck.
        outer_mm = neck_half_mm + entry_radius_mm
        diagonal_mm = entry_radius_mm / sqrt(2)
        outline.extend([
            LineTo(neck_half_mm, -entry_radius_mm,
                   radius=GUIDE_SHOULDER_RADIUS_MM),
            ArcTo(through=(outer_mm - diagonal_mm,
                           -entry_radius_mm + diagonal_mm),
                  end=(outer_mm, 0)),
            Up(GUIDE_TOOL_EXTENSION_MM),
            Left(2 * outer_mm),
            Down(GUIDE_TOOL_EXTENSION_MM),
            ArcTo(through=(-outer_mm + diagonal_mm,
                           -entry_radius_mm + diagonal_mm),
                  end=(-neck_half_mm, -entry_radius_mm)),
            LineTo(-neck_half_mm, -GUIDE_NECK_DEPTH_MM),
        ])
    else:
        outline.extend([
            LineTo(neck_half_mm, GUIDE_TOOL_EXTENSION_MM,
                   radius=GUIDE_SHOULDER_RADIUS_MM),
            Left(2 * neck_half_mm),
            LineTo(-neck_half_mm, -GUIDE_NECK_DEPTH_MM),
        ])
    outline.append(Close(radius=GUIDE_SHOULDER_RADIUS_MM))
    with Sketch(name, plane=plane) as section:
        Path2D(outline)
    return section.extrude(length_mm, dir=Direction.BOTH)


def _reinforce_underside(plate, face_z_mm, recess_spans, cross_span):
    """Leave a continuous web, closely spaced transverse ribs and an X brace.

    Both plates use the underside, leaving the upper faces intact.
    Functional guide and grip lands remain continuous.
    """
    # YZ section through two ribs (underside facing down):
    #     -------------------  web
    #       \\   /     \\   /   RIB_FOOT_WIDTH_MM at web
    #        ---       ---     RIB_CREST_WIDTH_MM at open face
    #     <---- pitch ---->    RIB_HEIGHT_MM = recess depth
    web_z_mm = face_z_mm + RIB_HEIGHT_MM
    foot_half_mm = (RIB_PITCH_MM - RIB_FOOT_WIDTH_MM) / 2
    crest_half_mm = (RIB_PITCH_MM - RIB_CREST_WIDTH_MM) / 2
    shoulder_half_mm = crest_half_mm - RIB_TOP_CHAMFER_MM
    first_y_mm = GUIDE_CENTER_Y_MM - (RIB_RECESS_COUNT - 1) * RIB_PITCH_MM / 2
    for left_mm, right_mm in recess_spans:
        plane = Plane.YZ.move(x=(left_mm + right_mm) / 2,
                              y=first_y_mm, z=web_z_mm)
        with Sketch("Rounded rib recess", plane=plane) as section:
            Polygon2D([
                (-foot_half_mm, 0, RIB_ROOT_RADIUS_MM),
                (foot_half_mm, 0, RIB_ROOT_RADIUS_MM),
                (shoulder_half_mm, -(RIB_HEIGHT_MM - RIB_TOP_CHAMFER_MM)),
                (crest_half_mm, -RIB_HEIGHT_MM),
                (crest_half_mm, -(RIB_HEIGHT_MM + RIB_CUT_EXTENSION_MM)),
                (-crest_half_mm, -(RIB_HEIGHT_MM + RIB_CUT_EXTENSION_MM)),
                (-crest_half_mm, -RIB_HEIGHT_MM),
                (-shoulder_half_mm, -(RIB_HEIGHT_MM - RIB_TOP_CHAMFER_MM)),
            ])
        recess = section.extrude(right_mm - left_mm, dir=Direction.BOTH)
        plate = plate - recess
        plate = plate.linear_pattern(
            recess, count=RIB_RECESS_COUNT,
            spacing=RIB_PITCH_MM, direction=Axis.Y,
        )
    return _add_cross_ribs(plate, web_z_mm, cross_span)


def _add_cross_ribs(plate, web_z_mm, span):
    """Join two constant-section tapered ribs into the web and end walls."""
    left_mm, right_mm = span
    run_x_mm = right_mm - left_mm
    run_y_mm = BASE_LENGTH_MM - 2 * RIB_END_INSET_MM
    angle_deg = degrees(atan2(run_y_mm, run_x_mm))
    length_mm = sqrt(run_x_mm ** 2 + run_y_mm ** 2)
    foot_half_mm = RIB_FOOT_WIDTH_MM / 2
    crest_half_mm = RIB_CREST_WIDTH_MM / 2
    shoulder_half_mm = crest_half_mm + RIB_TOP_CHAMFER_MM
    flange_half_mm = foot_half_mm + RIB_ROOT_RADIUS_MM + RIB_JOIN_MM

    # The small flange overlaps the web, so the R1 transitions are
    # concave root fillets rather than rounded unsupported rib feet.
    for rib_angle_deg in (-angle_deg, angle_deg):
        plane = Plane.YZ.rotate(z=rib_angle_deg).move(
            x=(left_mm + right_mm) / 2, y=GUIDE_CENTER_Y_MM, z=web_z_mm,
        )
        with Sketch("Diagonal reinforcing rib", plane=plane) as section:
            Polygon2D([
                (-flange_half_mm, RIB_JOIN_MM),
                (flange_half_mm, RIB_JOIN_MM),
                (flange_half_mm, 0),
                (foot_half_mm, 0, RIB_ROOT_RADIUS_MM),
                (shoulder_half_mm, -(RIB_HEIGHT_MM - RIB_TOP_CHAMFER_MM)),
                (crest_half_mm, -RIB_HEIGHT_MM),
                (-crest_half_mm, -RIB_HEIGHT_MM),
                (-shoulder_half_mm, -(RIB_HEIGHT_MM - RIB_TOP_CHAMFER_MM)),
                (-foot_half_mm, 0, RIB_ROOT_RADIUS_MM),
                (-flange_half_mm, 0),
            ])
        plate = plate + section.extrude(length_mm, dir=Direction.BOTH)
    return plate
