# Change 0217 — Expose only useful BusPrint document inputs

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; individual input choices remain reviewable |
| Author | ChatGPT, at maintainer request |
| Decision | Fix the purchased board interface in the saved documents; retain selected fabrication inputs |
| Issues | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559), original delivery [#467](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/467) |
| Base revision | `5ffc953154c9cc9e3127ad21d4793918cb28b354` |
| Dependencies | CBPF S159, Change 0212 nominal saved checks |

## Summary

The BusPrint family fits a particular 64 × 25 mm PCB. Keep its measured
interface and matching printable geometry fixed in the saved CAD documents.
Retain clamp lettering and the wood drilling diameter as useful manufacturing
choices. Preserve the reusable Python factories and every nominal geometry
and reference requirement.

## Problem

The seven documents expose 177 numeric entries covering 52 distinct names.
The current base, drill templates and installed assembly test a fictitious
68 mm PCB. That edit does not represent the installed product. Independently
changing mounting positions in separate documents can also produce parts
that no longer fit one another.

The original delivery #467 required associative dimensions. Keep the
existing factory arguments and derived expressions, so coherent changes can
still be generated from Python. This proposal limits saved-document inputs;
it does not replace the construction with hardcoded coordinate lists.

## Behaviour

| Document | Current saved inputs | Proposed saved inputs |
| --- | ---: | --- |
| Mounting base | 18 | None |
| Each clamp | 18 | Label size and engraving depth (2) |
| Full drill template | 28 | Wood drill diameter (1) |
| Each end template | 29 | Wood drill diameter (1) |
| Installed reference assembly | 37 | None |

The new total is seven exposed entries across seven documents, three
distinct names. The proposal keeps the original letter editing requirements
and adds meaningful drill diameter editing. Wood thickness, screw selection,
clamp clearance, wall dimensions and guide heights remain generation-time
choices; they may need coordinated changes to the printed parts and reference
envelopes. The installed model depicts a specific source arrangement, not a
general installation configurator. These choices are agent proposals under
the general editability audit, not a separate user approval.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Saved tables must match the proposed inputs exactly; the reusable factories and shared mounting defaults must remain unchanged. |
| R2 | Preserve the base's nominal 82 × 25 × 4 mm geometry, six Ø3.4 mm bores at X ±28, Y -0.5 and X ±35.5, Y ±6, and the independent analytic volume. |
| R3 | Both clamps must retain all current label size/depth edit, restore, reopened engraving floor and three-bore checks. |
| R4 | Retain full and cropped drill templates, nominal 2.3 mm wood bores, 0.5 mm counterbores, 23 mm end crops at X ±18 and every alignment-mark floor. Edit the wood bore to 2.5 mm and restore it; its underside recess must follow from Ø3.8 to Ø4.0 and back. No PCB station moves. |
| R5 | The reopened installed document must retain 19 closed bodies, exact ownership, linked fastener/connector definitions, nominal geometry, original reference interference and stored Exploded view. |
| R6 | Pass seven full affected CAD cases and Pages tests. Retain the existing independent tolerances and complete permanent gates. |

## Out of scope

No new PCB variant, no factory or geometric construction changes, no
font substitution, no corrected reference collisions, no physical fit
claim, no dependency change and no general verification framework change.
Do not change the wooden cabinet or MFT model contracts.

## Design

Use the S159 public component and assembly decorators and explicit
Parameter declarations. The root binding exposes all numeric factory inputs
when a factory call is selected as model. A helper call outside that selected
root retains its defaults and only passed expressions remain editable.
Collect the existing fixed base, pass two explicit parameters to each
clamp, and one explicit parameter to each drill tool. For the installed
assembly, construct the fixed arrangement first and select its completed
assembly with the existing named presentation. Use the existing model
probe nominal observation for fixed products.

Read the pinned model-authoring guide, component/assembly decorator and
Parameter records, their examples, and the stored exploded-view example.
No private binding or generated IR patch is needed. The seven independent
nominal YAML geometry blocks must not change.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1 | Exact saved parameter tables, factory source diff | 0 / 2 / 2 / 1 / 1 / 1 / 0; unchanged factory definitions |
| R2 | Existing analytic base calculation on independently reopened nominal body | 3003.0371434285585 mm³; six fixed bore axes, bounds and closure |
| R3 | Unchanged clamp checks | Four edit/restore transactions each, including edited reopen, volume and engraving floor |
| R4 | Existing independent template checks adapted to the wood bore; save/reopen 2.5 mm state | Expected cylindrical walls and volume from the change in bore and counterbore cross-sections; fixed bounds and all mark-floor rays |
| R5 | Existing assembly observer and stored view checks on reopened fixed document | 19 bodies, exact placements, original positive reference volumes, identical physical transforms after presentation |
| R6 | Full candidate for three owners and Pages module | 7/7 full cases, 143 Pages tests, original tolerances 0.0001 mm and 0.01 mm³; permanent promotion unchanged |

## Rollout

1. Reserve this change before implementation.
2. Select the intended inputs at the public entrypoints, without changing
   the reusable geometry.
3. Replace only the obsolete PCB-length test states with nominal or
   useful drill-edit observations. Preserve clamp verification.
4. Update parameter tables and the current verification specifications.
5. Verify the complete family; integrate after Change 0216 MAIN acceptance.

## Risks and rollback

Automatic root binding may expose unwanted fields. The saved table is the
acceptance test. Changing the parameter interface can also change the CAD
history; compare all original nominal geometry and reference witnesses.
The new drill diameter check must not move any stations or weaken the
existing tolerances. The provisional font and reference overlaps remain
open. Revert through the normal merge process if the candidate fails.

## Open questions

- [x] Candidate results for the proposed saved inputs.
- [x] Permanent acceptance and measured cost.
- [ ] Owner review of any additional saved fabrication inputs that are needed.

## Candidate and DEV acceptance

Candidate [#572](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/572) at
`16447707ac7a74e85afda088ff2d5eefc2129f9a`, run
50326083605, passed 143 Pages tests and all seven full CAD cases.
CAD 12.79 s, pipeline 30.66 s. Fourteen real edit/restore transactions
replace the earlier eighteen. All seven nominal YAML geometry blocks
are byte-identical; reusable geometry factories and defaults unchanged.
No independent tolerances were changed.

Exact DEV `7ac95eb2da60f73fba0681dadd5f3b335e7935e3` ordinary run
50327888896 passed seven baseline cases and 143 Pages tests
(pipeline 20.35 s); independent full affected run 50327963407 passed
seven full cases and 143 Pages tests (pipeline 25.04 s).
Build `8031a006c6120e33f48cb1125f750741e7367d7f`, renderer
50328155003, writer 50328319383, deployment 50328395856 all passed.
Exact DEV receipt at Pages `22cf9f9846962a9497552748d1b9dfc18ad20326`.
## MAIN acceptance

Promotion #573, run 50328663381, passed 760 software tests and all
82 full CAD cases (244.36 s CAD, 259.98 s pipeline). MAIN source
`bf16ba5060e3e0044789b5d3d56f5a64f78db484` passed permanent build
50329955761: 760 software tests and 82 baseline CAD cases (120.13 s
CAD, 132.58 s pipeline). Renderer 50330734210 and trusted publication
50330863631 passed. These are separate workloads, not a controlled
performance comparison.

The maintainer has not individually approved the selected saved inputs.
Preserve the accepted geometry and reusable factories. Do not extend
this parameter reduction to other products without a concrete request.
