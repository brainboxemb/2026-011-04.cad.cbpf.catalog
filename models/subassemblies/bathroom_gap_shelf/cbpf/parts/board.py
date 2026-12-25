from cbpf import *
import bathroom_gap_shelf as shelf

gap_mm = Parameter("gap_mm", 100)
overlap_mm = Parameter("overlap_mm", 20)
clearance_mm = Parameter("clearance_mm", 1)
shelf_length_mm = Parameter("shelf_length_mm", 180)
board_thickness_mm = Parameter("board_thickness_mm", 12)
bracket_spacing_mm = Parameter("bracket_spacing_mm", 130)

model = shelf.BathroomShelfBoard(
    gap_mm=gap_mm,
    overlap_mm=overlap_mm,
    clearance_mm=clearance_mm,
    shelf_length_mm=shelf_length_mm,
    board_thickness_mm=board_thickness_mm,
    bracket_spacing_mm=bracket_spacing_mm,
)
