# Wooden fence and interchangeable guide spacers

The rear wooden strip is 1000 mm long, with its first 691.5 mm raised
12 mm above the nominal MDF surface and its last 308.5 mm flush.
The front fixed support is 250 mm long and flush with the MDF.
Both are 18 mm thick and attach to the existing steel C-rails using
the retained five rear and two front M8 bolts. The stop is unchanged.

Two identical loose wood spacers sit at X=414 mm and Y=±286.5 mm,
on the MDF-height seats. Each is 250 × 18 mm in plan. Its first 32.9 mm
forms a shoulder 12 mm above the bearing surface. The remaining
217.1 mm has the selected stock thickness (6, 12, 15, 18 or 22 mm).
The guide's left edge and both shoulder faces are at X=321.9 mm.

The installed and fence assembly default is 18 mm stock. The guide
bottom is at Z=36 mm for nominal 18 mm MDF and 18 mm stock. Both spacers
receive the same workpiece_thickness_mm parameter. The actual workpiece
is not included in this geometry review.

## Checks

Independent spacer volume is 4500 × thickness_mm + 7106.4 mm³.
All five thicknesses have individual part contracts. The complete
nominal assembly checks the two spacer placements and guide at the
selected elevation, including collision checks. Bounds tolerance is
0.01 mm and volume tolerance is 0.05 mm³. No physical fastening,
movement resistance, machine housing clearance, blade path or actual
stock thickness is proven by CAD. Secure the spacers against movement
and verify all clearances before use.
