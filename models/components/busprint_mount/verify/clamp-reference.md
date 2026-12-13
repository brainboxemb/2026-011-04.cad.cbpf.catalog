# Clamp mechanical checkpoint (before engraving)

The source describes a 9 × 31 × 11 mm outside block, a Ø10 PCB ear
and connecting bridge from Z=4. It has base relief to Z=2.05,
two Ø7.6 clearance pockets to Z=4.05 and a PCB seat from Z=4 to 5.75.
The Ø3.5 outer bores span Z=4.05..11; the PCB bore spans Z=5.75..11.
Coordinates are relative to the PCB end, not the global assembly origin.

The right seat ends at X=+0.1. The left starts at X=0; in the reflected
right-hand frame it ends at X=0. Preserve this difference pending review.

Independent volume reference: intersect the source geometry with horizontal
sections between its Z transition levels. Use rectangle/circle Boolean
areas, not measured candidate output. Multiply each area by its interval
height and sum. Circle polygons used for this calculation have 32768
segments; the resulting area error is below the 0.01 mm³ volume limit.

| Z interval (mm) | Right area (mm²) | Left area (mm²) |
|---|---:|---:|
| 0–2.05 | 48.600000 | 48.600000 |
| 2.05–4 | 189.464371 | 189.464371 |
| 4–4.05 | 187.540955 | 189.464371 |
| 4.05–5.75 | 257.197745 | 259.757745 |
| 5.75–11 | 329.406526 | 329.406526 |
| Volume (mm³) | 2645.082997 | 2649.531168 |

Check one closed solid, bounds X ±9, Y ±15.5, Z 0..11, and the three
bore axes and wall intervals at 0.0001 mm. Verify volume at 0.01 mm³.
These are explicitly unengraved intermediate targets, not acceptance of
the original finished clamps. L/R engraving and comparison remain open.
