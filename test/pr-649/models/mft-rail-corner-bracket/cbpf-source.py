"""Front handed M8 corner support."""

from cbpf import Material
from mft_rail_corner_bracket import MFTRailCornerBracket

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")

model = MFTRailCornerBracket().with_material(PETG)
