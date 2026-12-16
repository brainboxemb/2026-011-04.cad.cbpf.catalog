"""Standalone Fence Stop Thumb Screw using the assembly's component definition."""
from mft_fence_stop_assembly import MFTFenceStopScrew
from mft_materials import STEEL

model = MFTFenceStopScrew.with_material(STEEL)()
