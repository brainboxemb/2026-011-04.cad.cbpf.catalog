# Star Knob — third-stage verification

| Check | Expected result | Acceptance |
| --- | --- | --- |
| SK-01 | Single closed solid; X ±27, Y ±25.141025641, Z 0–35 mm | 0.0001 mm |
| SK-02 | R14 straight stem from Z1 to Z14.165246825; R27 outer head with 103.375831632° total surviving sweep | Existing cylinder geometry limits |
| SK-03 | Six R17 relief axes, equally spaced on R39 | 0.0001 mm |
| SK-04 | Remaining volume 41762.777833078 mm³ | 0.05 mm³ |
| SK-05 | One revolve, one extrusion cut, one circular feature pattern, one blind hole, one fillet and one chamfer | Exact command counts |
| SK-06 | Saved head diameter, crown radius, stem diameter, head rim height, relief radius, inner radius, extrusion, bore diameter/depth and finishing edits; restore nominal | Same geometry limits |

The independent blank volume uses two cylinders and the spherical cap.
For one relief, integrate the variable head thickness over the overlap of
the R27 head disk and the R17 cutter disk at center distance 39 mm.
The radial integral is analytical; Simpson quadrature in angle uses
2048 intervals and independently checks convergence at 1024. Multiply by
six; the cutters do not overlap or touch the stem. The nominal removed
volume is 6556.765091537 mm³ from the blank of 49855.355412594 mm³.
The exact outer cylindrical area and six relief axes are checked again
after each saved edit and the nominal restoration. No finished-part
STEP or manufacturing acceptance claim.

The axial blind bore is R5 × 20 mm with an accessible flat floor. The 118° drill point is not supported by the current public Hole contract. The concave R2 shoulder adds 77.918938415061 mm³; the 1 mm lower outside bevel removes 42.935099599061 mm³; the bore removes 1570.796326794897 mm³. These are independent analytical checks. The edit test also checks the bevel cone area and apex, the stem cylindrical interval, and blind-floor ray. The provisional bevel size is taken from the earlier drawing, not the latest screenshot.

The maintainer accepted this verified geometry as the current catalog example for DEV integration. The flat floor and coordinate selections remain provisional until CBPF #967 (drill point), #968 (bottom face/datum selection), #972 (named revolve edges) and #957 (crown arc) are resolved. This is not a finished tutorial or manufacturing reference.

## Luxury variant — qualification in progress

The supplied screenshot calls for rounded vertical grip junctions and a rounded upper perimeter, retaining the lower grip edge, stem and bore. R2 on both is a provisional design choice, not a dimension extracted from the screenshot. The standard variant retains its original independent analytical contract and all 12 edit transactions.

The independent luxury reference (manual [CadQuery 2.8.0 calculation](reference/luxury_reference.py), not a new CI dependency) constructs six individual relief cuts, selects the twelve vertical junctions and the upper boundary of the spherical crown, and creates the two R2 blends independently. Reference bounds are X ±27, Y ±24.8846168, Z 0–35 mm. An initial nonadaptive volume evaluation was 41628.647765 mm³. Adaptive evaluation at relative 1e-4, 1e-6, 1e-8 and 1e-10 gives 41629.294880, 41629.367322, 41629.367850, 41629.367913 mm³, respectively. Use the converged value; the existing 0.05 mm³ limit is unchanged. SolidCraft CI 49002204522 measured 41629.299111 mm³, one closed body and bounds within 0.0001 mm. Its volume differs from the converged reference by 0.068802 mm³, whereas the coarse adaptive result differs from the observed measurement by 0.004232 mm³. Numerical integration precision is a possible cause, not a confirmed diagnosis. Do not copy the candidate measurement or weaken the limit. The luxury variant is not qualified until the discrepancy is explained and remaining bore, surface, radius edits and drawing checks pass.

## Technical drawing

The standard drawing passed CI 49001806662 after replacing arbitrary point picks with a radial pick inside the surviving head arc (away from the circular seam) and two genuine profile junction corners. The exported PNG and sheet inspection show measured Ø54 and 16 mm, four views and an A4 sheet at 1:1. Other dimensions are explicitly nominal notes, not associative measurements. The original drawing failed on nonvertex points and then a seam with four adjacent edges. The revised sheet places the top view above the front for third-angle projection and explicitly removes default manufacturing tolerances/material/mass assumptions. Verify the revised sheet and separate luxury drawing before accepting the PR.
