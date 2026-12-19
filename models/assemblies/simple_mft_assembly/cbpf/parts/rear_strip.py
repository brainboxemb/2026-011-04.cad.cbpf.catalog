from mft_wood_fence_parts import MFTWoodFenceStrip
from mft_wood_fence_assembly import WOOD, REAR_LENGTH_MM

model = MFTWoodFenceStrip.with_material(WOOD)(length_mm=REAR_LENGTH_MM)
