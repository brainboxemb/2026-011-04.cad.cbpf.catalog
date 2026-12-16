from mft_wood_fence_parts import MFTWoodFenceStrip, WoodStripStyle
from mft_wood_fence_assembly import WOOD

model = MFTWoodFenceStrip.with_material(WOOD)(length_mm=250, style=WoodStripStyle.FRONT)
