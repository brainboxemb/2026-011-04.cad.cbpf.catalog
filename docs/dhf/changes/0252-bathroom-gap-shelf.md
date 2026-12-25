# Change 0252 — Design a removable bathroom gap shelf

| Field | Value |
| --- | --- |
| Status | Revised prototype; candidate and physical acceptance open |
| Author | ChatGPT, at maintainer request, 2026-12-25 |
| Decision | Two square patterned brackets and a separate screw-mounted board |
| Issue | [#670](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/670) |
| Base | `b175d39c1395005dc8daaeb0f20e1f1febe922d1` |
| Dependency | CBPF step0159, `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f` |

## Summary

A small shelf bridges the approximately 100 mm gap between a wall and vanity. Two identical square brackets replace the initial full-width C-section prototype at the maintainer's request. Each bracket has four rounded-square openings and a short lip resting on the vanity. A separate board attaches with four countersunk screws into trial threaded inserts; the wall and vanity themselves remain unmodified.

## Problem and behaviour

| Earlier proposal | Revised design |
| --- | --- |
| One full-width printed C-section | Two identical open square frames |
| Integrated shelf surface | Removable separate board |
| Continuous wall-side support | Recessed lower wall edge, upper wall contact, lower vanity contact |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Nominal gap 100 mm, overlap 20 mm and lower side clearance 1 mm, all editable trial dimensions. |
| R2 | Two identical closed brackets with a nominal 100 mm drop, 18 mm width and four R4 rounded-square openings. |
| R3 | Separate 119 × 180 × 12 mm board with four countersunk mounting holes aligned to bracket insert pockets at Y=±65 mm. |
| R4 | Under downward load up to 2 kg the installed shelf must remain supported without slipping or excessive rotation, subject to physical qualification. |
| R5 | Keep the prototype outside permanent builds until accepted. |

## Out of scope

No upstream library changes, other models, furniture modifications, production release or certified load capacity.

## Verification

| Check | Covers | Expected result |
| --- | --- | --- |
| Native dimensions and volumes | R1–R3 | Three closed assembly bodies, independent bounds and analytical volumes in owner-local YAML. |
| Edit gap to 110 mm and restore | R1–R3 | Bracket and board bounds and volumes match independently derived changed states. |
| Native interface inspection and save/reopen | R1–R3 | Four openings, two insert seats per bracket, four aligned countersunk holes and matching geometry after reopen. Pending. |
| Installed trial and load test | R4 | Actual contacts fit; incremental eccentric and sustained load up to 2 kg without loss of support or damage; duration/deflection limit pending. |
| Configuration inspection | R5 | process: false; explicit candidate selection only. |

## Rollout

1. Retain the reserved change and revise the unmerged prototype owner into a subassembly.
2. Build the three named targets with the documented pinned CBPF API. Four separate finite cuts are used because patterned multi-region cut support is not established by the pinned sketch contract.
3. Inspect native preview, dimensions, edit and reopen behavior.
4. Confirm measurements, hardware and physical load results before permanent activation.

## Risks and rollback

Wall irregularity, cabinet overhang, creep, printed strength, surface marking and water can invalidate assumptions. The lower wall relief and trial screw geometry require physical fit testing. Do not rely on the prototype for valuable or hazardous objects. Revert the candidate through the usual PR policy.

## Open questions

- [ ] Confirm exact wall-to-vanity gap, countertop overhang and available drop.
- [ ] Confirm board length, thickness, material and bracket spacing.
- [ ] Confirm appearance, contact pads, screw and insert specifications, permissible deflection, test duration and print settings.
- [ ] Candidate native build, preview, edit/reopen and physical load evidence remain open.
