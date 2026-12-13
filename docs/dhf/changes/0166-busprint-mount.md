# Step0048 / Change 0166 — Convert the BusPrint mount and drill template

| Item | Value |
|---|---|
| Status | Draft review; all seven variants verified with provisional lettering |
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
| V3 | R3 | Compare independent tool reference, all guide and alignment features, corrected symmetric cropped bounds X −41..−18 and 18..41; both 23 mm long. |
| V4 | R4 | Check installed components, named exploded display and measured intersections; report original wood/PCB reference conflicts separately. |
| V5 | R5 | PCB length 64 → 68 → 64; verify base length 82 → 86 → 82 and shifted bore centers. |

OpenSCAD 2021.01 local STL exports are all watertight: base 3002.2744 mm³ (one solid), clamp pair 5283.8803 mm³ (two solids), full jig 4831.2789 mm³, left jig 1857.6395 mm³, right jig 1879.6395 mm³. These are tessellated reference values, not the exact B-rep acceptance targets.

## Rollout
1. Establish base construction and exact independent checks on the issue branch.
2. Add clamp components and standalone drilling template, preserving reference dimensions.
3. Build the installed assembly and separate presentation.
4. Review the full set of outputs and parameter edits with the owner. Integrate only through the usual DEV policy.

## Risks and rollback
The original split limits are asymmetric by 1 mm. The owner identified this as a likely error; use ±18 mm for the new model while retaining the original source unchanged. The PCB reference has no screw bores and the wood recesses are only 7 mm deep; preserve the initial comparison and disclose collisions. The drill template's spherical relief and text need actual backend checks. Keep the existing DEV and TEST outputs unchanged; abandon or revise this draft if a feature is unsupported.

## Open questions
- [x] Treat the asymmetric split as a source defect; use the existing right-hand 18 mm station on both sides.
- [ ] Confirm whether PCB and wood reference collisions should be corrected after conversion.
- [ ] Confirm lettering font and size interpretation.
- [ ] Confirm full model review before integration.

## Retained source and intentional correction
The original supplied OpenSCAD file is stored byte-for-byte in `models/components/busprint_mount/reference/BusPrint_mout_v0p9.scad` (SHA-256 `a44e77fc99f7e15ca39661add1cdd21c104a400cb40a31a8aa5091e8c9e4a1fc`). On 2026-12-13 the owner identified the 1 mm difference as a likely mistake and requested preservation of the original as a reference. Use the existing right-hand split at X=18 mm and its reflection X=-18 mm. Both new partial templates are 23 mm long at nominal dimensions. An independent OpenSCAD 2021.01 run with only the left crop extended by 1 mm produced one watertight solid, bounds [-41,-12.5,0] to [-18,12.5,10], and tessellated volume 1879.6394621272957 mm³, matching the original right volume. The original left reference remains 1857.6394621272955 mm³. The full template and mounting hole positions are unchanged. This was the independent source checkpoint; the later CAD verification results are recorded below.

## First build and construction review

- Draft PR #470, run 49081039574, revision eba098b7165eff5e6ee402263075518dfc6be5f0: model translation failed before geometry execution. CAD batch 0.80 s; total build pipeline 16.39 s. The displayed nominal volume in the failure report is not a measured result.
- S146 represents parameter-dependent primitive moves as BodyMoveIR. Its immediate additive pattern eligibility accepts direct CylinderIR and face-attached sketch extrusions, not a symbolically moved cylinder. Fixed-position additive pattern examples do not establish this case.
- Revise the mechanical construction to use a face sketch of the six spacer footprints, reflected or patterned in the sketch, followed by one spacer extrusion. Use positioned through-all Hole features and repeat the actual drilled operations. No fixed coordinates or private APIs are introduced. The RJ45 openings use a mirrored sketch; the notch remains a separate cut. All original nominal acceptance limits remain unchanged. Candidate geometry and edited-state checks remain pending.

## Nominal geometry checkpoint

Run 49081755453 at 02fbb05200f48713c0f817dc55daf85c89a4c13f reports successful nominal geometry verification: one closed body, volume 3003.037143 mm³, bounds matching the independent contract. Overall CI failed in the saved parameter inventory check: the source declares 18 independent inputs, whereas the first expectation listed only five. This is a verification authoring omission, not a measured geometry discrepancy. CAD batch 1.08 s; total build pipeline 12.92 s. Declare all 18 existing dimensions from the source reference and add the V5 edit, longer-state save/reopen, and restoration test. All geometric limits remain unchanged. The S146 pattern gap was reported on CBPF #475 (comment 7668171684).

