from cbpf import *
import bathroom_shelf_wedges as wedges

gap_mm = Parameter("gap_mm", 100)
drop_mm = Parameter("drop_mm", 120)
bracket_width_mm = Parameter("bracket_width_mm", 18)

model = wedges.BathroomShelfCabinetWedge(
    gap_mm=gap_mm,
    drop_mm=drop_mm,
    bracket_width_mm=bracket_width_mm,
)
