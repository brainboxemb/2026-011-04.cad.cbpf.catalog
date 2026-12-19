# Change 0217 — Expose only useful BusPrint document inputs

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; individual input choices remain reviewable |
| Author | ChatGPT, at maintainer request |
| Decision | Fix the purchased board interface in the saved documents; retain selected fabrication inputs |
| Issues | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559), original delivery [#467](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/467) |
| Base revision | `5ffc953154c9cc9e3127ad21d4793918cb28b354` |
| Dependencies | CBPF S159, Change 0212 nominal saved checks |

## Objective

Keep the measured 64 × 25 mm PCB interface coherent across the BusPrint family while exposing useful saved-document fabrication adjustments.

## Previous situation and problem

The seven documents exposed 177 numeric entries across 52 names. Several tests changed the PCB to a fictitious 68 mm length. Independently changing matching interfaces in different documents could produce incompatible parts. The original associative factory contract still matters for coherent Python-generated variants.

## Implemented changes

Preserve all reusable factories and defaults. Expose label size and engraving depth on each clamp and wood drill diameter on each drill template. Base and installed assembly remain fixed saved documents. Use existing fixed nominal observation for those products.

## Verification method

Inspect all seven saved parameter tables and unchanged nominal blocks. Verify base dimensions and six bores, clamp lettering edits and reopened engraving floors, and drill diameter 2.3→2.5→2.3 mm with corresponding underside recess. Check all 19 installed bodies, placement, reference interference and exploded view. Run seven full cases and normal permanent gates.

## Verification results

| Document | Before | After |
| --- | ---: | ---: |
| Mounting base | 18 | 0 |
| Left clamp | 18 | 2 |
| Right clamp | 18 | 2 |
| Full template | 28 | 1 |
| Left template | 29 | 1 |
| Right template | 29 | 1 |
| Installed assembly | 37 | 0 |
| Total | 177 | 7 |

Fourteen edit transactions replace eighteen. Seven nominal geometry blocks are byte-identical. Candidate passed 143 Pages tests and all seven full cases (12.79 s CAD / 30.66 s pipeline). Independent DEV and MAIN promotion passed.

## Deviations and limitations

The selected saved inputs were agent proposals under the general audit, not individual maintainer approval. Provisional font, reference overlaps and physical fit remain unresolved. The permanent full and baseline times are different workloads, not a controlled performance comparison.

## Conclusion and acceptance

Accepted technically on DEV and MAIN via #572 and #573. The measured PCB interface, factory associativity and independent nominal requirements were preserved. Individual input selection remains reviewable by the maintainer.

## Remaining work

Confirm any additional useful fabrication inputs with the maintainer. Do not extend the parameter-reduction campaign to other products without specific requirements.

## Evidence

Candidate [50326083605](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50326083605); ordinary DEV [50327888896](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50327888896), independent [50327963407](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50327963407). DEV `7ac95eb2da60f73fba0681dadd5f3b335e7935e3`. MAIN promotion [50328663381](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50328663381) (760 tests, 82 full; 244.36 s CAD); permanent [50329955761](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50329955761) (82 baseline; 120.13 s CAD). MAIN `bf16ba5060e3e0044789b5d3d56f5a64f78db484`; renderer/writer [50330734210](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50330734210) / [50330863631](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50330863631).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0217-busprint-product-inputs.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Saved tables must match the proposed inputs exactly; the reusable factories and shared mounting defaults must remain unchanged. |
| R2 | Preserve the base's nominal 82 × 25 × 4 mm geometry, six Ø3.4 mm bores at X ±28, Y -0.5 and X ±35.5, Y ±6, and the independent analytic volume. |
| R3 | Both clamps must retain all current label size/depth edit, restore, reopened engraving floor and three-bore checks. |
| R4 | Retain full and cropped drill templates, nominal 2.3 mm wood bores, 0.5 mm counterbores, 23 mm end crops at X ±18 and every alignment-mark floor. Edit the wood bore to 2.5 mm and restore it; its underside recess must follow from Ø3.8 to Ø4.0 and back. No PCB station moves. |
| R5 | The reopened installed document must retain 19 closed bodies, exact ownership, linked fastener/connector definitions, nominal geometry, original reference interference and stored Exploded view. |
| R6 | Pass seven full affected CAD cases and Pages tests. Retain the existing independent tolerances and complete permanent gates. |


### Out of scope

No new PCB variant, no factory or geometric construction changes, no
font substitution, no corrected reference collisions, no physical fit
claim, no dependency change and no general verification framework change.
Do not change the wooden cabinet or MFT model contracts.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1 | Exact saved parameter tables, factory source diff | 0 / 2 / 2 / 1 / 1 / 1 / 0; unchanged factory definitions |
| R2 | Existing analytic base calculation on independently reopened nominal body | 3003.0371434285585 mm³; six fixed bore axes, bounds and closure |
| R3 | Unchanged clamp checks | Four edit/restore transactions each, including edited reopen, volume and engraving floor |
| R4 | Existing independent template checks adapted to the wood bore; save/reopen 2.5 mm state | Expected cylindrical walls and volume from the change in bore and counterbore cross-sections; fixed bounds and all mark-floor rays |
| R5 | Existing assembly observer and stored view checks on reopened fixed document | 19 bodies, exact placements, original positive reference volumes, identical physical transforms after presentation |
| R6 | Full candidate for three owners and Pages module | 7/7 full cases, 143 Pages tests, original tolerances 0.0001 mm and 0.01 mm³; permanent promotion unchanged |


### Risks and rollback

Automatic root binding may expose unwanted fields. The saved table is the
acceptance test. Changing the parameter interface can also change the CAD
history; compare all original nominal geometry and reference witnesses.
The new drill diameter check must not move any stations or weaken the
existing tolerances. The provisional font and reference overlaps remain
open. Revert through the normal merge process if the candidate fails.
