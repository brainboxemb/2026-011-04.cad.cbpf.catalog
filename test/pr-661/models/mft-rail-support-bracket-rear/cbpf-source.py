"""Rear M8 support across the right-extension seam."""
from cbpf import Material
from mft_rail_support_bracket import MFTRailSupportBracket, SupportSide

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
model = MFTRailSupportBracket.with_material(PETG)(fixing_x_mm=90, side=SupportSide.REAR)
