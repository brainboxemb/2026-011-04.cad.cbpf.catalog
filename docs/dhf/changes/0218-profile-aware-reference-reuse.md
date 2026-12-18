# Change 0218 — Reuse linked STEP comparisons after profile checks

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; MAIN promotion #575 pending |
| Author | ChatGPT, at maintainer request |
| Decision | Allow existing linked-definition reuse only after independent profile coverage is established |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `7ac95eb2da60f73fba0681dadd5f3b335e7935e3` |
| Dependencies | Existing occurrence audit and profile checks; CBPF S159 |

## Summary

The two Basic Wood LED Display assemblies contain repeated identical brackets.
The verification code compared each bracket separately because unrelated panel
placements prevented reuse. Allow the existing linked comparison method when
the panels have already passed independent profile checks. All physical
placements, reference checks and tolerances remain required.

## Problem

The accepted MAIN qualification for Change 0216 (build
`4b953cda2ae786f8a84e09e740f2f0bb4984a387`) made eight direct bracket
comparisons for each assembly. Those brackets share linked definitions and
constant relative rigid poses. Five panel occurrences have different relative
frames, which prevented reuse across the entire assembly even after their
independent profile checks passed.

## Behaviour

| Before | After |
| --- | --- |
| Any ineligible group prevents linked reuse. | An ineligible group does not block reuse if every member passed independent profile verification and the definition mapping remains one-to-one. |
| Eight direct bracket comparisons per Basic display. | One representative comparison and seven linked placement checks when the existing deviation and pose bounds pass. |
| Unsafe or incomplete evidence requires direct comparison. | Same fallback; historical correction retains its separate check. |

## Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve matching, closed inventories, one-to-one definition mapping and all tolerances. | Existing full CAD cases pass with the original contracts; ambiguous groups retain direct fallback. |
| R2 | Allow profile-covered groups to stop blocking linked reuse only after every member passes its independent profile check. | Regression tests cover complete and partial coverage and failed profiles. Only complete successful coverage enables reuse. |
| R3 | Keep representative deviation and pose bounds, direct fallback and V2's unique historical correction. | Near-limit regression uses direct fallback; correction regression checks the singleton and its separate proof. |
| R4 | Retain complete candidate and permanent evidence. | All 82 full cases, ordinary DEV, independent DEV, promotion and permanent MAIN gates pass. Inspect the reference reports and record the actual comparison counts. |

## Out of scope

No CAD construction, model contracts, exposed inputs, sampling spacing,
tolerances, profile definitions, scheduling or SolidCraft changes.

## Rollout

1. Reserve this record before implementation.
2. Move the linked-reuse decision after independent profile verification.
3. Exercise the four added regression tests and the complete CAD candidate.
4. Integrate through the existing DEV and MAIN gates, including publication.

## Risks and rollback

Reusing a comparison without complete evidence could hide a geometric
difference. Preserve the one-to-one and representative bounds and direct
fallback. Failed profile verification must never permit reuse. Revert
through normal change control if those requirements fail.

## Evidence

| Gate | Run | Tests and cases | CAD time | Pipeline |
| --- | --- | --- | ---: | ---: |
| Candidate #574 | 50328918657 | 354 build tests; 82 full cases | 409.45 s | 422.66 s |
| Ordinary DEV | 50336252621 | 354 build tests; 82 baseline cases | 181.37 s | 195.03 s |
| Independent DEV | 50336269801 | 354 build tests; 82 full cases | 366.59 s | 385.09 s |

Candidate source `883f91342dbd9206c9f9be94a5490a2a11b6194e`.
DEV source `001036468dafdfe8b889c8f97b770cac51ccdce8`.
DEV renderer 50337071341 and trusted publisher 50337202001 succeeded.
The DEV build plan records exact DEV source for all 79 public variants.
Three additional internal cases are included in CAD verification.

Both Basic displays passed their independent STEP checks. The recorded
direct comparison phase had one call for each assembly. Combined measured
time was 8.35 s on the candidate and 8.99 s on independent DEV, compared
with 58.58 s in the preceding observed sample. These are inclusive
operation times on different runners. Overall build time did not show a
controlled improvement. The full candidate took longer than the previous
promotion; do not infer a wall-clock saving.

## Open questions

- [x] Full candidate and independent DEV gates passed.
- [ ] MAIN promotion #575, permanent build and publication.
- [ ] Controlled overall performance improvement not established; no further benchmark requested.

The maintainer has parked further general design and performance optimization.
No further model changes or scheduling refresh are part of this delivery.
