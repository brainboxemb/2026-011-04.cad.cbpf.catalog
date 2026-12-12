"""Standalone tube-interface Corner Coupler."""
from hub75_coupler_appearance import SOURCE_RED
from hub75_corner_tube_components import CornerCouplerTubeReceiver

model = CornerCouplerTubeReceiver(right=False, reference_pattern=False).with_appearance(SOURCE_RED)
