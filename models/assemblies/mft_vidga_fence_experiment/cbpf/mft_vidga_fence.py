"""Direct-seated fence with integral T-heads and screwless wedge locks."""
from cbpf import *
from vidga_rail import VidgaRail
from mft_vidga_bottom_bracket import (
    MFTVidgaBottomBracket, RAIL_CENTER_MM, M8_CENTER_Z_MM, SPINE_MM,
    HEAD_TOP_MM,
)
from mft_vidga_hardware import MFTVidgaTurnKey, MFTVidgaForkWedge, MFTVidgaLockShim
from mft_vidga_materials import ALUMINIUM, PETG, STEEL

FENCE_LENGTH_MM = 1000
FIRST_STATION_MM = 208.9
STATION_SPACING_MM = 250


@assembly
class MFTVidgaFenceExperiment:
    """The lower rail mouth remains accessible without raising the fence."""

    worktop_thickness_mm = 18

    def build(self):
        h = self.worktop_thickness_mm
        VidgaRail.with_material(ALUMINIUM).instance(
            name="VIDGA rail", length_mm=FENCE_LENGTH_MM,
        ).at(y=RAIL_CENTER_MM, z=h, rotation=(0, 0, -90))
        for i in range(3):
            x = FIRST_STATION_MM + i*STATION_SPACING_MM
            MFTVidgaBottomBracket.with_material(PETG).instance(
                name=f"Bottom bracket {i+1}", worktop_thickness_mm=h,
            ).at(x=x)
            MFTVidgaLockShim.with_material(PETG).instance(
                name=f"VIDGA lock shim {i+1}",
            ).at(x=x, y=RAIL_CENTER_MM, z=h+HEAD_TOP_MM)
            MFTVidgaTurnKey.with_material(STEEL).instance(
                name=f"M8 turn key {i+1}",
            ).at(x=x, z=M8_CENTER_Z_MM)
            MFTVidgaForkWedge.with_material(PETG).instance(
                name=f"M8 fork wedge {i+1}",
            ).at(x=x, y=SPINE_MM, z=M8_CENTER_Z_MM)
