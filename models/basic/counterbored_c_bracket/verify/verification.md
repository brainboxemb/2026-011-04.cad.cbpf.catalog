# Counterbored C-Bracket verification

The independent reference is the dimensioned drawing supplied by the
maintainer on 2027-01-01. X is symmetric, negative Y points toward the open front,
and the base is at Z=0. Dimensions are millimeters.

## Nominal geometry

- Central body: X ±58, Y ±72, Z 0–120.
- Front opening: Y -72 to 24, Z 48 to 88.
- Rear bevel: Y 52 to 72, Z 90 to 120.
- Upper front corner bevels: begin at Y=-37, end at X ±33 and Y=-72.
  The lower jaw remains rectangular in plan. This interpretation is
  based on the isometric image and must be confirmed.
- Mounting ears: centers X ±100, Y=0, radius 42, Z 0–32.
  Each has a straight section 42 long, a semicircular end and a Ø42 bore.
- Common bore at X=0, Y=-30: Ø32 in Z 0–48 and 88–98.
  The upper counterbore is Ø54 in Z 98–120.

The envelope is 284 × 144 × 120. There must be one closed solid.

## Independent volume

The central C section has area
144 × 120 - 96 × 40 - 20 × 30 / 2 = 13140 mm².
Multiply by width 116 and subtract both upper front corner prisms:
2 × 25 × 35 / 2 × 32 = 28000 mm³.

Each mounting ear adds (42 × 84 + π × 42² / 2 - π × 21²) × 32.
Subtract the coaxial bore π × 16² × (48 + 32), then the counterbore
annulus π × (27² - 16²) × 22.

Total: 1713669.080356144 mm³. Nominal CAD tolerances are 0.01 mm and
0.05 mm³, not manufacturing tolerances.

## Saved parameter edits

Independently edit mounting diameter, mounting pitch, coaxial bore
diameter, counterbore diameter and counterbore depth from nominal.
Check the volume deltas and both mirrored mounting bore locations.
Verify the nominal cylindrical surfaces and accessible axes. Source
quality, section inspection and CAD results remain to be reviewed.
No independent STEP or physical load rating is available.

## Construction update — 2027-01-01

The maintainer supplied two more screenshots and the initial video
sequence. The XY base is a center-point slot with one circle and its
sketch mirror. The side section uses two rectangles in one YZ sketch,
sharing the front edge. The extrusion selects only the C-shaped region.
The base and side-section extrusion overlap inside the central body;
the union has the same independently calculated volume as before.
The later bevels and bore order remain provisional.

The first candidate run 53159646785 refused an applied feature mirror
before producing geometry. The initial construction has now been replaced
by the requested sketch mirror and base-first sequence. The shared-edge
rectangle region is not covered by the pinned documented nested-profile
guarantee; test this exact construction without changing the expectations.

## Completed tutorial sequence

The remaining steps are an unequal native chamfer, a top sketch with one
triangle and its sketch mirror, a single cut of both triangles, and a
CounterboreHole through both jaws. Keep the nominal dimensions and
volume. Run 53160569269 refused the earlier feature mirror; the new
construction removes that operation. Verify actual rear chamfer setback
ordering, shared-edge profile selection, both mirrored triangle regions,
and through-drilling across the gap. These are not established by the
public API descriptions alone.

## Authored orientation

The maintainer clarified that the original model needs a 180-degree
front-to-back reversal, not a 90-degree change of the longitudinal axis.
Keep the mounting slot along X and the side sketch on YZ. The opening
faces negative Y and the rear chamfer is at positive Y. The nominal bore
center is (0,-30). Preserve all relative dimensions, the default camera,
the original modeling sequence and the independently calculated volume.
The preceding 90-degree trial is superseded. The split coaxial wall
verification issue remains open.
