from cbpf import *
import bathroom_gap_shelf as shelf

gap_mm = Parameter("gap_mm", 100)
overlap_mm = Parameter("overlap_mm", 20)
drop_mm = Parameter("drop_mm", 100)
bracket_width_mm = Parameter("bracket_width_mm", 18)
clearance_mm = Parameter("clearance_mm", 1)
insert_diameter_mm = Parameter("insert_diameter_mm", 5.6)
insert_depth_mm = Parameter("insert_depth_mm", 8)
shelf_length_mm = Parameter("shelf_length_mm", 180)
board_thickness_mm = Parameter("board_thickness_mm", 12)
bracket_spacing_mm = Parameter("bracket_spacing_mm", 130)

model = shelf.BathroomGapShelf(
    gap_mm=gap_mm,
    overlap_mm=overlap_mm,
    drop_mm=drop_mm,
    bracket_width_mm=bracket_width_mm,
    clearance_mm=clearance_mm,
    insert_diameter_mm=insert_diameter_mm,
    insert_depth_mm=insert_depth_mm,
    shelf_length_mm=shelf_length_mm,
    board_thickness_mm=board_thickness_mm,
    bracket_spacing_mm=bracket_spacing_mm,
)
