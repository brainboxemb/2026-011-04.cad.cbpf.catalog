"""Standalone Right Extension using the assembly's component definition."""
from mft_right_extension import SimpleMFTRightExtension
from mft_materials import MDF

model = SimpleMFTRightExtension.with_material(MDF)()
