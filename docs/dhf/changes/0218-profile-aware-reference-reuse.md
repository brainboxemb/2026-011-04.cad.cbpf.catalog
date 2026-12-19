# Change 0218 — Reuse linked STEP comparisons after profile checks

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN |
| Author | ChatGPT, at maintainer request |
| Decision | Allow existing linked-definition reuse only after independent profile coverage is established |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `7ac95eb2da60f73fba0681dadd5f3b335e7935e3` |
| Dependencies | Existing occurrence audit and profile checks; CBPF S159 |

## Objective

Reduce repeated STEP comparisons of identical linked brackets in the Basic Wood LED Display assemblies without weakening independent geometry evidence.

## Previous situation and problem

Each Basic assembly performed eight direct bracket comparisons. Five separately positioned panel occurrences blocked linked reuse across the entire assembly even when their independent profile checks had passed.

## Implemented changes

Allow an otherwise ineligible group to stop blocking linked reuse only when every member passed its independent profile check and the definition mapping remains one-to-one. The eight brackets then require one representative comparison and seven linked placement checks when the original deviation and pose bounds pass. Keep direct fallback and the unique V2 historical correction.

## Verification method

Test complete, partial and failed profile coverage, ambiguous definition mapping, near-limit representative deviation and the V2 correction. Run all 82 full cases and permanent gates; inspect the actual comparison counts.

## Verification results

| Measurement | Earlier observed sample | Candidate | Independent DEV |
| --- | ---: | ---: | ---: |
| Combined direct comparison phase, two Basic assemblies | 58.58 s | 8.35 s | 8.99 s |
| Direct bracket comparisons per assembly | 8 | 1 | 1 |

All original STEP checks passed. Candidate full CAD: 409.45 s; ordinary DEV baseline: 181.37 s; independent DEV full: 366.59 s. MAIN promotion and permanent build passed with exact full evidence retained.

## Deviations and limitations

The comparison times are inclusive operation times on different runners, not wall-clock savings for the catalog. The complete full candidate was slower than the previous promotion sample. The local reduction in repeated comparisons did not establish an overall speedup.

## Conclusion and acceptance

Accepted on DEV and MAIN via #574 and #575. The number of redundant comparisons was reduced while preserving independent evidence. The overall 90/240 s performance goals remain unmet.

## Remaining work

Profile remaining expensive work separately, including Detailed display assembly generation and repeated edits. Require matched inventory, profile and runner conditions before claiming a durable reduction in total CAD time.

## Evidence

Candidate [50328918657](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50328918657) (354 build tests, 82 full). Ordinary DEV [50336252621](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50336252621); independent DEV [50336269801](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50336269801); promotion [50339321394](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50339321394); permanent MAIN [50340349331](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50340349331). DEV `001036468dafdfe8b889c8f97b770cac51ccdce8`; MAIN `3aed623954df7633bd52737d478df59efd53d81e`; MAIN renderer/writer [50341305177](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50341305177) / [50341506660](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50341506660).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0218-profile-aware-reference-reuse.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve matching, closed inventories, one-to-one definition mapping and all tolerances. | Existing full CAD cases pass with the original contracts; ambiguous groups retain direct fallback. |
| R2 | Allow profile-covered groups to stop blocking linked reuse only after every member passes its independent profile check. | Regression tests cover complete and partial coverage and failed profiles. Only complete successful coverage enables reuse. |
| R3 | Keep representative deviation and pose bounds, direct fallback and V2's unique historical correction. | Near-limit regression uses direct fallback; correction regression checks the singleton and its separate proof. |
| R4 | Retain complete candidate and permanent evidence. | All 82 full cases, ordinary DEV, independent DEV, promotion and permanent MAIN gates pass. Inspect the reference reports and record the actual comparison counts. |


### Out of scope

No CAD construction, model contracts, exposed inputs, sampling spacing,
tolerances, profile definitions, scheduling or SolidCraft changes.


### Risks and rollback

Reusing a comparison without complete evidence could hide a geometric
difference. Preserve the one-to-one and representative bounds and direct
fallback. Failed profile verification must never permit reuse. Revert
through normal change control if those requirements fail.
