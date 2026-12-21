"""Four support rails and their printed brackets."""
from cbpf import *
from mft_materials import STEEL, PETG
import mft_dimensions as d
from mounting_rail_m8 import MountingRailM8
from mft_rail_corner_bracket import MFTRailCornerBracket, CornerSide
from mft_rail_corner_insert import MFTRailCornerInsert
from mft_rail_support_bracket import MFTRailSupportBracket, SupportSide
from mft_rail_straight_coupler import MFTRailStraightCoupler


@assembly
class MFTSupportFrameAssembly:
    """Support frame with the worktop underside as its Z=0 datum."""

    def build(self):
        self._support_rails()
        self._left_corners()
        self._seam_supports()

    def _support_rails(self):
        """Install linked long rails and the separate left cross rail."""
        # Both long rails run along +X, with their C-openings facing out.
        rail = MountingRailM8.with_material(STEEL)
        rail.instance(
            name="Upper rail", length_mm=d.SUPPORT_LENGTH_MM,
        ).at(x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
             rotation=(0, -90, -90))
        rail.instance(
            name="Lower rail", length_mm=d.SUPPORT_LENGTH_MM,
        ).at(x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
             rotation=(0, 90, -90))
        # Both left sections start at the outer corners. Their equal
        # standard opening patterns meet at the middle, not at a corner.
        cross = rail.instance(
            name="Left rail lower", length_mm=d.LEFT_SECTION_LENGTH_MM,
        ).at(x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
             rotation=(0, -90, 0))
        cross.copy(name="Left rail upper").at(
            x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
            rotation=(180, 90, 0),
        )
        MFTRailStraightCoupler.with_material(PETG).instance(name="Left rail coupler").at(
            x=d.RAIL_START_X_MM, z=d.BRACKET_Z_MM,
        )

    def _left_corners(self):
        """Fit two brackets and two linked inserts at the rail intersections."""
        bracket = MFTRailCornerBracket.with_material(PETG)
        insert = MFTRailCornerInsert.with_material(PETG)
        bracket.instance(name="Lower left bracket", foot_thickness_mm=d.BRACKET_FOOT_MM,
                         fixing_x_mm=d.WORKTOP_INSERT_SIDE_OFFSET_MM-d.PROFILE_HEIGHT_MM,
                         fixing_y_mm=d.SEAM_FIXING_Y_MM).at(
            x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.BRACKET_Z_MM,
        )
        insert.instance(name="Lower left insert").at(
            x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.INSERT_Z_MM,
        )

        # Both corners now use the same standard hole positions.
        bracket.instance(
            name="Upper left bracket", foot_thickness_mm=d.BRACKET_FOOT_MM,
            fixing_x_mm=d.WORKTOP_INSERT_SIDE_OFFSET_MM-d.PROFILE_HEIGHT_MM,
            fixing_y_mm=d.SEAM_FIXING_Y_MM, side=CornerSide.REAR,
        ).at(x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.BRACKET_Z_MM, rotation=(0, 0, -90))
        insert.instance(name="Upper left insert").at(
            x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.INSERT_Z_MM, rotation=(0, 0, -90),
        )

    def _seam_supports(self):
        """Install two handed supports on the measured right-hand inserts."""
        start_x = d.RAIL_START_X_MM + d.SEAM_SUPPORT_START_MM
        end_x = start_x + d.SEAM_SUPPORT_LENGTH_MM
        bracket = MFTRailSupportBracket.with_material(PETG)
        bracket.instance(
            name="Lower seam support", length_mm=d.SEAM_SUPPORT_LENGTH_MM,
            foot_thickness_mm=d.BRACKET_FOOT_MM,
            fixing_x_mm=d.SEAM_FIXING_X_MM-start_x,
            fixing_y_mm=d.SEAM_FIXING_Y_MM,
        ).at(x=start_x, y=-d.RAIL_SIDE_Y_MM, z=d.BRACKET_Z_MM)
        bracket.instance(
            name="Upper seam support", length_mm=d.SEAM_SUPPORT_LENGTH_MM,
            foot_thickness_mm=d.BRACKET_FOOT_MM,
            fixing_x_mm=end_x-d.SEAM_FIXING_X_MM, side=SupportSide.REAR,
            fixing_y_mm=d.SEAM_FIXING_Y_MM,
        ).at(x=end_x, y=d.RAIL_SIDE_Y_MM, z=d.BRACKET_Z_MM,
             rotation=(0, 0, 180))
