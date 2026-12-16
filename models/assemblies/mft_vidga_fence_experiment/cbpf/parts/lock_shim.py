"""Standalone VIDGA Lock Shim review."""
from mft_vidga_hardware import MFTVidgaLockShim
from mft_vidga_materials import PETG

model = MFTVidgaLockShim.with_material(PETG)()
