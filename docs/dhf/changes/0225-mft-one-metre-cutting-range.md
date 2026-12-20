# Change 0225 — Use practical timber sizes and a one-metre MFT cutting range

| Field | Value |
| --- | --- |
| Status | CAD delivery accepted on MAIN, 19 December 2026; physical prototype checks open |
| Author | Catalog development |
| Decision | Maintainer requests 800 × 18 × 65 mm fence and two 200 × 18 × 45 mm low boards; overhang permitted |
| Issue | #535 — wooden MFT fence |
| Base | `8ee1befd9f25e6cb9e0493a8d713a6e17c7ccecd` |
| Dependency | CBPF S159, SolidCraft 0.61.0 |
| Related | Changes 0204, 0216, 0224; promoted baseline #611 |

## Summary
Use three rectangular boards with whole-millimetre cutting dimensions. Move the guide so the stop can locate a nominal one-metre workpiece. Keep the low supports and steel rails clear of the nominal cut datum. Adapt the printed stop to the taller fence.

## Problem
The former board lengths were derived from the guide and printed locator. They are awkward to cut, and the guide sits too far left for a one-metre workpiece.

## Behaviour and layout

| Previous | Intended |
| --- | --- |
| Rear fence 675.4 × 18 × 57 mm | 800 × 18 × 65 mm |
| Two low boards 193.2 × 18 × 45 mm | Two 200 × 18 × 45 mm boards |
| Fence projection 12 mm | 20 mm; matching adjustable stop |
| Guide right edge X=506.1 mm | Nominal cutting-edge datum X=620.5 mm, 5 mm beyond steel rail ends |

The 1000 mm work surface remains X=-402.5..597.5. The rail ends at X=615.5. Locate the guide's measured right edge at X=620.5 and retain its 184.2 mm width. Extend the rear board 17 mm left of the worktop so a fully supported 40 mm stop can locate a right-facing workpiece end at X=-379.5. The resulting nominal distance is 1000 mm. The low boards sit at X=415.3..615.3, leaving 5.2 mm before the cut datum. Widen the printed guide locator upright from 16 to 23 mm, keeping its 44 mm horizontal arm, to retain the end registration lip on the 200 mm board. These positions are design decisions for review, not measured saw clearances.

## Requirements and verification

| ID | Requirement | Independent verification |
| --- | --- | --- |
| R1 | Three specified board sizes, worktop and support frame unchanged | Standalone and assembled bounds within 0.01 mm; analytically derived bore volumes within 0.05 mm³; retained independent worktop, rail and corner checks |
| R2 | Nominal 1000 mm from the right face of a fully supported leftmost 40 mm stop to the measured guide right edge | Verify fence left edge -419.5, guide right edge 620.5, stop width 40; separate nominal metal-end margin 5 mm and wood-end margin 5.2 mm. No physical saw clearance claim |
| R3 | 20 mm high fence projection, matching stop and rear M6 screw | Check stop slot, cap and screw geometry, placement and interference; retain existing dimensional limits |
| R4 | Low boards flush with the worktop and handed guide stops register against the board end and guide side | Check 200 mm bounds, 67 × 16 × 59 mm stops, unchanged 44 mm arm, chamfers, screw holes, lateral contact and stock-height edits at 6/18/22 mm |
| R5 | Hardware avoids support brackets; existing assembly and public targets remain | Full 36-body nominal and five-edit checks, zero unintended interference, existing reference comparison with explicitly documented guide translation, unchanged exploded presentation, exact TEST images |

## Out of scope
Physical saw/blade envelope, kerf calibration, loaded strength, new owners, library or CI architecture changes, MAIN promotion and repository cleanup.

## Rollout
1. Reserve this change and select only the existing Simple MFT owner for full TEST verification.
2. Update dimensions, stop geometry, mounting stations, independent expectations and descriptions.
3. Build the 22 existing MFT targets; inspect nominal and exploded images.
4. After review, integrate through the normal merge policy and verify DEV.

## Risks and rollback
The measured guide edge is a nominal cut datum, not a confirmed blade path. Do not approve manufacture before physical blade, guide support, mounting and workpiece checks. Preserve the immutable historical STEP and the previous accepted design. Revert through the normal integration policy if checks fail.

## Open checks
- [x] Independent geometry, parameter edits and interference.
- [x] TEST visual review and permanent DEV delivery.
- [x] MAIN promotion, permanent MAIN build and publication.
- [ ] Actual saw/blade clearance and calibrated cut position.

## First candidate and correction

Run [50506687468](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50506687468) generated 22 targets; 21 passed and the complete MFT failed. The nominal assembly check found 8.657142857 mm³ overlap between the longer rear board and the retained upper-left corner insert, which projects 0.25 mm beyond the rail. The CAD batch took 80.08 s and the pipeline 100.38 s. No verification limit was changed. Add a Ø16 mm, 1 mm deep recess in the rear board's inside face, 37 mm from its left end and 13.5 mm above its bottom. It covers the measured interference envelope and preserves the 800 mm stock, mounting plane and nominal cutting range. Remove π × 8² × 1 mm³ from the independently expected board volume. Repeat the full assembly and separate board checks; inspect the actual recess and all interference results.

## Acceptance

Corrected candidate 50507079278 and synchronized candidate 50530392527 passed 22/22 CAD cases. Permanent DEV 50531623951 and independent full DEV 50531639957 both passed 22/22. MAIN promotion #623 and permanent MAIN 50533335675 passed all 84 catalog cases; publication and deployment succeeded. The nominal one-metre range is accepted as CAD. Physical saw/kerf clearance, support, fastening and loaded behaviour remain open in #535. See the [final engineering review](../history/reviews/change0219-0223-0225-final-delivery.md).
