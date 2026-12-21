"""Plain right Corner Coupler."""
from hub75_coupler_appearance import SOURCE_RED
from hub75_corner_coupler import CornerCoupler

model = CornerCoupler(right=True).with_appearance(SOURCE_RED)
