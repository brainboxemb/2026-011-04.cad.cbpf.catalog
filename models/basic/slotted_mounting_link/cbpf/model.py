from cbpf import *

# Geometric draft only. CBPF #304 tracks the missing native curve offset.
# Replace the derived-width rim sketch with the actual offset before acceptance.
base_width_mm = 20
base_height_mm = 8
tower_height_mm = 20
slot_centers_mm = 14
tower_spacing_mm = 18
slot_width_mm = 6
rim_offset_mm = 2
rim_height_mm = 11
bore_diameter_mm = 14

tower_x = slot_centers_mm + tower_spacing_mm

with Sketch("Base outline", plane=Plane.XY) as base_outline:
    SlotCenterToCenter2D((0, 0), (tower_x, 0), base_width_mm)

base = base_outline.extrude(base_height_mm)

with Sketch("Tower", plane=base.top) as tower:
    Circle2D(d=base_width_mm).move(x=tower_x)

body = base + tower.extrude(tower_height_mm - base_height_mm)

# This closed profile gives the nominal rim geometry but is not a native offset.
with Sketch("Rim envelope (draft)", plane=base.top) as rim:
    SlotCenterToCenter2D(
        (0, 0), (slot_centers_mm, 0), slot_width_mm + 2 * rim_offset_mm
    )

body = body + rim.extrude(rim_height_mm - base_height_mm)

with Sketch("Slot opening", plane=Plane.XY, offset=rim_height_mm) as slot:
    SlotCenterToCenter2D((0, 0), (slot_centers_mm, 0), slot_width_mm)

body = body - slot.extrude(-rim_height_mm)

with Sketch("Tower bore", plane=Plane.XY, offset=tower_height_mm) as bore:
    Circle2D(d=bore_diameter_mm).move(x=tower_x)

body = body - bore.extrude(-tower_height_mm)

body = body.with_appearance("#FFD21A")
