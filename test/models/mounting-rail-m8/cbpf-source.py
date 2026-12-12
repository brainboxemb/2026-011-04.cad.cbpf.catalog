"""Standalone presentation of the length-driven reusable M8 mounting rail."""
from cbpf import Material
from mounting_rail_m8 import MountingRailM8

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")

model = MountingRailM8().with_material(STEEL)
