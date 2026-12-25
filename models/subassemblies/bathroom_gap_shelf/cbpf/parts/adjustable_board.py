from cbpf import *
import bathroom_gap_shelf as shelf

gap_mm = Parameter("gap_mm", 100)
overlap_mm = Parameter("overlap_mm", 20)
clearance_mm = Parameter("clearance_mm", 1)
shelf_length_mm = Parameter("shelf_length_mm", 180)
board_thickness_mm = Parameter("board_thickness_mm", 4)
rim_height_mm = Parameter("rim_height_mm", 3)
rim_width_mm = Parameter("rim_width_mm", 2.5)
rib_depth_mm = Parameter("rib_depth_mm", 5)
rib_width_mm = Parameter("rib_width_mm", 3)
bracket_spacing_mm = Parameter("bracket_spacing_mm", 130)
bracket_width_mm = Parameter("bracket_width_mm", 18)

model = shelf.BathroomShelfBoard(
    gap_mm=gap_mm,
    overlap_mm=overlap_mm - 5,
    clearance_mm=clearance_mm,
    shelf_length_mm=shelf_length_mm,
    board_thickness_mm=board_thickness_mm,
    rim_height_mm=rim_height_mm,
    rim_width_mm=rim_width_mm,
    rib_depth_mm=rib_depth_mm,
    rib_width_mm=rib_width_mm,
    bracket_spacing_mm=bracket_spacing_mm,
    bracket_width_mm=bracket_width_mm,
)
