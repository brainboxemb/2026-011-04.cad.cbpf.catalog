"""Standalone native tube with the selected aluminium material."""
from hub75_frame_tube_10mm import Hub75FrameTube10mm
from hub75_frame_tube_materials import ALUMINIUM

model = Hub75FrameTube10mm().with_material(ALUMINIUM)
