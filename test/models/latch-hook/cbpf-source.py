"""Standalone presentation of the reusable latch keeper."""
from cbpf import Material
from latch_hook import LatchHook

GALVANIZED_STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#B7BDC2")

model = LatchHook().with_material(GALVANIZED_STEEL)
