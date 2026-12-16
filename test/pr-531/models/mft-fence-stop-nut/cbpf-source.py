"""Standalone Fence Stop Square Nut using the assembly's component definition."""
from mft_fence_stop_assembly import MFTFenceStopNut
from mft_materials import STEEL

model = MFTFenceStopNut.with_material(STEEL)()
