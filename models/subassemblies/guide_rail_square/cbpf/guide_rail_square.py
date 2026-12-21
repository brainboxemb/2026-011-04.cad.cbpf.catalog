"""A screw-free square for Festool/Makita-style guide rails."""
from math import cos, radians, sin, sqrt

from cbpf import *
from component import GuideRail, GuideRailProfile
from materials import ALUMINIUM

# Nominal assembly (plan, not to scale):
#
# X -->   -85.907   -65       -27       0.093   50.313     100
# Y=0     +----------/---------/----------+-------|--------+
#         |         /         /           |       |        |
# Y=-80   +--------/---------/------------+-------|--------+
#                  guides (3 deg)         rail    locator
# Y=0 is the workpiece edge; Z=0 is its upper surface.
# Ready: both left edges align; the jaw is set back by READY_GAP_MM.
# Closed: advance 3 mm along the guide to nominal rail contact.
# Shared defaults for assembly and individual print parts.
DEFAULT_WIDTH_MM = 80
DEFAULT_JAW_WIDTH_MM = 86
DEFAULT_GUIDE_SPACING_MM = 38
DEFAULT_RAIL_CHANNEL_OFFSET_MM = 50.063
DEFAULT_RAIL_SLOT_WIDTH_MM = 8.428
DEFAULT_DOVETAIL_CLEARANCE_MM = 0.35

# Fixed construction details.
GUIDE_ANGLE_DEG = 3
LOCK_TRAVEL_MM = 3
OPEN_TRAVEL_MM = 20
READY_GAP_MM = LOCK_TRAVEL_MM * sin(radians(GUIDE_ANGLE_DEG))
GUIDE_CENTER_BIAS_MM = 3.25
GUIDE_MOUTH_WIDTH_MM = 12
GUIDE_DEPTH_MM = 5
GUIDE_NECK_DEPTH_MM = 1
GUIDE_FLANK_SLOPE = 0.6
GUIDE_SHOULDER_RADIUS_MM = 0.6
GUIDE_FOOT_RADIUS_MM = 0.8
GUIDE_ENTRY_RADIUS_MM = 0.5
GUIDE_TOOL_EXTENSION_MM = 1
GUIDE_END_EXTENSION_MM = 10
GUIDE_FLOOR_CLEARANCE_MM = 0.4
JAW_BOTTOM_CLEARANCE_MM = 0.25
RAIL_SHIFT_X_MM = 0.25
JAW_READY_RIGHT_MM = RAIL_SHIFT_X_MM - READY_GAP_MM
BASE_OUTER_SUPPORT_MM = 39.781
BASE_THICKNESS_MM = 12
JAW_THICKNESS_MM = 12
JAW_KEY_END_INSET_MM = 3
JAW_KEY_LEAD_IN_MM = 1.5
JAW_KEY_SIDE_CHAMFER_MM = 0.25
EDGE_CHAMFER_MM = 1

# Recesses leave a continuous web with transverse and diagonal ribs.
RIB_HEIGHT_MM = 5
RIB_FOOT_WIDTH_MM = 5
RIB_CREST_WIDTH_MM = 3
RIB_ROOT_RADIUS_MM = 1
RIB_TOP_CHAMFER_MM = 0.5
RIB_PITCH_MM = 10
RIB_RECESS_END_OFFSET_MM = 10
RIB_CUT_EXTENSION_MM = 1
RIB_END_INSET_MM = 4
RIB_JOIN_MM = 0.5
JAW_GRIP_WALL_MM = 8
BASE_GUIDE_LAND_HALF_MM = 13
JAW_KEY_LAND_HALF_MM = 10
LOCATOR_INNER_LAND_MM = 4.313
LOCATOR_OUTER_LAND_MM = 4.781

# Reference rail channel section; actual compatibility is untested.
REFERENCE_LIP_SETBACK_MM = 1.906
LOCATOR_LIP_CLEARANCE_MM = 0.25
LOCATOR_OPPOSITE_CLEARANCE_MM = 0.428
LOCATOR_HEIGHT_MM = 7.8
LOCATOR_RAMP_START_MM = 2.1
LOCATOR_JOIN_MM = 1
LOCATOR_RAMP_END_MM = (
    LOCATOR_RAMP_START_MM + REFERENCE_LIP_SETBACK_MM
    + LOCATOR_LIP_CLEARANCE_MM
)
REFERENCE_RAIL_LENGTH_MM = 300


