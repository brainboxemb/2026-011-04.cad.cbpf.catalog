# Change 0174 — Insert the acrylic clamp bridge vertically

| Field | Value |
| --- | --- |
| Status | Implemented; independent study partially verified; SolidCraft pending |
| Author | ChatGPT |
| Decision | Maintainer, 2026-12-15 |
| Issue | #455 |
| Base | DEV after #476 |
| Dependencies | Change 0170; CBPF S159, SolidCraft 0.61.0 |

## Summary
Replace the inclined bridge guides in the Vertical Side Dovetail variant with straight vertical guides. Check whether the installed acrylic and jaws prevent upward removal of the bridge. Keep the two other variants unchanged.

## Problem
The compound dovetails require simultaneous inward rail movement while lowering the bridge. This complicates assembly around the wood.

## Behaviour
| Current | Proposed |
| --- | --- |
| Inclined XZ ends, flared YZ sections | Constant XY profile through 3 mm Z thickness |
| Rails move during insertion | Rails remain stationary |
| Bridge resists direct upward removal before letter insertion | Installed letter and jaws must prevent upward removal |

## Requirements
| ID | Requirement |
| --- | --- |
| R1 | Insert the bridge along Z with both rails fixed around the wood. |
| R2 | Retain XY dovetails and resist direct outward rail displacement. |
| R3 | Check vertical bridge retention in the installed assembly. |
| R4 | Retain the five printed parts, blue jaws, wood, letter, outer width, floor web and existing parameter edits. |
| R5 | Retain the first two public variants and WIP/Low classification. |

## Out of scope
Physical strength, print fit, outward jaw locking, longitudinal letter locking, MAIN promotion and NRK work.

## Verification
| Requirement | Method and expected result |
| --- | --- |
| R1 | Independent swept-volume bound covering the entire vertical insertion, zero positive-volume interference with rails and wood. |
| R2 | A 1 mm outward displacement of each rail intersects the bridge by more than 0.01 mm³. |
| R3 | A 1 mm bridge lift intersects the acrylic by more than 0.01 mm³; verify the installed jaws constrain upward acrylic motion. Quantify free play; do not claim independent rail-only vertical capture. |
| R4 | Repeat independent nominal and edited-state geometry checks, seven closed solids, 21 zero pair overlaps, continuous jaw insertion and seven SolidCraft edits/reopens. Existing bounds and volume tolerances remain 0.0001 mm and 0.05 mm³. New rail/bridge values from independent reference only. |
| R5 | Full selected-owner CI for all three variants; existing top and side expectation files unchanged. Inspect TEST publication before DEV integration. |

## Rollout
1. Establish an independent straight-insertion geometry.
2. Implement only the third variant using documented XY sketch extrusion and final fillet.
3. Run full selected-owner CI and publish TEST.
4. Review the geometry and remaining retention limitations before integration.

## Risks and rollback
The bridge is removable upward until the letter is fitted. The installed letter may allow limited lift or slide along Y. Do not equate geometric capture with physical clamping force. If insertion or retention fails, retain current DEV.

## Open questions
- [ ] Quantify assembled lift and verify the full insertion path.
- [ ] Physical fit and retention with other characters.

## Independent geometry results

CadQuery 2.8.0 geometry study: constant XY bridge profile, 3 mm Z thickness and four vertical sockets. All seven solids are closed and all 21 pair intersections are zero in all five stated configurations. Nominal each rail 3579.168831 mm³, bridge 2231.298010 mm³. At a 6 mm wall each rail is 4098.228974 mm³; at R0.15 each rail is 3581.434936 mm³ and bridge 2233.503351 mm³. The rounded bridge is contained in the extrusion of the same vertically rounded outline. Extending that envelope by 10 mm in Z clears stationary rails and wood for all three distinct rail/bridge geometry states. The nominal direct outward rail displacement of 1 mm intersects the bridge by 2.523708 mm³. A 1 mm bridge lift clears the bare rails but intersects the installed H by 290.572274 mm³. A 0.2 mm H lift clears both jaws; at 0.21 mm the right jaw intersection is 0.568337 mm³. Full independent insertion, jaw sweep and retention checks passed for the nominal, 6 mm wall and R0.15 cases. The extended process reached its execution limit before reporting both remaining clearance cases; those two were separately checked for closure, all pair intersections and nominal lift witnesses. Repeat the complete remaining jaw-sweep checks before final acceptance. The independent script retains those checks. No change to jaw geometry, existing tolerances or parameter names. No claim of retention if the jaws slide outward or the acrylic slides longitudinally.

## Source review
Read the pinned S159 model-authoring guide and public Sketch, extrude and fillet contracts, including the extrusion and fillet examples. The bridge now uses one XY sketch and a straight extrusion rather than two loft profiles; the inclined ratios and central taper are removed. Matching rail sockets use vertical extrusion cuts. The first two variants' geometry and expectations are unchanged. Require all three full SolidCraft cases, edited states and actual preview publication before accepting this candidate.
