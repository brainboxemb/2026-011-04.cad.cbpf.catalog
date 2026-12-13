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

## Lettering reference

The original OpenSCAD `text(size=5, font="Arial:style=Bold", halign="center", valign="center")` resolves to Arimo Bold on the local reference host. Independent OpenSCAD 2021.01 extrusions of the individual letters give a 4.77769 mm capital height. Their left-aligned baseline-to-centered shifts are −2.071239 mm (L), −2.448729 mm (R), and −2.33437 mm in Y. The original extrusion enters the clamp by 0.6 mm.

Read the installed Arimo Bold 1.33 and Liberation Sans Bold 2.10 TrueType outlines with FontTools. Both fonts have the same L and R outline areas and bounds at the matched capital height. This is a glyph-specific local reference check, not a claim that every Arial installation uses the same outlines. The exact quadratic outline areas are 6.7609583662 mm² for L and 12.3332140834 mm² for R. OpenSCAD's faceted letter meshes have 6.7609266713 and 12.3320478907 mm³ at 1 mm thickness. The exact independent engraved volumes are 2645.4745926738833 mm³ and 2637.683068429354 mm³. Retain the 0.01 mm³ acceptance limit. The CBPF candidate uses Liberation Sans Bold and the matched baseline conversion; the managed CAD runtime must demonstrate that the font is available. If absent, do not silently substitute another font or relax the geometric checks.

## Provisional portable lettering review

Run 49088564341 rejected Liberation Sans Bold as unavailable in the pinned managed runtime. The exact font target above remains open in [runtime issue #54](https://github.com/brainboxemb/docker.cad.solidcraft/issues/54); no dependency changed. The right clamp also had four upward-facing planar faces after machining, so its engraving must be made on the original block's unique top before the lower reliefs. The left clamp uses the reflected body and is marked after reflection, preserving the normal letter orientation.

For visual review only, use the already supported DejaVu Sans Bold 2.37, with the same cap height and depth. Its independent outline areas at 4.77769 mm capital height are 7.900672695915435 mm² and 13.364237681059377 mm². The advance-centered baseline offsets are −2.0880393336 mm and −2.5232475318 mm relative to the original nominal letter center. This intentionally changes the glyph contours, not the mechanical dimensions. The candidate volume targets are 2644.7907640760595 mm³ (L) and 2637.064454270787 mm³ (R). Keep the 0.01 mm³ limit, depth and editable tests. Do not mark the source-matched font requirement accepted on the strength of this alternative; owner review must select it or adopt the exact font runtime.

## Independent source mesh cross-check

OpenSCAD 2021.01 local exports of each clamp were also checked individually. All four meshes are single watertight solids with the nominal clamp bounds.

| Source mesh | Volume (mm³) |
|---|---:|
| Left, unengraved | 2649.891862 |
| Left, engraved | 2645.835306 |
| Right, unengraved | 2645.443400 |
| Right, engraved | 2638.044167 |

These faceted mesh values are distinct from the independent exact-solid targets above. The two engraved volumes sum to the original clamp pair's 5283.8803 mm³.

The provisional candidate passed both nominal and edited engraving checks in run 49088786603. Measured volumes: left 2644.790763 mm³, right 2637.064453 mm³. Neither original glyph parity nor owner visual approval is implied.
