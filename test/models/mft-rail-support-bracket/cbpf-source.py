"""Standalone right-extension support concept."""

from cbpf import Material
from mft_rail_support_bracket import MFTRailSupportBracket

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
model = MFTRailSupportBracket().with_material(PETG)
