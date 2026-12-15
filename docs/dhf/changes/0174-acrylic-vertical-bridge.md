# Change 0174 — Insert the acrylic clamp bridge vertically

| Field | Value |
| --- | --- |
| Status | Approved design study; verification pending |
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
