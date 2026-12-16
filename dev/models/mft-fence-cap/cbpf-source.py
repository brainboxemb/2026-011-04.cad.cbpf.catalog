"""Standalone Fence Cap using the assembly's component definition."""
from mft_fence_cap import MFTFenceCap
from mft_materials import PETG

model = MFTFenceCap.with_material(PETG)()
model.at(y=250, z=8, rotation=(180, 0, 0))
