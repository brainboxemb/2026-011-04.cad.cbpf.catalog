# Festool CT 15 upper housing — verification

The three reference components represent the upper frame, lid with integral carrying handle, and separate green latch. The initial OpenSCAD dimensions were estimated from photographs. The current model refines the plan proportions from the supplied top view. No actual product dimension is verified. The product reference exposes no editable dimensions in the saved document; update the reference constants after measuring the real CT 15.

## Photo-based revision

The first build reproduced the OpenSCAD v0.1 plan dimensions. Comparison with the supplied near-top photograph `20771-3587212.webp` showed that the handle opening was too small, the grip was too narrow and the latch was on the wrong side of the centre.

The photograph is 1200 × 1030 pixels. Approximate intersections of the straight outer top edges are (107,42), (1092,51), (1164,930), (48,968), in clockwise order. A planar projective transformation maps these points to the four corners of the provisional 405 × 300 mm frame. The dimensions below are rounded design estimates; the transformation does not correct lens distortion, raised surfaces or the uncertainty of the frame dimensions.

| Feature | OpenSCAD v0.1 (mm) | Approximate photo result (mm) | Current CAD (mm) |
| --- | ---: | ---: | ---: |
| Lid width | 332 | 345–351 | 350 |
| Handle opening | 142 × 91 | 164 × 115 | 165 × 115 |
| Handle centre X | -28 | -46 | -45 |
| Handle centre Y | -5 | approximately -2 | 0 |
| Handle surround outer size | 160 × 109 | 201 × 136 | 200 × 135 |
| Continuous grip outline | 124 × 16 plus end blocks | 190 × 24 | 190 × 24 |
| Latch outline | 46 × 35 | 61 × 41 | 60 × 40 |
| Latch centre X | +52 | -47 | -45 |

The lid depth remains 236 mm. The assumed 0.5 mm per-side lid clearance is a modeling choice, not a measured gap. The grip top is placed level with the surround, and the latch is seated near the height of the rim as seen in the photos. The 9 mm grip thickness and other vertical dimensions remain provisional. The floor of the original simplified frame is removed because the real assembly has open areas and separate tool holders beneath the lid. Those holders and ribs are not modeled.

## CAD checks

| Check | Expected result | Method |
| --- | --- | --- |
| Upper frame | 405 × 300 × 34 mm; one closed solid | Native body bounds and volume |
| Closed lid | 350 × 236 mm; bottom Z=28.5 mm; surround and grip top Z=38.9 mm | Native body bounds and volume |
| Latch | 60 × 40 × 5 mm; separate closed solid; bottom Z=31 mm | Native body bounds and volume |
| Body count | Three closed solids | Native body measurements |
| Product parameters | None | Native parameter table |

The dimensional tolerance is 0.01 mm for checking the modeled geometry, not a physical measurement accuracy claim. The volume tolerance is 0.1 mm³. Nominal volumes were independently calculated from planar section areas defined by the dimensions above. For a rounded rectangle of width W, depth D and radius R, the area is W×D − (4−π)R². For the lid the sections change at local Z=1.4, 2.5, 4.5, 5.9, 7.3 and 10.4 mm. The grip section is a capsule with 190 mm overall length and 24 mm width. Intersections with the lid and surround are counted only once. The latch seat is removed from the relevant lid sections. The frame uses a through-opening of 351 × 237 mm. The previous single shallow notch is replaced by the two front cord slots and recessed rear anchor described below. The latch remains a rounded solid envelope.

## Hose-retaining cord interface

The additional photos `foto_01.webp`, `foto_02.webp` and `foto_03.webp` show two elastic cord strands across the closed lid. The cord runs front to rear on the side opposite the handle offset. The hinge-side edge contains a recessed anchor pocket with two circular openings. The opposite edge has two open slots with a central projecting tab. The photos also show hardware beneath the hinge-side edge.

The front slot positions were estimated using the existing projective correction of `20771-3587212.webp`. In that image the inner slot ends are approximately (690,890) to (729,890) and (790,890) to (830,890), giving X ranges +26 to +40 and +63 to +77 mm. The rear pocket edges are approximately (669,45) and (811,47), giving X +24 to +83 mm; the inner edge is near Y=+135 mm. The shared strand pitch and all vertical dimensions below are provisional.

| Feature | Trial CAD value |
| --- | ---: |
| Cord path centre X | +52 mm |
| Strand pitch | 36 mm (X=+34, +70 mm) |
| Front slot width and inward depth | 14 × 18 mm each, R3 |
| Front slot vertical depth from frame top | 22 mm |
| Central tab width and relief depth | 22 mm; 6 mm setback from front edge |
| Rear pocket width and inward depth | 58 × 15 mm, R3 |
| Rear pocket vertical depth | 14 mm |
| Rear anchor passage diameter | 10 mm each; provisional vertical through-passages |

The actual passage direction, cord diameter, anchor mechanism, tab strength and vertical dimensions cannot be determined from the photographs. The elastic itself is not modeled yet. The model is a reference for interference and layout, not a reproduction of the molded attachment.

The independent frame volume check uses the uncut ring volume 1,295,082.86491 mm³, minus the following three non-overlapping removed volumes:

- Front guides and central setback: [2 × (14 × 18 − (2 − π/2) × 3²) + 22 × 6] × 22 = 13,822.03535 mm³.
- Rear anchor pocket: [58 × 15 − (2 − π/2) × 3²] × 14 = 12,125.92034 mm³.
- Two anchor passage envelopes below the pocket floor: 2 × π × 5² × 20 = 3,141.59265 mm³.

Expected remaining frame volume: 1,265,993.31657 mm³. Review the front and rear snapshots against the source photographs, separately from the numerical build checks.

## Physical verification

Measure the actual grip length, depth, transverse section and underside curvature, the two finger openings, the height relative to the lid and the available clearance below. Check lid edges, hinge, latch and surrounding frame. Measure the cord centre and strand spacing, front slots and tab, rear pocket and the actual anchor passage including its direction. The physical grip is curved underneath; the current solid grip is only a simplified envelope. The photo also shows molded side cutouts, corner screw seats, hinge hardware, ribbing and internal tool holders that are not modeled. No fit, load, or collision-free movement is established by the CAD checks. Do not design a final clamp using these estimates alone.
