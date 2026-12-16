"""Individual bottom support, with its flat side on the print bed."""
from mft_vidga_bottom_bracket import MFTVidgaBottomBracket
from mft_vidga_materials import PETG

model = MFTVidgaBottomBracket.with_material(PETG)()
model.at(z=30, rotation=(0, -90, 0))
