"""One square with Ready, Closed and Open configurations."""

from cbpf import *
import guide_rail_square as square

width_mm = Parameter("width_mm", square.DEFAULT_WIDTH_MM)
jaw_width_mm = Parameter("jaw_width_mm", square.DEFAULT_JAW_WIDTH_MM)
guide_spacing_mm = Parameter("guide_spacing_mm", square.DEFAULT_GUIDE_SPACING_MM)
rail_channel_offset_mm = Parameter("rail_channel_offset_mm", square.DEFAULT_RAIL_CHANNEL_OFFSET_MM)
rail_slot_width_mm = Parameter("rail_slot_width_mm", square.DEFAULT_RAIL_SLOT_WIDTH_MM)
dovetail_clearance_mm = Parameter("dovetail_clearance_mm", square.DEFAULT_DOVETAIL_CLEARANCE_MM)
slide_travel_mm = Parameter("slide_travel_mm", 0)

model = square.GuideRailSquare(
    width_mm=width_mm,
    jaw_width_mm=jaw_width_mm,
    guide_spacing_mm=guide_spacing_mm,
    rail_channel_offset_mm=rail_channel_offset_mm,
    rail_slot_width_mm=rail_slot_width_mm,
    dovetail_clearance_mm=dovetail_clearance_mm,
    slide_travel_mm=slide_travel_mm,
)

model.configure(
    active="Ready",
    columns=(slide_travel_mm,),
    rows={
        "Ready": (0,),
        "Closed": (-square.LOCK_TRAVEL_MM,),
        "Open": (square.OPEN_TRAVEL_MM,),
    },
)
model.with_exploded_view("Exploded", moves=[
    (model.child("Sliding Jaw"), (0, -55, 20)),
    (model.child("Reference Guide Rail"), (0, 0, 35)),
]).show_assembled()
