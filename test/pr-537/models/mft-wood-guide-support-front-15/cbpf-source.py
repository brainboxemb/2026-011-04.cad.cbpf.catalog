from mft_wood_fence_parts import MFTWoodGuideSupport, GuideSupportSide
from mft_wood_fence_assembly import GUIDE_PETG

model = MFTWoodGuideSupport.with_material(GUIDE_PETG)(thickness_mm=15, side=GuideSupportSide.FRONT)
