from cbpf import *
import bathroom_shelf_wedges as wedges

gap_mm = Parameter("gap_mm", 100)
overlap_mm = Parameter("overlap_mm", 20)
shelf_length_mm = Parameter("shelf_length_mm", 180)
board_thickness_mm = Parameter("board_thickness_mm", 7)
rim_height_mm = Parameter("rim_height_mm", 3)
rim_width_mm = Parameter("rim_width_mm", 2.5)
bracket_spacing_mm = Parameter("bracket_spacing_mm", 130)
bracket_width_mm = Parameter("bracket_width_mm", 18)

model = wedges.BathroomShelfAdjustableBoard(
    gap_mm=gap_mm,
    overlap_mm=overlap_mm,
    shelf_length_mm=shelf_length_mm,
    board_thickness_mm=board_thickness_mm,
    rim_height_mm=rim_height_mm,
    rim_width_mm=rim_width_mm,
    bracket_spacing_mm=bracket_spacing_mm,
    bracket_width_mm=bracket_width_mm,
)
