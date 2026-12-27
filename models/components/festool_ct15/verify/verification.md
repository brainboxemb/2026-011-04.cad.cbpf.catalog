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

The dimensional tolerance is 0.01 mm for checking the modeled geometry, not a physical measurement accuracy claim. The volume tolerance is 0.1 mm³. Nominal volumes were independently calculated from planar section areas defined by the dimensions above. For a rounded rectangle of width W, depth D and radius R, the area is W×D − (4−π)R². For the lid the sections change at local Z=1.4, 2.5, 4.5, 5.9, 7.3 and 10.4 mm. The grip section is a capsule with 190 mm overall length and 24 mm width. Intersections with the lid and surround are counted only once. The latch seat is removed from the relevant lid sections. The frame uses a through-opening of 351 × 237 mm and retains the original shallow notch. The latch remains a rounded solid envelope.

## Physical verification

Measure the actual grip length, depth, transverse section and underside curvature, the two finger openings, the height relative to the lid and the available clearance below. Check lid edges, hinge, latch and surrounding frame. The physical grip is curved underneath; the current solid grip is only a simplified envelope. The photo also shows molded side cutouts, corner screw seats, hinge hardware, ribbing and internal tool holders that are not modeled. No fit, load, or collision-free movement is established by the CAD checks. Do not design a final clamp using these estimates alone.
