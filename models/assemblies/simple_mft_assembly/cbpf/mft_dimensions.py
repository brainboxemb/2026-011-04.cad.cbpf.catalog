"""Fixed nominal dimensions shared by the MFT assembly and its parts."""
from mounting_rail_m8 import (
    PROFILE_HEIGHT_MM, PROFILE_WIDTH_MM, THICKNESS_MM,
    LOW_END_LENGTH_MM, LOW_END_HEIGHT_MM,
)
from models.components.guide_rail.cbpf.profiles import FESTOOL_WIDTH_MM

# Assembly layout: XY centered on the perforated worktop; underside Z=0.
WORKTOP_WIDTH_MM = 805
WORKTOP_DEPTH_MM = 555
WORKTOP_THICKNESS_MM = 18
DOG_PITCH_MM = 76
SUPPORT_LENGTH_MM = 1000

# Rail local Z is horizontal depth; local X becomes vertical when installed.
RAIL_START_X_MM = -WORKTOP_WIDTH_MM / 2 + PROFILE_HEIGHT_MM
RAIL_SIDE_Y_MM = WORKTOP_DEPTH_MM / 2 - PROFILE_HEIGHT_MM
RAIL_CENTER_Z_MM = -PROFILE_WIDTH_MM / 2
CROSS_LENGTH_MM = WORKTOP_DEPTH_MM - 2 * PROFILE_HEIGHT_MM

# Retain the accepted corner placements. The bracket has a 6 mm support
# foot below the rail; the insert has 0.2 mm bottom and top clearances.
BRACKET_FOOT_MM = 6
# Round holes 762.5 and 812.5 straddle the seam at rail station 787.
SEAM_SUPPORT_START_MM = 750
SEAM_SUPPORT_LENGTH_MM = 75
INSERT_END_CLEARANCE_MM = 0.2
BRACKET_Z_MM = -PROFILE_WIDTH_MM - BRACKET_FOOT_MM
INSERT_Z_MM = -PROFILE_WIDTH_MM + INSERT_END_CLEARANCE_MM

# Fence rests directly on the MDF. Fixed hooks grip the rear lip;
# the front lip remains available to the sliding stop.
# Keep the steel and cap inside the nominal guide's right edge.
# The real splinterguard and blade path must be checked separately.
GUIDE_CENTER_X_MM = 414
FENCE_RIGHT_SETBACK_MM = 5
FENCE_LENGTH_MM = 1000
FENCE_START_X_MM = GUIDE_CENTER_X_MM + FESTOOL_WIDTH_MM/2 - FENCE_RIGHT_SETBACK_MM - FENCE_LENGTH_MM
FENCE_OVERHANG_MM = -WORKTOP_WIDTH_MM/2 - FENCE_START_X_MM
FENCE_HIGH_LENGTH_MM = FENCE_LENGTH_MM - LOW_END_LENGTH_MM
FENCE_EDGE_Y_MM = WORKTOP_DEPTH_MM / 2
# Preserve the three existing lower-rail attachment axes.
FENCE_STATIONS_MM = tuple(station+FENCE_OVERHANG_MM for station in (112.5, 362.5, 612.5))
FENCE_CAP_INSERT_MM = 50
FENCE_CAP_HEIGHT_MM = 8
FENCE_CAP_BASE_WIDTH_MM = 21.6
FENCE_CAP_TONGUE_WIDTH_MM = 24.1
FENCE_CAP_TAPE_MM = 0.3
FENCE_CAP_BEND_CLEARANCE_Z_MM = 2.7
FENCE_CAP_CUT_CLEARANCE_MM = 0.1
FENCE_CAP_EDGE_BEVEL_MM = 0.4
FENCE_SADDLE_WIDTH_MM = 50
FENCE_SADDLE_WALL_MM = 12
FENCE_RIB_PROJECTION_MM = 8
FENCE_RIB_LAND_MM = 3
FENCE_HOOK_TOP_MM = 5
FENCE_HOOK_REACH_MM = 8.5
FENCE_HOOK_RETURN_MM = 4
FENCE_HOOK_DEPTH_MM = 4.5
FENCE_HOOK_UPPER_GAP_MM = 0.3
FENCE_HOOK_UNDER_MM = 1.6
FENCE_HOOK_INNER_MM = 6.4
FENCE_SLOT_RADIUS_MM = 4.25
FENCE_GUIDE_HEIGHT_MM = 14.5
FENCE_GUIDE_DEPTH_MM = 2.5
FENCE_GUIDE_LEAD_MM = 0.6
FENCE_NUT_RELIEF_WIDTH_MM = 18
FENCE_CHAMFER_MM = 0.8
FENCE_ADJUST_TRAVEL_MM = 6
FENCE_STOP_X_MM = -100

# The external back support reaches the steel, not the top of the cap.
FENCE_BACK_SUPPORT_WIDTH_MM = 100
FENCE_BACK_SUPPORT_END_GAP_MM = 5
FENCE_BACK_SUPPORT_BOLT_SPACING_MM = 50
FENCE_BACK_SUPPORT_NUT_RELIEF_MM = 24

# The guide section starts at its local X=0, not its center.
# Raised review pose: the actual workpiece/support is not modeled.
GUIDE_FENCE_LIFT_MM = 8.5

LEFT_SECTION_LENGTH_MM = CROSS_LENGTH_MM / 2
LEFT_COUPLER_LENGTH_MM = 120
LEFT_COUPLER_WALL_MM = 5
LEFT_COUPLER_BEVEL_MM = 0.8


