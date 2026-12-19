# Change 0174 — Insert the acrylic clamp bridge vertically

| Field | Value |
| --- | --- |
| Status | Accepted WIP study on DEV |

## Objective

Permit vertical insertion of the X bridge with both rails fixed around the wood.

## Previous situation and problem

Inclined XZ and flared YZ compound guides required simultaneous inward rail movement while lowering the bridge.

## Implemented changes

Changed only the vertical variant bridge to a constant XY dovetail profile through 3 mm Z thickness and matching vertical rail sockets. Retained the other two variants and existing edits, dimensions and tolerances.

## Verification method

Independent CadQuery swept-envelope proof, zero pair intersections, outward rail capture and installed H lift witnesses; exact selected-owner CI and permanent gates.

## Verification results

Five states produced seven closed solids and zero 21 pair intersections. Complete vertical insertion established for three distinct rail/bridge geometry states. Nominal outward rail motion intersects bridge 2.523708 mm³; 1 mm lift intersects installed H 290.572274 mm³. H lift 0.2 mm clear, 0.21 mm overlaps right jaw 0.568337 mm³. Exact #482 CI 49512476297 and permanent DEV checks passed.

## Deviations and limitations

Full independent jaw-sweep rerun for two clearance cases was incomplete in the historical record; nominal lift and closure were checked. No proof of retention if jaws move outward or the letter slides longitudinally, no physical strength or fit. Later inward-stop change addresses a separate direction.

## Conclusion and acceptance

Accepted via #482 at a3c8d958ec8f40179959657b59e5dfc213b8b655, WIP only.

## Remaining work

Retain independent study limits and defer physical acceptance; later 0177 and parking apply separately.

## Evidence

Historical runs: [49512476297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49512476297), [49513209497](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49513209497), [49513225814](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49513225814).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0174-acrylic-vertical-bridge.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer, 2026-12-15 |
| Issue | #455 |
| Base | DEV after #476 |
| Dependencies | Change 0170; CBPF S159, SolidCraft 0.61.0 |

### Summary
Replace the inclined bridge guides in the Vertical Side Dovetail variant with straight vertical guides. Check whether the installed acrylic and jaws prevent upward removal of the bridge. Keep the two other variants unchanged.

### Problem
The compound dovetails require simultaneous inward rail movement while lowering the bridge. This complicates assembly around the wood.

### Behaviour
| Current | Proposed |
| --- | --- |
| Inclined XZ ends, flared YZ sections | Constant XY profile through 3 mm Z thickness |
| Rails move during insertion | Rails remain stationary |
| Bridge resists direct upward removal before letter insertion | Installed letter and jaws must prevent upward removal |

### Requirements
| ID | Requirement |
| --- | --- |
| R1 | Insert the bridge along Z with both rails fixed around the wood. |
| R2 | Retain XY dovetails and resist direct outward rail displacement. |
| R3 | Check vertical bridge retention in the installed assembly. |
| R4 | Retain the five printed parts, blue jaws, wood, letter, outer width, floor web and existing parameter edits. |
| R5 | Retain the first two public variants and WIP/Low classification. |

### Out of scope
Physical strength, print fit, outward jaw locking, longitudinal letter locking, MAIN promotion and NRK work.

### Verification
| Requirement | Method and expected result |
| --- | --- |
| R1 | Independent swept-volume bound covering the entire vertical insertion, zero positive-volume interference with rails and wood. |
| R2 | A 1 mm outward displacement of each rail intersects the bridge by more than 0.01 mm³. |
| R3 | A 1 mm bridge lift intersects the acrylic by more than 0.01 mm³; verify the installed jaws constrain upward acrylic motion. Quantify free play; do not claim independent rail-only vertical capture. |
| R4 | Repeat independent nominal and edited-state geometry checks, seven closed solids, 21 zero pair overlaps, continuous jaw insertion and seven SolidCraft edits/reopens. Existing bounds and volume tolerances remain 0.0001 mm and 0.05 mm³. New rail/bridge values from independent reference only. |
| R5 | Full selected-owner CI for all three variants; existing top and side expectation files unchanged. Inspect TEST publication before DEV integration. |

### Rollout
1. Establish an independent straight-insertion geometry.
2. Implement only the third variant using documented XY sketch extrusion and final fillet.
3. Run full selected-owner CI and publish TEST.
4. Review the geometry and remaining retention limitations before integration.

### Risks and rollback
The bridge is removable upward until the letter is fitted. The installed letter may allow limited lift or slide along Y. Do not equate geometric capture with physical clamping force. If insertion or retention fails, retain current DEV.
