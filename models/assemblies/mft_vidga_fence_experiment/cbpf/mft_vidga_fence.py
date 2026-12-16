"""Supported top fence and positive clamps in both rail channels."""
from cbpf import *
from vidga_rail import VidgaRail
from mft_vidga_bottom_bracket import (
    MFTVidgaBottomBracket, BRACKET_WIDTH_MM, RAIL_CENTER_MM,
    SEAT_MM, SPINE_MM, M8_CENTER_Z_MM,
)
from mft_vidga_hardware import (
    MFTVidgaM4Nut, MFTVidgaM4Screw, MFTVidgaM8Nut, MFTVidgaM8Screw,
    MFTVidgaSeatStrip,
)
from mft_vidga_materials import ALUMINIUM, PETG, STEEL

FENCE_LENGTH_MM = 1000
FIRST_STATION_MM = 208.9
STATION_SPACING_MM = 250
STATIONS_MM = tuple(FIRST_STATION_MM + i*STATION_SPACING_MM for i in range(3))


@assembly
class MFTVidgaFenceExperiment:
    """Aluminium rail, top support seats and three two-channel clamps."""

    worktop_thickness_mm = 18

    def build(self):
        h = self.worktop_thickness_mm
        VidgaRail.with_material(ALUMINIUM).instance(
            name="VIDGA rail", length_mm=FENCE_LENGTH_MM,
        ).at(y=RAIL_CENTER_MM, z=h+SEAT_MM, rotation=(0, 0, -90))
        self._mounting_stations(h)
        self._seat_strips(h)

    def _mounting_stations(self, h):
        for i, x in enumerate(STATIONS_MM, 1):
            MFTVidgaBottomBracket.with_material(PETG).instance(
                name=f"Bottom bracket {i}", worktop_thickness_mm=h,
            ).at(x=x)
            MFTVidgaM4Nut.with_material(STEEL).instance(
                name=f"VIDGA sliding nut {i}",
            ).at(x=x, y=RAIL_CENTER_MM, z=h+SEAT_MM+1.2+1.5)
            MFTVidgaM4Screw.with_material(STEEL).instance(
                name=f"VIDGA screw {i}",
            ).at(x=x, y=RAIL_CENTER_MM, z=h)
            MFTVidgaM8Nut.with_material(STEEL).instance(
                name=f"M8 sliding nut {i}",
            ).at(x=x, y=-4.25, z=M8_CENTER_Z_MM)
            MFTVidgaM8Screw.with_material(STEEL).instance(
                name=f"M8 flange screw {i}",
            ).at(x=x, y=SPINE_MM, z=M8_CENTER_Z_MM)

    def _seat_strips(self, h):
        """Fill the gaps between seats so the lower reference face is continuous."""
        starts = (0,) + tuple(x+BRACKET_WIDTH_MM/2 for x in STATIONS_MM)
        ends = tuple(x-BRACKET_WIDTH_MM/2 for x in STATIONS_MM) + (FENCE_LENGTH_MM,)
        for i, (start, end) in enumerate(zip(starts, ends, strict=True), 1):
            MFTVidgaSeatStrip.with_material(ALUMINIUM).instance(
                name=f"Seat strip {i}", length_mm=round(end-start, 3),
            ).at(x=(start+end)/2, y=RAIL_CENTER_MM, z=h+SEAT_MM/2)
