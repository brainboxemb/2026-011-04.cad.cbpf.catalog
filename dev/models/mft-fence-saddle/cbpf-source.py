"""Standalone Fence Saddle using the assembly's component definition."""
from mft_fence_saddle import MFTFenceSaddle
from mft_materials import PETG

model = MFTFenceSaddle.with_material(PETG)()
model.at(z=25, rotation=(0, -90, 0))
