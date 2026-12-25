from cbpf import *

gap_mm = 100
overlap_mm = 20
length_mm = 180
thickness_mm = 8
drop_mm = 60
clearance_mm = 1
ROOT_RADIUS_MM = 3

# X points from the wall towards the vanity.
# Z=0 is the vanity top; the lower stop reaches its side.
with Sketch("Clamping section", plane=Plane.XZ) as section:
    Path2D([
        Start(0, -drop_mm),
        Right(gap_mm - clearance_mm, name="Lower underside"),
        Up(thickness_mm, name="Vanity contact"),
        Left(gap_mm - clearance_mm - thickness_mm, name="Lower stop"),
        Up(drop_mm - thickness_mm, radius=ROOT_RADIUS_MM, name="Inner wall"),
        Right(gap_mm + overlap_mm - thickness_mm,
              radius=ROOT_RADIUS_MM, name="Shelf underside"),
        Up(thickness_mm, name="Shelf edge"),
        Left(gap_mm + overlap_mm, name="Shelf top"),
        Close(name="Wall contact"),
    ])

model = section.extrude(length_mm, dir=Direction.BOTH, name="BathroomGapShelf")
