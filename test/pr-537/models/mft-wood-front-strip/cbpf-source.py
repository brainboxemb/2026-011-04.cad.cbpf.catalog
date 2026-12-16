from mft_wood_fence_parts import MFTWoodFenceStrip, WoodStripStyle
from mft_wood_fence_assembly import WOOD

model = MFTWoodFenceStrip.with_material(WOOD)(length_mm=200, style=WoodStripStyle.FRONT)
