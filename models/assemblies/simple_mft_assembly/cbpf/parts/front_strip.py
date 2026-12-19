from mft_wood_fence_parts import MFTWoodFenceStrip, WoodStripStyle
from mft_wood_fence_assembly import WOOD, LOW_LENGTH_MM

model = MFTWoodFenceStrip.with_material(WOOD)(length_mm=LOW_LENGTH_MM, style=WoodStripStyle.BEARING_FRONT)
