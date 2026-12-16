"""Model-local fence assemblies and their materials."""
from cbpf import *
from mft_wood_fence_parts import (
    MFTWoodFenceStrip, MFTWoodFenceStop, MFTWoodStopScrew, WoodStripStyle,
    MFTWoodRailBolt, MFTWoodRailNut, MFTWoodGuideSpacer, mounting_stations,
    GUIDE_SHOULDER_LENGTH_MM,
)
import mft_dimensions as d

WOOD = Material("Wood (reference)", density_g_cm3=0.65, color="#C8985A")
SPACER_WOOD = Material("Wood spacer (reference)", density_g_cm3=0.65, color="#E5BC7C")
STOP_PETG = Material("PETG stop prototype", density_g_cm3=1.27, color="#287CBA")
HARDWARE = Material("Steel hardware (reference)", density_g_cm3=7.85, color="#9EA6AA")

FRONT_LENGTH_MM = 250
REAR_LENGTH_MM = d.SUPPORT_LENGTH_MM
STOP_X_MM = -100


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
    workpiece_thickness_mm = 18

    def build(self):
        left = -d.WORKTOP_WIDTH_MM/2
        edge = d.WORKTOP_DEPTH_MM/2
        strip = MFTWoodFenceStrip.with_material(WOOD)
        strip.instance(name="Rear wooden strip", length_mm=REAR_LENGTH_MM,
                       worktop_thickness_mm=self.worktop_thickness_mm).at(
                           x=left+REAR_LENGTH_MM/2, y=edge+9)
        strip.instance(name="Front wooden strip", length_mm=FRONT_LENGTH_MM,
                       style=WoodStripStyle.FRONT,
                       worktop_thickness_mm=self.worktop_thickness_mm).at(
                           x=d.GUIDE_CENTER_X_MM, y=-edge-9, rotation=(0, 0, 180))
        self._rail_fixings(left+REAR_LENGTH_MM/2, edge+9,
                           REAR_LENGTH_MM, WoodStripStyle.REAR, "Rear", 1)
        self._rail_fixings(d.GUIDE_CENTER_X_MM, -edge-9,
                           FRONT_LENGTH_MM, WoodStripStyle.FRONT, "Front", -1)
        # Identical rectangular offcuts; the fixed shoulders locate the guide.
        spacer = MFTWoodGuideSpacer.with_material(SPACER_WOOD)
        for label, y in (("Rear", edge+9), ("Front", -edge-9)):
            spacer.instance(name=f"{label} guide spacer",
                            thickness_mm=self.workpiece_thickness_mm).at(
                x=d.GUIDE_CENTER_X_MM+GUIDE_SHOULDER_LENGTH_MM/2,
                y=y, z=self.worktop_thickness_mm)
        # Shift the saddle rearward by half the sliding clearance to seat
        # the front jaw against the strip when the screw is tightened.
        MFTWoodStopAssembly.instance(name="Adjustable stop").at(
            x=STOP_X_MM, y=edge+9+0.25, z=self.worktop_thickness_mm)

    def _rail_fixings(self, center_x, center_y, length_mm, style, label, sign):
        """Install ordinary countersunk bolts and captured channel nuts."""
        for index, station in enumerate(mounting_stations(length_mm, style), 1):
            rotation = (0, 0, 0 if sign == 1 else 180)
            x = center_x+sign*station
            MFTWoodRailBolt.with_material(HARDWARE).instance(
                name=f"{label} M8 bolt {index}").at(
                    x=x, y=center_y, rotation=rotation)
            MFTWoodRailNut.with_material(HARDWARE).instance(
                name=f"{label} M8 channel nut {index}").at(
                    x=x, y=center_y, rotation=rotation)
