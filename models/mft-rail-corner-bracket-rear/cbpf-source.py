"""Rear handed configuration of the M8 corner support."""
from cbpf import Material
from mft_rail_corner_bracket import MFTRailCornerBracket, CornerSide

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
model = MFTRailCornerBracket.with_material(PETG)(side=CornerSide.REAR)
