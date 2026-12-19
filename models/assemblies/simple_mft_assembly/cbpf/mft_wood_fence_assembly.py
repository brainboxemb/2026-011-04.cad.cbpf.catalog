"""Model-local fence assemblies and their materials."""
from cbpf import *
from mft_wood_fence_parts import (
    MFTWoodFenceStrip, MFTWoodFenceStop, MFTWoodStopScrew,
    MFTWoodRailBolt, MFTWoodRailNut, MFTWoodGuideStop, mounting_stations,
    WoodStripStyle, GuideStopSide,
    GUIDE_STOP_HEAD_WIDTH_MM, GUIDE_STOP_END_LIP_WIDTH_MM,
    STOP_WIDTH_MM, STRIP_THICKNESS_MM,
)
import mft_dimensions as d

WOOD = Material("Wood (reference)", density_g_cm3=0.65, color="#C8985A")
GUIDE_PETG = Material("PETG guide stop prototype", density_g_cm3=1.27, color="#287CBA")
STOP_PETG = Material("PETG stop prototype", density_g_cm3=1.27, color="#287CBA")
HARDWARE = Material("Steel hardware (reference)", density_g_cm3=7.85, color="#9EA6AA")

REAR_START_X_MM = -370
GUIDE_LEFT_X_MM = d.GUIDE_CENTER_X_MM-d.FESTOOL_WIDTH_MM/2
LOW_START_X_MM = GUIDE_LEFT_X_MM-GUIDE_STOP_HEAD_WIDTH_MM+GUIDE_STOP_END_LIP_WIDTH_MM
LOW_END_X_MM = d.GUIDE_CENTER_X_MM+d.FESTOOL_WIDTH_MM/2-5
LOW_LENGTH_MM = LOW_END_X_MM-LOW_START_X_MM
REAR_END_X_MM = GUIDE_LEFT_X_MM-GUIDE_STOP_HEAD_WIDTH_MM-0.5
REAR_LENGTH_MM = REAR_END_X_MM-REAR_START_X_MM
STOP_X_MM = REAR_END_X_MM-STOP_WIDTH_MM/2


@assembly
class MFTWoodStopAssembly:
    """Stop and nominal clamp screw, in the tightened review position."""

    def build(self):
        MFTWoodFenceStop.with_material(STOP_PETG).instance(name="Stop block").at()
        MFTWoodStopScrew.with_material(HARDWARE).instance(name="M6 clamp screw").at()


@assembly
class MFTWoodFenceAssembly:
    """Bolt wooden strips to the existing outward-facing steel rails."""

    worktop_thickness_mm = 18

    def build(self):
        edge = d.WORKTOP_DEPTH_MM/2
        board_center_y = edge+STRIP_THICKNESS_MM/2
        # Three plain boards; the high fence runs almost to the guide.
        self._board("Rear fence", REAR_START_X_MM, REAR_LENGTH_MM,
                    WoodStripStyle.FENCE, board_center_y, 1)
        for label, outward, side in (
            ("Rear", 1, GuideStopSide.REAR),
            ("Front", -1, GuideStopSide.FRONT),
        ):
            y = outward*board_center_y
            style = WoodStripStyle.BEARING if outward == 1 else WoodStripStyle.BEARING_FRONT
            self._board(f"{label} bearing", LOW_START_X_MM, LOW_LENGTH_MM,
                        style, y, outward)
            MFTWoodGuideStop.with_material(GUIDE_PETG).instance(
                name=f"{label} guide stop", side=side).at(
                    x=GUIDE_LEFT_X_MM, y=outward*(edge+STRIP_THICKNESS_MM),
                    z=self.worktop_thickness_mm)
        # Tightened stop at the rightmost fully supported position.
        MFTWoodStopAssembly.instance(name="Adjustable stop").at(
            x=STOP_X_MM, y=board_center_y+0.25, z=self.worktop_thickness_mm)

    def _board(self, label, start_x, length_mm, style, center_y, sign):
        center_x = start_x+length_mm/2
        rotation = (0, 0, 0 if sign == 1 else 180)
        MFTWoodFenceStrip.with_material(WOOD).instance(
            name=label, length_mm=length_mm,
            worktop_thickness_mm=self.worktop_thickness_mm,
            style=style).at(x=center_x, y=center_y, rotation=rotation)
        for index, station in enumerate(mounting_stations(length_mm, style), 1):
            x = center_x+sign*station
            MFTWoodRailBolt.with_material(HARDWARE).instance(
                name=f"{label} M8 bolt {index}").at(
                    x=x, y=center_y, rotation=rotation)
            MFTWoodRailNut.with_material(HARDWARE).instance(
                name=f"{label} M8 channel nut {index}").at(
                    x=x, y=center_y, rotation=rotation)