## Clamp construction checkpoint

Add distinct left and right unengraved component targets on the draft branch. The local frame is at the corresponding PCB end. Construct block, bridge, ear, spacer reliefs, base/PCB seats and three drilled bores; use the feature pattern for the outer pair. Reflect the left body with its original seat endpoint before lettering. The source has a 0.1 mm PCB-seat asymmetry; retain it pending owner review. The separate circular clearance sketch deliberately uses two explicit profiles: the selected revision qualifies finite multi-region detached cuts without sketch patterns, not detached patterned cuts. No private API is used. Independent section-volume evidence is recorded in verify/clamp-reference.md. Font choice and centered L/R lettering remain open; the variants are process-disabled WIP and are not finished printable delivery. The base acceptance limits and dependency pin are unchanged.

## Branch reconciliation

Change 0164 was concurrently accepted on DEV for model status and maturity (PR #469); the Acrylic Letter Clamp draft #457 also originally used 0164. Reserve 0166 for this delivery, leaving 0165 available to that earlier draft. Reconcile this branch with DEV ddc6cdd3b284d8d994c68e4aa9d6945c7ccde8e2, preserving the existing model source and selecting only BusPrint Mount. The new owner declares WIP and Low maturity. Prior reference and CI evidence retains its original commit identity. The branch had conflicting build.yml changes; no new run was visible for ed084b4 or 021ca97. Do not retry an obsolete source. Recheck the new exact head before accepting any CI result.

The clamp section volumes were independently reproduced using Shapely 2D Boolean cross-sections with 32768 segments per circle. Values agree with the recorded unengraved targets to substantially better than 0.01 mm³. This is independent reference evidence, not a SolidCraft measurement.

## First successful mount checkpoint and drill template

Exact source c35451878e04617570979ad0a86fa1dd08f96cb5 passed run 49087170929: three variants, CAD build and verification 3.30 s. Base volume 3003.037143 mm³; left unengraved clamp 2649.531167 mm³; right 2645.082996 mm³. Nominal geometry and parameter tables passed for all three; the base PCB length 64→68→64 and edited reopen check passed. The two clamps are not finished until lettering is resolved.

Add a separate process-disabled BusPrint Drill Template owner with full, left and right targets. The mount and template share nominal mounting dimensions in busprint_dimensions.py, not generated bodies or history. Use the original plate's historical cap for the two guide-height sketches and the edge alignment sketches. Use counterbored through holes with rectangular patterns, mirrored connector openings and mirrored alignment sketches. Four fixed spherical relief cuts use the public Sphere operation because S146 does not support repeated symbolically moved primitive cuts as applied feature sources; this remains a source review item. Symmetric crops at ±18 retain the approved dimensions. Independent analytic volume and bore contracts are in the new owner. Run all six affected variants; no permanent activation or TEST publication. Font, assembly, geometry of the drill template and saved edits remain open.

## Drill template checkpoint and installed assembly

Run 49087682708 at fcf71c85fe3ecc6b62723d40c1c26008d6ccf0e5 passed all six affected variants. CAD build and verification 7.47 s. The full tool measures 4835.884303 mm³, the left and right tools both 1881.942151 mm³; exact bounds, through bores, counterbores, parameter inventory and independent volume passed. The mount's nominal and saved edit tests remained green.

Add a separate installed presentation owner under assemblies, consuming the existing printable components. The build schema applies STL artifacts and exploded snapshots to an entire owner, not to individual variants. Keeping the review assembly separate permits printable STL files only on the part owner, and one named exploded snapshot on the installed owner, without changing CI. Preserve the source envelopes and original reference collisions, quantify all expected overlaps independently, use linked screw/washer/RJ45 definitions and fixed presentation offsets from the original source. No automatic redesign of the reference collisions. All three owners stay process-disabled WIP; assembly geometry and stored view still require execution and visual review. Clamp lettering remains open.

## Installed assembly and edited-state verification

Run 49088126996 at 0b59858d8b745d6987fe9122937d056c7d6f3e69 passed all seven variants, CAD build and verification 8.53 s. The installed model passed the independent geometry, component ownership, linked definitions, exact reference interferences and parameter table checks. The stored Exploded view was used by the snapshot task. Add explicit PCB length edits and edited save/reopen checks for the full and end tools and installed assembly. For the tools, also verify through edge marks and their underside relief floor heights using rays. For the assembly, verify every physical placement, allowed interference volume, stored view moves and displayed bounds while the physical transforms stay unchanged. These new tests require a new CI result.

## Saved edits and lettering candidate

Run 49088373166 at f53634cd99d777de49ca054760c270055bc8bb2d passed all seven variants, CAD build and verification 20.11 s. The base, three drill templates and installed assembly passed length edits 64→68→64 and edited reopen. The tool alignment-mark ray checks and exact stored Exploded-view displacements passed; physical occurrence transforms were unchanged. The source reference interferences remained at the independently specified volumes.

Independent local OpenSCAD and font-outline checks found that the installed Arimo Bold substitution for Arial Bold has identical L/R glyph outlines to the local Liberation Sans Bold file at the matched capital height. Add editable, recessed L/R text after left reflection, not mirrored lettering. Preserve the source's 0.6 mm engraving depth and baseline alignment using the measured OpenSCAD size conversion. Test all affected nominal and edited geometry, including letter size/depth and reopen. Liberation Sans Bold availability in the pinned runtime and exact geometry are not yet established. No runtime change or alternate-font substitution is authorized by this candidate.

## Lettering limitation and portable review candidate

Run 49088564341 at efcba541ca9e4b2c5aecf33c5ac11dff7082d failed: the managed runtime lacks Liberation Sans Bold and the right clamp's final TOP face is ambiguous (four upward planar faces). Runtime issue brainboxemb/docker.cad.solidcraft#54 requests the source-matched font; no image or dependency change. Move the right engraving to the initial block's unique top before the lower machining operations. Preserve the left engraving after reflection. To give the owner a usable WIP review candidate while the exact font is unavailable, explicitly test DejaVu Sans Bold with the same measured capital height and 0.6 mm depth. This is a proposed cosmetic difference, not acceptance of source font parity. The source-matched geometry contract remains recorded in clamp-reference.md; the alternative has independently calculated glyph areas and volumes, with unchanged measurement limits. Do not merge or claim final font acceptance.

CBPF #475 was also updated with the S156 source audit (the symbolic Cylinder restriction remains apparent in source, not re-executed) and the drill template's spherical cut-pattern consumer case.

## Full candidate verification

Run [49088786603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49088786603) passed at `5a1bc0227b84d679bb63a121f6bc3b497c5b292a`. All seven variants passed independent geometry and parameter inventory checks. Seven model-specific tests passed, including 18 parameter edits and seven edited-state save/reopen checks. CAD build and verification: 23.88 s; complete build pipeline: 36.28 s.

| Target | Expected volume (mm³) | Measured volume (mm³) |
|---|---:|---:|
| Base | 3003.037143 | 3003.037143 |
| Left clamp, provisional lettering | 2644.790764 | 2644.790763 |
| Right clamp, provisional lettering | 2637.064454 | 2637.064453 |
| Full drill template | 4835.884303 | 4835.884303 |
| Left drill template | 1881.942151 | 1881.942151 |
| Right drill template | 1881.942151 | 1881.942151 |
| Installed assembly (sum of bodies) | 84353.328606 | 84353.328604 |

The two clamps passed independent letter volume, engraving-floor and bore checks at edited size and depth. The installed assembly retained its exact reference intersections and named Exploded presentation while the PCB length changed and after reopen. This verifies the provisional DejaVu Sans Bold geometry, not the original Arial/Arimo glyph contours.

All owners remain WIP, Low maturity and process-disabled. No TEST publication, dependency change or DEV integration. Remaining review: lettering approval or runtime #54, original reference interference disposition, the original 0.1 mm clamp-seat difference, and visual inspection of generated model outputs. The pattern limitation is tracked in CBPF #475; the four spherical relief cuts are explicitly authored with symbolic positions using the public API.

## TEST publication checkpoint

Owner requested TEST review. Candidate-only activation and explicit TEST output at 2a569067e11ac27ec26d97e3fa219879de1ccf14 passed CI 49089861997 and trusted TEST publication 49089943872. All seven generated targets are present on build/test. Pages run 49089992842 failed in the stable verifier because the new owner metadata omitted the required parameters summary. Add that presentation field to all three owners, preserving geometry, acceptance tolerances, WIP and Low classification. Request TEST again through the same trusted route; no direct generated-site edits or source merge.
