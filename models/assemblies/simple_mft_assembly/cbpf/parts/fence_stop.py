"""Standalone Fence Stop using the assembly's component definition."""
from mft_fence_stop_assembly import MFTFenceStop
from mft_fence_stop_assembly import STOP_PETG

model = MFTFenceStop.with_material(STOP_PETG)()
model.at(z=24, rotation=(180, 0, 0))
