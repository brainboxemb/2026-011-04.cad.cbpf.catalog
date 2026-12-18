# Change 0216 — Keep the installed MFT worktop thickness fixed

| Field | Value |
| --- | --- |
| Status | Candidate passed; merged to DEV, permanent gates pending |
| Author | ChatGPT, at maintainer request |
| Decision | Keep the installed 18 mm stock fixed; retain the guide length input |
| Issue | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559) |
| Base revision | `e1dc94999715b57d8dfcfbb730d3e076df344ecb` |
| Dependencies | CBPF S159; Change 0212 fixed worktop; current MFT family |

## Summary

The complete MFT represents the selected 18 mm MDF boards and their fitted supports.
Expose the guide rail length as the one saved-document adjustment.
Keep the existing construction and nominal dimensions, and verify both guide-length states.

## Problem

The installed model exposes board thickness as if the entire installed worktop
and its printed supports were interchangeable. The two thickness edit transactions
also repeat all assembly checks. The fixed standalone board is already accepted
under Change 0212. The earlier thickness measurements (16.91 s and 19.87 s for the
two transactions in run 50242487602) are not a prediction of the savings.

## Behaviour

| Current | Proposed |
| --- | --- |
| Complete assembly exposes stock thickness and guide length | Complete assembly exposes only guide length |
| Four edit/restore transactions | Two guide-length transactions, 800 to 820 to 800 mm |
| Subassembly and component design inputs | Unchanged; retain their own independent edit contracts |
| Installed nominal geometry, fit and reference evidence | Unchanged |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | The complete MFT must have exactly one user input, guide_rail_length_mm, nominally 800 mm. Worktop stock must be 18 mm. |
| R2 | Retain all 24 nominal bodies, hierarchy, volumes, poses, materials, bores and interference limits. |
| R3 | At guide length 820 mm, only the guide length and its two Y bounds must change. Restore 800 mm and retain every current guide-state inspection. |
| R4 | Retain the immutable historical STEP comparisons, all worktop rim/profile checks, saved nominal reopening and stored exploded view. |
| R5 | Do not remove any separate part or subassembly input or independent verification contract. |
| R6 | Pass all 23 MFT family cases in full candidate verification and the normal permanent DEV and MAIN gates. |

## Out of scope

No new fence design or physical fit approval. The separate wooden fence review
#537 is unchanged. No CBPF pin, CAD tolerance, reference, verification framework,
worker or scheduling change. Do not remove useful independent stock inputs from
standalone work-surface or fence subassembly documents.

## Source design

Read the exact S159 model-authoring guide and public assembly decorator and
Parameter contracts, including their executable examples. The occurrence at
and named exploded-view contracts were also reviewed. Selected root public
numeric class fields publish as independent inputs; imported fixed dimensions
do not. The root assembly already delegates stock-dependent construction to
its work-surface and fence assemblies. Pass one fixed shared dimension from
mft_dimensions.py to those existing calls and use it for the dog and guide
placement heights. Leave the child factories and their selected-root contracts
unchanged. No private API, topology ID, new wrapper or new geometric operation
is required.

The 18 mm worktop sets the installed board top at Z=18. The guide bottom remains
at Z=26.5 and the installed dog datum at Z=18. The existing guide length
parameter drives the interchangeable guide's extent along Y, centered at Y=0.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1 | Existing exact saved parameter table and forbidden parameter check | Only guide_rail_length_mm, unit mm, value 800; no worktop_thickness_mm |
| R2 | Unchanged nominal assembly block and saved document | All 24 closed bodies; original 0.01 mm, 0.05 mm³ and 1e-8 frame limits; no unintended overlaps |
| R3 | Existing edited placement, worktop, rail, bracket, support, fence and interference checks | Guide Y range -410..410 and -400..400 after restore; all other envelopes unchanged |
| R4 | Existing independent worktop, pinned STEP and stored view checks | Same holes, slots, surfaces, historical profile witnesses and 24 displayed transforms; original limits |
| R5 | Diff plus full family test | No child source or child expectation changes; all 22 other cases pass |
| R6 | Explicit work-branch request for the MFT owner and Pages tests, full verification; automatic DEV selection; complete promotion | All 23 family cases pass; normal 82-case MAIN gate remains |

## Rollout

1. Reserve this record before implementation.
2. Keep the 18 mm stock constant in the installed root only.
3. Update the independent parameter interface and guide edit sequence.
4. Keep all geometry checks at both guide states and retain historical results in Git.
5. Verify the complete 23-case family on this branch. Integrate only after the
   preceding Change 0215 promotion and permanent publication pass.

## Risks and rollback

The selected-root binding might still publish an unintended numeric field.
The exact saved parameter contract must fail in that case. Fixed thickness
might alter symbolic construction history; the independent geometry and
reference checks must pass without any tolerance change. The child models
remain separately adjustable. Revert the change through normal integration
if the installed model no longer meets its nominal or guide-edit contract.

## Open questions

- [x] Candidate results.
- [ ] Permanent DEV and MAIN results.
- [ ] Actual performance observations on comparable runners.

## Candidate checkpoint

The initial planning count was 20 variants. The actual owner inventory
contains 23: the complete assembly, five subassemblies and 17 parts.
No case was excluded. PR #570 at `c12c1eca785f121dc5fc628c457b3023d8ed229c`
passed 143 Pages tests and all 23 full CAD cases in run 50294053786.
The complete assembly passed its two guide-length edit states, all
nominal checks, the historical STEP profiles and stored exploded view.
The nominal assembly YAML block is byte-identical to the earlier one.
The other 22 variant sources and contracts are unchanged.

| Full assembly observation | #567, 50290006536 | #570, 50294053786 |
| --- | ---: | ---: |
| Model elapsed | 128.85 s | 58.75 s |
| Guide edit to 820 mm | 0.49 s | 0.58 s |
| Guide restore to 800 mm | 0.52 s | 0.22 s |
| Thickness edit to 20 mm | 16.26 s | Not applicable |
| Thickness restore to 18 mm | 14.18 s | Not applicable |

The two samples have different runner and batch conditions. The
observed reduction is not a controlled estimate. Candidate CAD batch
time was 59.28 s and pipeline time 75.73 s. After Change 0215 MAIN
deployment passed, the normal merge policy integrated DEV at
`5ffc953154c9cc9e3127ad21d4793918cb28b354`. Permanent checks remain open.
