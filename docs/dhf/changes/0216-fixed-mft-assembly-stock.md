# Change 0216 — Keep the installed MFT worktop thickness fixed

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN |
| Author | ChatGPT, at maintainer request |
| Decision | Keep the installed 18 mm stock fixed; retain the guide length input |
| Issue | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559) |
| Base revision | `e1dc94999715b57d8dfcfbb730d3e076df344ecb` |
| Dependencies | CBPF S159; Change 0212 fixed worktop; current MFT family |

## Objective

Keep the installed MFT's selected 18 mm board stock fixed while preserving adjustable guide rail length and separately configurable parts.

## Previous situation and problem

The installed assembly exposed board thickness as if its fitted supports and boards were interchangeable. Two thickness edits repeated assembly checks. The fixed standalone board had already been accepted under 0212.

## Implemented changes

Use one shared fixed thickness in the installed root and retain guide_rail_length_mm as its only saved input. Leave child factories and separately exported part and subassembly inputs unchanged. Keep all nominal 24 bodies, references and existing guide-state checks.

## Verification method

Verify the exact saved parameter table and all original nominal geometry, poses, material, holes and interference. Edit guide length 800→820→800 mm; verify the guide Y bounds and unchanged other envelopes. Retain historical STEP, worktop profile, saved reopen and exploded view. Run all 23 MFT family cases.

## Verification results

| Complete assembly full case | Before | Candidate |
| --- | ---: | ---: |
| Model elapsed | 128.85 s | 58.75 s |
| Guide edit / restore | 0.49 / 0.52 s | 0.58 / 0.22 s |
| Thickness edit / restore | 16.26 / 14.18 s | Not performed |
| Total edits | 4 | 2 |

All 23 candidate cases passed, not the initial estimate of 20. The other 22 variant sources and contracts were unchanged. Independent DEV assembly elapsed 56.77 s; MAIN promotion 75.78 s. A later full DEV sample (50465242820) measured 84.31 s for the still-active older fence assembly.

## Deviations and limitations

Runner and batch conditions differ. Removing two edits did not prove the entire observed reduction was caused by this change. The new wooden fence and physical fit were explicitly outside scope. The historical STEP and repeated assembly checks remain expensive.

## Conclusion and acceptance

Accepted on DEV and MAIN via #570 and #571. The fixed installed stock and guide length adjustment passed unchanged nominal and edited geometry requirements. Sustained assembly speed improvement has not been demonstrated.

## Remaining work

Integrate the intended wooden fence from #537 before further model-specific optimization. Then review repeated fixed-part checks and the historical STEP import under #10, retaining independent requirements and equivalent proof. Do not remove useful standalone stock inputs.

## Evidence

Before [50290006536](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50290006536); candidate [50294053786](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50294053786) (143 Pages tests, 23 full; 59.28 s CAD / 75.73 s pipeline); ordinary DEV [50295310352](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50295310352), independent [50295340667](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50295340667) (23 cases; 56.93 and 57.28 s CAD). DEV `5ffc953154c9cc9e3127ad21d4793918cb28b354`; promotion [50324830381](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50324830381) (760 tests, 82 full), MAIN [50326351746](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50326351746) (82 baseline). MAIN `47af6a1f84396c162bfcd008b7788ee2b938bfff`; Pages [50327247421](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50327247421) / [50327434100](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50327434100) / [50327533315](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50327533315).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0216-fixed-mft-assembly-stock.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | The complete MFT must have exactly one user input, guide_rail_length_mm, nominally 800 mm. Worktop stock must be 18 mm. |
| R2 | Retain all 24 nominal bodies, hierarchy, volumes, poses, materials, bores and interference limits. |
| R3 | At guide length 820 mm, only the guide length and its two Y bounds must change. Restore 800 mm and retain every current guide-state inspection. |
| R4 | Retain the immutable historical STEP comparisons, all worktop rim/profile checks, saved nominal reopening and stored exploded view. |
| R5 | Do not remove any separate part or subassembly input or independent verification contract. |
| R6 | Pass all 23 MFT family cases in full candidate verification and the normal permanent DEV and MAIN gates. |


### Out of scope

No new fence design or physical fit approval. The separate wooden fence review
#537 is unchanged. No CBPF pin, CAD tolerance, reference, verification framework,
worker or scheduling change. Do not remove useful independent stock inputs from
standalone work-surface or fence subassembly documents.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1 | Existing exact saved parameter table and forbidden parameter check | Only guide_rail_length_mm, unit mm, value 800; no worktop_thickness_mm |
| R2 | Unchanged nominal assembly block and saved document | All 24 closed bodies; original 0.01 mm, 0.05 mm³ and 1e-8 frame limits; no unintended overlaps |
| R3 | Existing edited placement, worktop, rail, bracket, support, fence and interference checks | Guide Y range -410..410 and -400..400 after restore; all other envelopes unchanged |
| R4 | Existing independent worktop, pinned STEP and stored view checks | Same holes, slots, surfaces, historical profile witnesses and 24 displayed transforms; original limits |
| R5 | Diff plus full family test | No child source or child expectation changes; all 22 other cases pass |
| R6 | Explicit work-branch request for the MFT owner and Pages tests, full verification; automatic DEV selection; complete promotion | All 23 family cases pass; normal 82-case MAIN gate remains |


### Risks and rollback

The selected-root binding might still publish an unintended numeric field.
The exact saved parameter contract must fail in that case. Fixed thickness
might alter symbolic construction history; the independent geometry and
reference checks must pass without any tolerance change. The child models
remain separately adjustable. Revert the change through normal integration
if the installed model no longer meets its nominal or guide-edit contract.
