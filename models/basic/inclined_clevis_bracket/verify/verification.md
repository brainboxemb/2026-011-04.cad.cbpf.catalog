# Inclined Clevis Bracket verification

One closed part with a 62 × 24 × 8 mm plate at X ±31, Y ±12 and Z 0–8.
The pin axis is at Y=24, Z=27. The front is at Y=-12. Ear centers are X ±11; each ear is 6 mm
wide. The gap is 16 mm and the outside width is 28 mm.
The nominal envelope is 62 × 46 × 37 mm.

The independently calculated ear cross-sectional area is 781.6601736001
mm². In a local coordinate measured from the pin toward the front (-Y), the arc joins the tangents from (Y,Z)=(12,8)
and (36,14), passing through (-10,27). The chord polygon area is
618.1268829015 mm² and the circular segment sweep is 3.20615165187 radians.

The volume is the plate minus two Ø9 holes plus two ears. Each ear
adds 6 times the cross-sectional area, plus 157.3659960222 mm³ of exposed
boss volume, minus the Ø8 pin bore and 134.8092416677 mm³ of small bore
outside the pin bore. These latter volumes are independent integrals of
the circular chord width times the exposed or cut length along Y.
The total is 19707.97378265769 mm³. Nominal CAD tolerances are 0.01 mm
and 0.05 mm³; these are not manufacturing tolerances.

Verify the nominal dimensions, volume, closure, plate bores and yellow
appearance. Edit the base width to 64 and mounting hole diameter to 10
and compare the resulting geometry with independent volume changes.
Inspect both ear profiles and the connected small bores directly; native
access, boundary checks and changed-state save/reopen remain pending.
No independent STEP reference or physical load rating is available.

## Additional bore edits

For pin radius R and small bore radius a, the material removed by each
small bore outside the pin opening is the integral from -a to a of
2 sqrt(a²-z²) × (23 - sqrt(R²-z²)) dz, where z is relative to the pin axis.
At a=1.5, R=4.5 this is 131.2169406521 mm³; at a=2, R=4 it is
240.3852445087 mm³. Changing the pin diameter to 9 mm therefore removes
153.0366233018 mm³ of additional material in total, including the shorter
small bores. Changing the small bore diameter to 4 mm removes
211.1520056820 mm³. The corresponding tests start independently from the
nominal saved model. These are volume checks, not direct access checks.

## Mounting plate sketch

The plate sketch is centered on the XY origin. One Ø9 circle at X=22.5
is mirrored about the Y axis. Extrude the material region containing the
origin by 8 mm. Check both bores after editing the original circle offset
from 22.5 to 23 mm; the volume must remain unchanged.

## Ear and boss construction

The first ear spans X=8 to X=14. The outer profile and Ø8 bore are drawn
in one sketch. The boss extends 13–24 mm inward from the front plane
(Y=-12), corresponding to Y=1 to 12, with an 11 mm length. The Ø3 bore
starts at the exposed end (Y=1) and reaches the pin center (Y=24),
a 23 mm cut. Mirror the applied ear extrusion, boss extrusion and bore
cut over the central YZ plane. The second ear is not independently drawn.
The nominal geometry is expected to remain unchanged; verify this rather
than adjust the volume expectation. The ear sketch is on the central YZ plane. The boss and bore sketches
are on the front XZ plane at Y=-12. Use the S0189 extrusion start offsets
to keep the sketches on those reference planes. Nominal and saved-edit
verification of this construction is required before activation.

## Orientation correction

The plate remains centered on XY, with its front at Y=-12. The arms
rise toward positive Y, reaching the pin center at Y=24. This is a
change to the authored sketch coordinates and signed extrusion extents,
not a camera adjustment or a final body rotation. The standard preview
camera is restored. The nominal oriented bounds are X ±31, Y -12 to 34,
and Z 0 to 37. The volume and all relative dimensions are unchanged.
The orientation is inferred from the maintainer's thumbnail comparison;
check the generated default view against the reference.
