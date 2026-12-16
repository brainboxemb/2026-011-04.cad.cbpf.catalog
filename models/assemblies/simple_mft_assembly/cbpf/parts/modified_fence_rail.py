"""Standalone Modified Fence Rail using the assembly's component definition."""
from mounting_rail_m8 import MountingRailM8, RailFinish
from mft_materials import STEEL

model = MountingRailM8.with_material(STEEL)(length_mm=1000, finish=RailFinish.LOW_END)