@assembly
class GuideRailSquare:
    """Assemble the base, sliding jaw and reference rail."""

    width_mm = DEFAULT_WIDTH_MM
    jaw_width_mm = DEFAULT_JAW_WIDTH_MM
    guide_spacing_mm = DEFAULT_GUIDE_SPACING_MM
    rail_channel_offset_mm = DEFAULT_RAIL_CHANNEL_OFFSET_MM
    rail_slot_width_mm = DEFAULT_RAIL_SLOT_WIDTH_MM
    dovetail_clearance_mm = DEFAULT_DOVETAIL_CLEARANCE_MM
    slide_travel_mm = 0

    def build(self):
        GuideRailSquareBase.with_appearance("#ECEAE2").instance(
            name="Square Base",
            width_mm=self.width_mm,
            jaw_width_mm=self.jaw_width_mm,
            guide_spacing_mm=self.guide_spacing_mm,
            rail_channel_offset_mm=self.rail_channel_offset_mm,
            rail_slot_width_mm=self.rail_slot_width_mm,
            dovetail_clearance_mm=self.dovetail_clearance_mm,
        )
        angle_rad = radians(GUIDE_ANGLE_DEG)
        GuideRailSquareJaw.with_appearance("#515861").instance(
            name="Sliding Jaw",
            width_mm=self.width_mm,
            jaw_width_mm=self.jaw_width_mm,
            guide_spacing_mm=self.guide_spacing_mm,
        ).at(
            x=-self.slide_travel_mm * sin(angle_rad),
            y=-self.slide_travel_mm * cos(angle_rad),
        )
        # The rail is the nominal CAD reference, not a configurable fit gauge.
        GuideRail.with_material(ALUMINIUM).instance(
            name="Reference Guide Rail", profile=GuideRailProfile.FESTOOL,
            length_mm=REFERENCE_RAIL_LENGTH_MM,
        ).at(x=RAIL_SHIFT_X_MM, y=REFERENCE_RAIL_LENGTH_MM / 2 - self.width_mm)


