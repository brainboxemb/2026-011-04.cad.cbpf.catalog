"""Model-local fence assemblies and their materials."""
from cbpf import *
from mft_wood_fence_parts import MFTWoodFenceStrip, MFTWoodFenceStop, MFTWoodStopScrew, WoodStripStyle
import mft_dimensions as d

WOOD = Material("Wood (reference)", density_g_cm3=0.65, color="#C8985A")
STOP_PETG = Material("PETG stop prototype", density_g_cm3=1.27, color="#287CBA")
HARDWARE = Material("Steel hardware (reference)", density_g_cm3=7.85, color="#9EA6AA")

FRONT_LENGTH_MM = 200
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
    """Mount wooden strips directly against the two long MDF edges."""

    worktop_thickness_mm = 18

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
                           x=left+FRONT_LENGTH_MM/2, y=-edge-9, rotation=(0, 0, 180))
        # Shift the saddle rearward by half the sliding clearance to seat
        # the front jaw against the strip when the screw is tightened.
        MFTWoodStopAssembly.instance(name="Adjustable stop").at(
            x=STOP_X_MM, y=edge+9+0.25, z=self.worktop_thickness_mm)
