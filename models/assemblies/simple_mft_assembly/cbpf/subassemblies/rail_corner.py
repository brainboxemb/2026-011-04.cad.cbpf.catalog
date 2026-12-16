"""Native two-rail MFT corner with one length-driven linked rail definition."""
from cbpf import Material, assembly

from mounting_rail_m8 import MountingRailM8, PROFILE_WIDTH_MM
from mft_rail_corner_bracket import MFTRailCornerBracket
from mft_rail_corner_insert import MFTRailCornerInsert

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
# World Z=0 is the worktop underside. Local rail X becomes vertical.
RAIL_CENTER_Z_MM = -PROFILE_WIDTH_MM / 2
BRACKET_FOOT_MM = 6
INSERT_END_CLEARANCE_MM = 0.2
BRACKET_Z_MM = -PROFILE_WIDTH_MM - BRACKET_FOOT_MM
INSERT_Z_MM = -PROFILE_WIDTH_MM + INSERT_END_CLEARANCE_MM


@assembly
class MFTRailCornerAssembly:
    """Install two linked outward-facing rails at the common inside corner."""

    rail_length_mm = 150

    def build(self):
        """Place both rails, the support bracket and the separate insert."""
        rail = MountingRailM8.with_material(STEEL)
        # Local +Y is the pattern direction; +Z is the C-opening.
        # Both rail starts lie at the common inside corner.
        rail.instance(
            name="X rail", length_mm=self.rail_length_mm,
        ).at(z=RAIL_CENTER_Z_MM, rotation=(0, 90, -90))
        rail.instance(
            name="Y rail", length_mm=self.rail_length_mm,
        ).at(z=RAIL_CENTER_Z_MM, rotation=(0, -90, 0))

        # Accepted CBPF bracket/insert use local bottom Z=0.
        MFTRailCornerBracket.with_material(PETG).instance(
            name="Corner bracket", foot_thickness_mm=BRACKET_FOOT_MM,
        ).at(z=BRACKET_Z_MM)
        MFTRailCornerInsert.with_material(PETG).instance(
            name="Corner insert",
        ).at(z=INSERT_Z_MM)


model = MFTRailCornerAssembly()
