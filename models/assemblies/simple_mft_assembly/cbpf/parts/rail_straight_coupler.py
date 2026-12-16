"""Standalone Rail Straight Coupler using the assembly's component definition."""
from mft_rail_straight_coupler import MFTRailStraightCoupler
from mft_materials import PETG

model = MFTRailStraightCoupler.with_material(PETG)()
