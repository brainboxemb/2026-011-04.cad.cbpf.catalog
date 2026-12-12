# Star Knob — second-stage verification

| Check | Expected result | Acceptance |
| --- | --- | --- |
| SK-01 | Single closed solid; X ±27, Y ±25.141025641, Z 0–35 mm | 0.0001 mm |
| SK-02 | R14 stem to Z=16.165246825; R27 outer head with 103.375831632° total surviving sweep | Existing cylinder geometry limits |
| SK-03 | Six R17 relief axes, equally spaced on R39 | 0.0001 mm |
| SK-04 | Remaining volume 43298.590321057 mm³ | 0.05 mm³ |
| SK-05 | One revolve, one extrusion cut, one circular feature pattern | Exact command counts |
| SK-06 | Saved head, crown, relief radius, inner radius and extrusion edits; restore nominal | Same geometry limits |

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
