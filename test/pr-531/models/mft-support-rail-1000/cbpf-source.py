"""Standalone Support Rail (1000 mm) using the assembly's component definition."""
from mounting_rail_m8 import MountingRailM8
from mft_materials import STEEL

model = MountingRailM8.with_material(STEEL)(length_mm=1000)
