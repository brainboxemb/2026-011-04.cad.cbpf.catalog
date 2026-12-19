"""Printable sliding jaw."""

from cbpf import *
import guide_rail_square as square

width_mm = Parameter("width_mm", square.DEFAULT_WIDTH_MM)
jaw_width_mm = Parameter("jaw_width_mm", square.DEFAULT_JAW_WIDTH_MM)
guide_spacing_mm = Parameter("guide_spacing_mm", square.DEFAULT_GUIDE_SPACING_MM)

model = square.GuideRailSquareJaw(
    width_mm=width_mm,
    jaw_width_mm=jaw_width_mm,
    guide_spacing_mm=guide_spacing_mm,
)