@component
class GuideRailSquareBase:
    """Fixed square with recessed guides and a rail locator."""

    width_mm = DEFAULT_WIDTH_MM
    jaw_width_mm = DEFAULT_JAW_WIDTH_MM
    guide_spacing_mm = DEFAULT_GUIDE_SPACING_MM
    rail_channel_offset_mm = DEFAULT_RAIL_CHANNEL_OFFSET_MM
    rail_slot_width_mm = DEFAULT_RAIL_SLOT_WIDTH_MM
    dovetail_clearance_mm = DEFAULT_DOVETAIL_CLEARANCE_MM

    def build(self):
        locator_left_mm, locator_neck_mm, locator_right_mm = self._locator_limits()
        base_left_mm = JAW_READY_RIGHT_MM - self.jaw_width_mm
        base_right_mm = locator_right_mm + BASE_OUTER_SUPPORT_MM
        stations = _guide_stations(self.jaw_width_mm, self.guide_spacing_mm)
        base = self._build_square_plate(base_left_mm, base_right_mm)
        spans = self._rib_spans(
            base_left_mm, base_right_mm, stations,
            locator_left_mm, locator_right_mm,
        )
        base = _reinforce_underside(
            base, -BASE_THICKNESS_MM, self.width_mm, spans, spans[2],
        )
        base = self._cut_dovetail_slots(base, stations)
        return self._add_rail_locator(
            base, locator_left_mm, locator_neck_mm, locator_right_mm,
        )

    def _build_square_plate(self, left_mm, right_mm):
        return Box(
            right_mm - left_mm, self.width_mm,
            BASE_THICKNESS_MM, anchor=Anchor.BOTTOM,
        ).chamfer(EDGE_CHAMFER_MM, edges=Edges.VERTICAL).at(
            x=(left_mm + right_mm) / 2,
            y=-self.width_mm / 2, z=-BASE_THICKNESS_MM,
        )

    def _rib_spans(self, left_mm, right_mm, stations,
                   locator_left_mm, locator_right_mm):
        first_mm, second_mm = stations
        return (
            (left_mm + RIB_END_INSET_MM, first_mm - BASE_GUIDE_LAND_HALF_MM),
            (first_mm + BASE_GUIDE_LAND_HALF_MM,
             second_mm - BASE_GUIDE_LAND_HALF_MM),
            (second_mm + BASE_GUIDE_LAND_HALF_MM,
             locator_left_mm - LOCATOR_INNER_LAND_MM),
            (locator_right_mm + LOCATOR_OUTER_LAND_MM,
             right_mm - RIB_END_INSET_MM),
        )

    def _cut_dovetail_slots(self, base, stations):
        for station_x_mm in stations:
            socket = _dovetail_prism(
                "Through dovetail groove", station_x_mm, -self.width_mm / 2,
                self.width_mm + GUIDE_END_EXTENSION_MM,
                clearance_mm=self.dovetail_clearance_mm,
                floor_clearance_mm=GUIDE_FLOOR_CLEARANCE_MM,
                entry_radius_mm=GUIDE_ENTRY_RADIUS_MM,
            )
            base = base - socket
        return base

    def _locator_limits(self):
        left_mm = self.rail_channel_offset_mm + RAIL_SHIFT_X_MM
        neck_mm = left_mm + REFERENCE_LIP_SETBACK_MM + LOCATOR_LIP_CLEARANCE_MM
        right_mm = (
            left_mm + REFERENCE_LIP_SETBACK_MM + self.rail_slot_width_mm
            - LOCATOR_OPPOSITE_CLEARANCE_MM
        )
        return left_mm, neck_mm, right_mm

    def _add_rail_locator(self, base, left_mm, neck_mm, right_mm):
        # The 45-degree transition clears the lip and reaches the inner wall.
        foot = self._locator_section(
            "Locator neck", neck_mm, right_mm, -LOCATOR_JOIN_MM,
        )
        base = base + foot.extrude(LOCATOR_RAMP_START_MM + LOCATOR_JOIN_MM)
        ramp_start = self._locator_section(
            "Locator ramp start", neck_mm, right_mm, LOCATOR_RAMP_START_MM,
        )
        ramp_end = self._locator_section(
            "Locator ramp end", left_mm, right_mm, LOCATOR_RAMP_END_MM,
        )
        base = base + Loft([ramp_start, ramp_end])
        bearing = self._locator_section(
            "Locator bearing face", left_mm, right_mm, LOCATOR_RAMP_END_MM,
        )
        return base + bearing.extrude(LOCATOR_HEIGHT_MM - LOCATOR_RAMP_END_MM)

    def _locator_section(self, name, left_mm, right_mm, z_mm):
        rear_mm = -self.width_mm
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
    """Sliding jaw with two male dovetails underneath."""

    width_mm = DEFAULT_WIDTH_MM
    jaw_width_mm = DEFAULT_JAW_WIDTH_MM
    guide_spacing_mm = DEFAULT_GUIDE_SPACING_MM

    def build(self):
        # Ready: plate edges align; the grip face is set back from the rail.
        jaw = Box(
            self.jaw_width_mm, self.width_mm, JAW_THICKNESS_MM,
            anchor=Anchor.BOTTOM,
        ).chamfer(EDGE_CHAMFER_MM, edges=Edges.VERTICAL).at(
            x=JAW_READY_RIGHT_MM - self.jaw_width_mm / 2,
            y=-self.width_mm / 2, z=JAW_BOTTOM_CLEARANCE_MM,
        )
        stations = _guide_stations(self.jaw_width_mm, self.guide_spacing_mm)
        spans = self._rib_spans(stations)
        jaw = _reinforce_underside(
            jaw, JAW_BOTTOM_CLEARANCE_MM, self.width_mm, spans, spans[1],
        )
        return self._add_dovetail_keys(jaw, stations)

    def _rib_spans(self, stations):
        first_mm, second_mm = stations
        return (
            (JAW_READY_RIGHT_MM - self.jaw_width_mm + RIB_END_INSET_MM,
             first_mm - JAW_KEY_LAND_HALF_MM),
            (first_mm + JAW_KEY_LAND_HALF_MM,
             second_mm - JAW_KEY_LAND_HALF_MM),
            (second_mm + JAW_KEY_LAND_HALF_MM,
             JAW_READY_RIGHT_MM - JAW_GRIP_WALL_MM),
        )

    def _add_dovetail_keys(self, jaw, stations):
        for station_x_mm in stations:
            key = _dovetail_prism(
                "Downward dovetail key", station_x_mm, -self.width_mm / 2,
                self.width_mm + GUIDE_END_EXTENSION_MM,
            )
            key = key & self._key_end_envelope(station_x_mm)
            # Break the upright end-side edges without changing the guide section.
            key = key.chamfer(JAW_KEY_SIDE_CHAMFER_MM, edges=Edges.VERTICAL,
                              tangent_chain=True)
            jaw = jaw + key
        return jaw

    def _key_end_envelope(self, station_x_mm):
        # End faces parallel to the jaw edges, independent of the guide angle.
        rear_mm = -self.width_mm + JAW_KEY_END_INSET_MM
        front_mm = -JAW_KEY_END_INSET_MM
        foot_mm = -GUIDE_DEPTH_MM
        lead_mm = JAW_KEY_LEAD_IN_MM
        with Sketch(
            "Square ends with insertion bevels",
            plane=Plane.YZ,
            origin=(station_x_mm, 0, 0),
        ) as section:
            Polygon2D([
                (rear_mm, foot_mm + lead_mm),
                (rear_mm + lead_mm, foot_mm),
                (front_mm - lead_mm, foot_mm),
                (front_mm, foot_mm + lead_mm),
                (front_mm, 2 * GUIDE_TOOL_EXTENSION_MM),
                (rear_mm, 2 * GUIDE_TOOL_EXTENSION_MM),
            ])
        return section.extrude(self.jaw_width_mm, dir=Direction.BOTH)


