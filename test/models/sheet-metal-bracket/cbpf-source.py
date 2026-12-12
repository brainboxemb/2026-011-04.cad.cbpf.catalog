"""Native reconstruction of the retained SolidCraft sheet bracket."""
from cbpf import *

width_mm = 120
depth_mm = 60
thickness_mm = 2
bend_radius_mm = 2
k_factor = 0.44

long_flange_height_mm = 30
long_flange_angle_deg = 90
end_flange_height_mm = 20
end_flange_angle_deg = 60
hem_length_mm = 8

# Flat blank in XY, viewed from +Z before forming:
#
#     y=depth_mm / BACK (long flange, 90 deg)
#      +--------------------------------+
# LEFT |                                | RIGHT
# hem  |                                | end flange, 60 deg
#      +--------------------------------+ ---> +X
#    (0,0) / FRONT (long flange, 90 deg)  x=width_mm
#
# Start at the fixed lower-left datum. Apply the inside long flanges
# first, then the inclined end flange, then the inward return hem.
with Sketch("Base") as blank:
    Rectangle2D(width_mm, depth_mm).move(x=width_mm / 2, y=depth_mm / 2)

sheet = blank.sheet_metal(
    thickness=thickness_mm,
    bend_radius=bend_radius_mm,
    k_factor=k_factor,
    rule_name="Steel 2mm",
)

# Select each top edge by its physical direction on the current sheet.
# Native history retains the selected edge when blank dimensions change.
sheet = sheet.flange(
    edges=Edges.from_anchor(Anchor.TOP + Anchor.FRONT)
        + Edges.from_anchor(Anchor.TOP + Anchor.BACK),
    height=long_flange_height_mm,
    angle=long_flange_angle_deg,
    position="inside",
)
sheet = sheet.flange(
    edges=Anchor.TOP + Anchor.RIGHT,
    height=end_flange_height_mm,
    angle=end_flange_angle_deg,
    position="inside",
)
# Inherit the active native rule's hem gap, as in the original document.
model = sheet.hem(edges=Anchor.TOP + Anchor.LEFT, length=hem_length_mm)
