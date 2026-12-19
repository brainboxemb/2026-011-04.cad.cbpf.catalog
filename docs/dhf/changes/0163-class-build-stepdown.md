# Change 0163 — Make complex class builds read as construction steps

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; included in MAIN promotion #472 |

## Objective

Make the ten audited class builds read as ordered mechanical construction and installation steps.

## Previous situation and problem

Large build methods combined sketches, cuts, calculations and placement details, obscuring feature order and ownership.

## Implemented changes

Extracted meaningful class-local construction and installation methods in eight model files (ten classes). Preserved feature order, geometry, parameter expressions, occurrences and independent verification sources. No library or pin changes.

## Verification method

Review exact diff against approved ten-class audit; select existing full checks for seven affected owners and dependent display assemblies, with geometry, edits, reopens and reference checks.

## Verification results

PR #466 exact CI 49022687866 passed, merged at 740bc701143fbdeeebc62a7a743d685d4fde2de6. Permanent DEV ordinary 49073761208 and independent 49073768106 passed. Included in MAIN #472.

## Deviations and limitations

No isolated runtime improvement measured. Green CI does not itself quantify readability; this was a bounded source refactor, not a general architecture rewrite.

## Conclusion and acceptance

Accepted for the approved class scope; original planned status superseded.

## Remaining work

Review other classes independently, retaining meaningful construction rather than introducing unnecessary helper layers.

## Evidence

Historical runs: [49022687866](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49022687866), [49073761208](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49073761208), [49073768106](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49073768106).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0163-class-build-stepdown.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Author | Catalog development agent |
| Decision | Owner approved the ten-class audit on 2026-12-12 |
| Issue | #133, audit comment 7659154376 |
| Base | 08d1d91d9508b38bc34dc4fd961512d46225dfb9 |
| Dependencies | CBPF S146, SolidCraft 0.61.0, unchanged |

### Summary
Make the ten identified class builds describe the physical construction in order. Move implementation details into cohesive class-local methods. Preserve all geometry, dimensions, features, occurrences and checks.

### Problem
Several class builds mix sketches, cuts, calculations or long instance arguments with top-level construction. This makes the engineering sequence difficult to follow.

### Behaviour
| Current | Intended |
| --- | --- |
| CornerBracket and SamplePlate mix independent manufacturing operations | Build a blank, then finish and cut the functional features in order |
| BenchdogClamp, Slide and RailContext mix placement or detailed construction | Name each assembly step, slide/eye/bore step and rail section/finish step |
| WoodFrame V1 and both display cabinets mix placement details | Name frame and cabinet installation steps |
| CornerGeometry and EdgeGeometry mix dimensions and reference details | Delegate the support, stock and reference operations without changing the order |

### Requirements
| ID | Requirement |
| --- | --- |
| R1 | Each of the ten builds must expose the physical construction sequence using class-local methods. |
| R2 | Keep all sketch and extrusion pairs together, exact feature order, named selections and parameter expressions. |
| R3 | Keep every existing component name, linked occurrence, placement, material, appearance and variant. |
| R4 | Retain every independent reference, limit, edit and reopen check. |
| R5 | Run full existing checks for affected owners and dependent display assemblies before DEV integration. |

### Out of scope
Geometry changes, new CBPF API, pin changes, function-based models, optional GlassFrame changes, general CI changes and MAIN promotion.

### Verification
| Check | Covers | Method and expected result |
| --- | --- | --- |
| V1 | R1, R2 | Review the ten before/after builds and their extracted methods against the exact base. No detached single-use profile lists or unnecessary helper layers. |
| V2 | R2, R4 | Existing Corner Bracket three variants and Sample Plate tests: unchanged seat and bore geometry, volumes, edit states, original STEP and drawings. |
| V3 | R2–R4 | Benchdog Clamp: six closed bodies, five definitions, unchanged poses, eight saved edits, four edited reopens and original STEP. |
| V4 | R2–R4 | Both Basic/Detailed cabinet families: unchanged board and bracket geometry, linked occurrences, window and panel datums, edits and reference checks. |
| V5 | R2–R4 | Ten couplers and five dependent frame cases including internal patterned variants: unchanged bounds, volume, references, contact and persistence contracts. |
| V6 | R5 | Focused full candidate and normal permanent DEV checks pass. No changes to verification sources. |

### Rollout
1. Extract the existing construction statements with their original arguments and ordering.
2. Review exact diff and class ownership; run selected full existing checks.
3. Integrate with the required /merge procedure after successful checks; verify DEV.

### Risks and rollback
Method extraction may change parameter binding or implicit component identity. Existing geometry, saved-edit and occurrence checks detect such changes. Reject any changed result; revert the focused change through normal review if required.
