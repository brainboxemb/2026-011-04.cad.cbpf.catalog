"""Standalone MFT Worktop (805 mm) using the assembly's component definition."""
from simple_mft import SimpleMFT
from mft_materials import MDF

model = SimpleMFT.with_material(MDF)(width_mm=805, depth_mm=555, thickness_mm=18, hole_pitch_mm=76)
