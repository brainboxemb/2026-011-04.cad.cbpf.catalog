"""Standalone Fence Back Support using the assembly's component definition."""
from mft_fence_back_support import MFTFenceBackSupport
from mft_materials import PETG

model = MFTFenceBackSupport.with_material(PETG)()
model.at(z=12, rotation=(-90, 0, 0))
