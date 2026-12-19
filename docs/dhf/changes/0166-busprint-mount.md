# Step0048 / Change 0166 — Convert the BusPrint mount and drill template

| Field | Value |
| --- | --- |
| Status | Accepted WIP source delivery; permanent title checks initially failed |

## Objective

Convert the supplied OpenSCAD mount, clamps and drill template into editable CBPF targets and an installed assembly.

## Previous situation and problem

Original string-based output switching does not provide saved-model parametric behavior; original crop was asymmetric and font parity unavailable.

## Implemented changes

Created seven targets across three owners: base, left/right clamps, full/left/right templates and assembly. Retained original OpenSCAD byte-for-byte; owner approved symmetric 23 mm end crops. Stored Exploded presentation, explicit symbolic spherical relief cuts, provisional DejaVu Sans Bold lettering.

## Verification method

Independent geometry, bore and alignment-ray checks, saved PCB-length and lettering edits, reopens, installed occurrence poses and recorded original intersections; reference STL volumes not treated as exact B-rep values.

## Verification results

49088786603: seven variants and seven model tests, 18 edits, seven edited reopens; CAD 23.88 s / pipeline 36.28 s. Base volume 3003.037143 mm³, left/right clamps 2644.790764/2637.064454, full template 4835.884303, end templates 1881.942151 each, assembly sum 84353.328606 expected. #470 candidate CI passed and merged. Permanent DEV ordinary and independent failed existing display title checks; repaired in 0169 before #472 MAIN promotion.

## Deviations and limitations

Source-matched font unavailable (runtime #54); original reference interference and 0.1 mm clamp-seat asymmetry remain. Initial TEST Pages failed missing parameters summary. WIP/Low is not print-fit or font acceptance. Later 0217 changes product inputs separately.

## Conclusion and acceptance

Accepted integration at 7abb61ff0304ad73e386a261d4ec8d4a1fb208b4; publication repair via #474. Original draft-only statements superseded by merged PR.

## Remaining work

Retain original independent reference and review remaining cosmetic and physical fit decisions; keep CBPF #475 separate.

## Evidence

Historical runs: [49088373166](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49088373166), [49088564341](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49088564341), [49088786603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49088786603), [49089861997](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49089861997), [49089943872](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49089943872), [49089992842](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49089992842), [49090194587](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49090194587), [49093343031](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093343031), [49093351924](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093351924).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0166-busprint-mount.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

| Item | Value |
|---|---|
| Status | Original proposal; see review above for actual acceptance |
| Decision | Owner requested conversion of the OpenSCAD design on 2026-12-13 |
| Issue | #467 |
| Base revision | 740bc701143fbdeeebc62a7a743d685d4fde2de6 |
| Dependencies | CBPF S146, SolidCraft 0.61.0, unchanged catalog pipeline |

### Summary
Translate the supplied `BusPrint_mout_v0p9.scad` into editable CBPF models. Separate the mounting assembly from the drilling tool. Preserve the mounting layout and physical dimensions.

### Problem
OpenSCAD selects output geometry by executing a string-based view mode. A saved SolidCraft model does not re-execute that branching code when a parameter changes. The model also contains print parts, tools and presentation references in the same file.

### Behaviour
| Original | Intended |
|---|---|
| Assembled and exploded modes | One assembly with named exploded presentation |
| Base and clamp-only modes | Separate printable component targets |
| Full, left and right drill templates | One independent tool owner with three model targets |
| Loops creating repeated positions | Applied feature patterns and mirrors |
| Shared numeric dimensions | Symbolic dimensions passed to reusable definitions |

### Requirements
| ID | Requirement |
|---|---|
| R1 | Mount base: retain 82 x 25 x 2 mm plate, six bosses up to Z4, six Ø3.4 bores, two RJ45 cutouts and the central notch. |
| R2 | Preserve distinct left and right clamps, three Ø3.5 bores each, PCB/base reliefs and engraved L/R. |
| R3 | Preserve the full drilling template and cropped variants, with underside enlargements and alignment marks. |
| R4 | Retain assembled and exploded views without moving the installed assembly. |
| R5 | Share dimensions and verify a saved PCB length edit without rerunning authoring code. |

### Out of scope
Physical redesign, external dependency updates, and fixes to the original wood/PCB reference geometry without owner review. No other catalog changes or TEST takeover.

### Verification
| Check | Covers | Method and expected result |
|---|---|---|
| V1 | R1 | Independent area/volume calculation, six bore centers, bounds and closed solid. Exact cylinder volume 3003.0371434285585 mm³; bounds ±41, ±12.5, Z0–4. |
| V2 | R2 | Compare each original printed clamp's profile, dimensions, bore locations and engraving. Font mapping is a review item. |
| V3 | R3 | Compare independent tool reference, all guide and alignment features, corrected symmetric cropped bounds X −41..−18 and 18..41; both 23 mm long. |
| V4 | R4 | Check installed components, named exploded display and measured intersections; report original wood/PCB reference conflicts separately. |
| V5 | R5 | PCB length 64 → 68 → 64; verify base length 82 → 86 → 82 and shifted bore centers. |

OpenSCAD 2021.01 local STL exports are all watertight: base 3002.2744 mm³ (one solid), clamp pair 5283.8803 mm³ (two solids), full jig 4831.2789 mm³, left jig 1857.6395 mm³, right jig 1879.6395 mm³. These are tessellated reference values, not the exact B-rep acceptance targets.

### Rollout
1. Establish base construction and exact independent checks on the issue branch.
2. Add clamp components and standalone drilling template, preserving reference dimensions.
3. Build the installed assembly and separate presentation.
4. Review the full set of outputs and parameter edits with the owner. Integrate only through the usual DEV policy.

### Risks and rollback
The original split limits are asymmetric by 1 mm. The owner identified this as a likely error; use ±18 mm for the new model while retaining the original source unchanged. The PCB reference has no screw bores and the wood recesses are only 7 mm deep; preserve the initial comparison and disclose collisions. The drill template's spherical relief and text need actual backend checks. Keep the existing DEV and TEST outputs unchanged; abandon or revise this draft if a feature is unsupported.