def _guide_stations(jaw_width_mm, guide_spacing_mm):
    """Shared guide centres: symmetric about the fixed design bias."""
    center_mm = RAIL_SHIFT_X_MM - jaw_width_mm / 2 - GUIDE_CENTER_BIAS_MM
    return (center_mm - guide_spacing_mm / 2,
            center_mm + guide_spacing_mm / 2)


def _dovetail_prism(name, station_x_mm, center_y_mm, length_mm,
                    clearance_mm=0, floor_clearance_mm=0, entry_radius_mm=0):
    """Constant section with straight neck, rounded shoulders and foot."""
    depth_mm = GUIDE_DEPTH_MM + floor_clearance_mm
    neck_half_mm = GUIDE_MOUTH_WIDTH_MM / 2 + clearance_mm
    foot_half_mm = neck_half_mm + (
        depth_mm - GUIDE_NECK_DEPTH_MM
    ) * GUIDE_FLANK_SLOPE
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
    with Sketch(
        name,
        plane=Plane.XZ,
        origin=(station_x_mm, center_y_mm, 0),
        rotation=(0, 0, -GUIDE_ANGLE_DEG),
    ) as section:
        Path2D(outline)
    return section.extrude(length_mm, dir=Direction.BOTH)


def _reinforce_underside(plate, face_z_mm, width_mm, recess_spans, cross_span):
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
    recess_count = cadmath.floor(
        (width_mm - 2 * RIB_RECESS_END_OFFSET_MM) / RIB_PITCH_MM
    ) + 1
    first_y_mm = -width_mm / 2 - (recess_count - 1) * RIB_PITCH_MM / 2
    for left_mm, right_mm in recess_spans:
        with Sketch(
            "Rounded rib recess",
            plane=Plane.YZ,
            origin=((left_mm + right_mm) / 2, first_y_mm, web_z_mm),
        ) as section:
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
            recess, count=recess_count,
            spacing=RIB_PITCH_MM, direction=Axis.Y,
        )
    return _add_cross_ribs(plate, web_z_mm, width_mm, cross_span)


def _add_cross_ribs(plate, web_z_mm, width_mm, span):
    """Join two constant-section tapered ribs into the web and end walls."""
    left_mm, right_mm = span
    run_x_mm = right_mm - left_mm
    run_y_mm = width_mm - 2 * RIB_END_INSET_MM
    run_ratio = run_y_mm / run_x_mm
    angle_deg = cadmath.atan(run_ratio)
    length_mm = run_x_mm * cadmath.sqrt(1 + run_ratio * run_ratio)
    foot_half_mm = RIB_FOOT_WIDTH_MM / 2
    crest_half_mm = RIB_CREST_WIDTH_MM / 2
    shoulder_half_mm = crest_half_mm + RIB_TOP_CHAMFER_MM
    flange_half_mm = foot_half_mm + RIB_ROOT_RADIUS_MM + RIB_JOIN_MM

    # The small flange overlaps the web, so the R1 transitions are
    # concave root fillets rather than rounded unsupported rib feet.
    for rib_angle_deg in (-angle_deg, angle_deg):
        plane = Plane.YZ.rotate(z=rib_angle_deg).move(
            x=(left_mm + right_mm) / 2, y=-width_mm / 2, z=web_z_mm,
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
