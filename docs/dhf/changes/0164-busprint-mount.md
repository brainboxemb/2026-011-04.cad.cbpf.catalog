# Step0048 — Convert the BusPrint mount and drill template

| Item | Value |
|---|---|
| Status | Draft review; first checkpoint is the mount base |
| Decision | Owner requested conversion of the OpenSCAD design on 2026-12-13 |
| Issue | #467 |
| Base revision | 740bc701143fbdeeebc62a7a743d685d4fde2de6 |
| Dependencies | CBPF S146, SolidCraft 0.61.0, unchanged catalog pipeline |

## Summary
Translate the supplied `BusPrint_mout_v0p9.scad` into editable CBPF models. Separate the mounting assembly from the drilling tool. Preserve the mounting layout and physical dimensions.

## Problem
OpenSCAD selects output geometry by executing a string-based view mode. A saved SolidCraft model does not re-execute that branching code when a parameter changes. The model also contains print parts, tools and presentation references in the same file.

## Behaviour
| Original | Intended |
|---|---|
| Assembled and exploded modes | One assembly with named exploded presentation |
| Base and clamp-only modes | Separate printable component targets |
| Full, left and right drill templates | One independent tool owner with three model targets |
| Loops creating repeated positions | Applied feature patterns and mirrors |
| Shared numeric dimensions | Symbolic dimensions passed to reusable definitions |

## Requirements
| ID | Requirement |
|---|---|
| R1 | Mount base: retain 82 x 25 x 2 mm plate, six bosses up to Z4, six Ø3.4 bores, two RJ45 cutouts and the central notch. |
| R2 | Preserve distinct left and right clamps, three Ø3.5 bores each, PCB/base reliefs and engraved L/R. |
| R3 | Preserve the full drilling template and cropped variants, with underside enlargements and alignment marks. |
| R4 | Retain assembled and exploded views without moving the installed assembly. |
| R5 | Share dimensions and verify a saved PCB length edit without rerunning authoring code. |

## Out of scope
Physical redesign, external dependency updates, and fixes to the original wood/PCB reference geometry without owner review. No other catalog changes or TEST takeover.

## Verification
| Check | Covers | Method and expected result |
|---|---|---|
| V1 | R1 | Independent area/volume calculation, six bore centers, bounds and closed solid. Exact cylinder volume 3003.0371434285585 mm³; bounds ±41, ±12.5, Z0–4. |
| V2 | R2 | Compare each original printed clamp's profile, dimensions, bore locations and engraving. Font mapping is a review item. |
| V3 | R3 | Compare independent tool reference, all guide and alignment features, cropped bounds X −41..−19 and 18..41. |
| V4 | R4 | Check installed components, named exploded display and measured intersections; report original wood/PCB reference conflicts separately. |
| V5 | R5 | PCB length 64 → 68 → 64; verify base length 82 → 86 → 82 and shifted bore centers. |

OpenSCAD 2021.01 local STL exports are all watertight: base 3002.2744 mm³ (one solid), clamp pair 5283.8803 mm³ (two solids), full jig 4831.2789 mm³, left jig 1857.6395 mm³, right jig 1879.6395 mm³. These are tessellated reference values, not the exact B-rep acceptance targets.

## Rollout
1. Establish base construction and exact independent checks on the issue branch.
2. Add clamp components and standalone drilling template, preserving reference dimensions.
3. Build the installed assembly and separate presentation.
4. Review the full set of outputs and parameter edits with the owner. Integrate only through the usual DEV policy.

## Risks and rollback
The original split limits are asymmetric by 1 mm. The PCB reference has no screw bores and the wood recesses are only 7 mm deep; preserve the initial comparison and disclose collisions. The drill template's spherical relief and text need actual backend checks. Keep the existing DEV and TEST outputs unchanged; abandon or revise this draft if a feature is unsupported.

## Open questions
- [ ] Confirm intended split symmetry.
- [ ] Confirm whether PCB and wood reference collisions should be corrected after conversion.
- [ ] Confirm lettering font and size interpretation.
- [ ] Confirm full model review before integration.
