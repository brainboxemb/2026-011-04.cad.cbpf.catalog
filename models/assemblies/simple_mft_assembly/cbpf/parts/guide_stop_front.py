from mft_wood_fence_parts import MFTWoodGuideStop, GuideStopSide
from mft_wood_fence_assembly import GUIDE_PETG

model = MFTWoodGuideStop.with_material(GUIDE_PETG)(side=GuideStopSide.FRONT)
