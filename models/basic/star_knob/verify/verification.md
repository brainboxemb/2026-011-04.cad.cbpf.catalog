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
