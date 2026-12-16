"""Review the one-metre direct fence at the existing MFT rear mounting stations."""
from cbpf import *
from vidga_rail import VidgaRail
from mft_vidga_bottom_bracket import MFTVidgaBottomBracket
from mft_vidga_materials import ALUMINIUM, PETG

FENCE_LENGTH_MM = 1000
# From the accepted MFT fence datum and three existing side-rail bolt axes.
FIRST_STATION_MM = 208.9
STATION_SPACING_MM = 250


@assembly
class MFTVidgaFenceExperiment:
    """Rail and linked supports; no wooden backing or stop hardware."""

    worktop_thickness_mm = 18

    def build(self):
        VidgaRail.with_material(ALUMINIUM).instance(
            name="VIDGA rail", length_mm=FENCE_LENGTH_MM,
        ).at(y=7.5, z=self.worktop_thickness_mm, rotation=(0, 0, -90))
        bracket = MFTVidgaBottomBracket.with_material(PETG).instance(
            name="Bottom bracket 1", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=FIRST_STATION_MM)
        bracket.copy(name="Bottom bracket 2").at(x=FIRST_STATION_MM + STATION_SPACING_MM)
        bracket.copy(name="Bottom bracket 3").at(x=FIRST_STATION_MM + 2 * STATION_SPACING_MM)


model = MFTVidgaFenceExperiment()
