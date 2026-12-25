from cbpf import *
import bathroom_gap_shelf as shelf

gap_mm = Parameter("gap_mm", 100)
overlap_mm = Parameter("overlap_mm", 20)
drop_mm = Parameter("drop_mm", 100)
bracket_width_mm = Parameter("bracket_width_mm", 18)
clearance_mm = Parameter("clearance_mm", 1)
pilot_diameter_mm = Parameter("pilot_diameter_mm", 2.8)
pilot_depth_mm = Parameter("pilot_depth_mm", 12)

model = shelf.BathroomShelfBracket(
    gap_mm=gap_mm,
    overlap_mm=overlap_mm,
    drop_mm=drop_mm,
    bracket_width_mm=bracket_width_mm,
    clearance_mm=clearance_mm,
    pilot_diameter_mm=pilot_diameter_mm,
    pilot_depth_mm=pilot_depth_mm,
)
