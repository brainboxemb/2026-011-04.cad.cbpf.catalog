"""Fixed nominal dimensions shared by the MFT assembly and its parts."""
from mounting_rail_m8 import (
    PROFILE_HEIGHT_MM, PROFILE_WIDTH_MM, THICKNESS_MM,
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
# Round holes 712.5 and 812.5 anchor the support across station 787.
SEAM_SUPPORT_START_MM = 700
SEAM_SUPPORT_LENGTH_MM = 125
# Measured interface from Change 0237; independent assembly checks verify
# the actual worktop and bracket axes coincide.
WORKTOP_INSERT_SIDE_OFFSET_MM = 52
WORKTOP_INSERT_END_OFFSET_MM = 136
SEAM_FIXING_X_MM = WORKTOP_WIDTH_MM / 2 - WORKTOP_INSERT_SIDE_OFFSET_MM
SEAM_FIXING_Y_MM = WORKTOP_INSERT_END_OFFSET_MM - PROFILE_HEIGHT_MM
INSERT_END_CLEARANCE_MM = 0.2
BRACKET_Z_MM = -PROFILE_WIDTH_MM - BRACKET_FOOT_MM
INSERT_Z_MM = -PROFILE_WIDTH_MM + INSERT_END_CLEARANCE_MM

# Nominal cut datum is the right edge of the measured guide section.
# Keep it 5 mm beyond the end of the metal support rails.
CUT_END_CLEARANCE_MM = 5
CUT_DATUM_X_MM = RAIL_START_X_MM + SUPPORT_LENGTH_MM + CUT_END_CLEARANCE_MM
GUIDE_LEFT_X_MM = CUT_DATUM_X_MM - FESTOOL_WIDTH_MM

LEFT_SECTION_LENGTH_MM = CROSS_LENGTH_MM / 2
LEFT_COUPLER_LENGTH_MM = 120
LEFT_COUPLER_WALL_MM = 5
LEFT_COUPLER_BEVEL_MM = 0.8


