"""Standalone M8 Quarter-turn Key review."""
from mft_vidga_hardware import MFTVidgaTurnKey
from mft_vidga_materials import STEEL

model = MFTVidgaTurnKey.with_material(STEEL)()
