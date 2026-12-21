"""Standalone tube-interface Edge Coupler."""
from hub75_coupler_appearance import SOURCE_RED
from hub75_edge_tube_components import EdgeCouplerTubeReceiver

model = EdgeCouplerTubeReceiver(reference_pattern=False).with_appearance(SOURCE_RED)
