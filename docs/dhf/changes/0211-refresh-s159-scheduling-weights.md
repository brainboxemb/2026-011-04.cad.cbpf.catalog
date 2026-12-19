# Change 0211 — Refresh CAD scheduling hints for all 82 cases

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; retain the measured scheduling data |
| Author | ChatGPT, at maintainer request |
| Decision | Update the existing data file, not the scheduler |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `3a02dc238fd0f1e8d92d4d53c47d73a00f11481c` |
| Dependencies | Changes 0131, 0209, 0210 |

## Objective

Reduce imbalance among the three CAD workers by updating the measured scheduling data to the current catalog and toolchain.

## Previous situation and problem

The old scheduling file covered 54 of 82 cases. The other 28 received a one-second default estimate. The old measurements used CBPF S128 and SolidCraft 0.57.0, whereas the catalog uses S159 and 0.61.0. The slowest worker determines the batch duration.

## Implemented changes

Refreshed the existing data file from successful baseline and full runs of the identical DEV revision. All 82 cases now have a positive measured estimate for each profile. The scheduler, three workers, geometry, dependency pins and verification requirements were not changed.

## Verification method

Verify identical source, case IDs and toolchain in the two input profiles. Reproduce the weight file independently. Replay the existing partition algorithm on held-out profiles, then run all 82 full cases, ordinary DEV, independent full DEV and normal MAIN acceptance.

## Verification results

| Measurement | Before | After |
| --- | ---: | ---: |
| Baseline CAD | 153.03 s | 136.68 s |
| Full CAD | 469.11 s | 307.16 s |
| Full worker spread | 71.87 s | 28.27 s |

All 347 candidate build tests and 82 full cases passed. The first full DEV sample was 34.5% shorter. The held-out scheduling replay estimated 7.2–13.1% lower longest-worker time. That is a prediction, not a live benchmark. Later full DEV after Change 0212 took 291.00 s; after Change 0218 it took 366.59 s, and after Change 0222 it took 399.61 s.

## Deviations and limitations

The before/after runs used different runners and contention. The replay assumes case durations remain constant under reassignment. Later partial and complete refresh experiments gave inconsistent held-out results. No durable overall improvement can be attributed to the weight update alone.

## Conclusion and acceptance

Accepted on DEV and MAIN via #558 and combined promotion #563. Coverage of the current inventory is complete. The scheduling data was accepted, but the 240 s full and 90 s baseline goals were not met. The subsequent increase in full CAD time confirms that the performance problem remains.

## Remaining work

Retain the measured file until the architecture audit identifies a reason to change it. Profile individual expensive operations and measure equivalent inventories and profiles on comparable runners. Do not refresh weights after every minor model change.

## Evidence

Before: [50242431319](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242431319) baseline, [50242487602](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242487602) full. Candidate: [50249901001](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50249901001). After: [50251670598](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50251670598) baseline, [50251706605](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50251706605) full. Later 0212: [50277865689](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50277865689); promotion [50280395121](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50280395121); permanent MAIN [50283791143](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50283791143). Later 0218: [50336269801](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50336269801); 0222: [50465242820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50465242820). Input DEV `1341da245b5c2eb937365f9e5de445c79d5ff0b5`; accepted DEV `7590a396d82e98548ee1abc05e690a269634ece5`; weight blob `a4fda4131ad3360b2d251adb7c0572e1f262525e`.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0211-refresh-s159-scheduling-weights.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Use successful full and baseline profiles at the identical exact source, toolchain and case inventory. |
| R2 | Use the existing refresh tool; each of the 82 cases must have a positive finite hint in both profiles. |
| R3 | Keep the scheduler, worker count, model sources, dependency pins, verification and tolerances unchanged. |
| R4 | Retain generated-artifact dependency grouping and the exact case inventory; all existing build tests and all 82 full candidate cases must pass. |
| R5 | Measure actual worker balance in ordinary DEV, independent full DEV and normal MAIN acceptance; distinguish replay estimates and differing runners from controlled measurements. |


### Out of scope

No new scheduler, worker count, CAD model, toolchain, test-selection rule,
verification limit, publisher or workflow. Do not remove private
qualification cases. No guaranteed performance target.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1 | Inspect exact immutable baseline/full profiles and retained promotion receipt | Same DEV source, pins and 82 passing IDs |
| R2 | Execute existing refresh tool on the verified required profile fields and independently compare Git blob identity to output from the complete fetched profiles | Exact expected weight file, 82 positive finite values per profile |
| R3 | Review candidate diff and run all build software tests | Only scheduling data, work request and change documentation changed |
| R4 | Existing partition tests and full candidate CAD batch | 82/82 passing, three workers, zero missing hints |
| R5 | Permanent ordinary DEV and independent full DEV; normal MAIN promotion and build | All gates pass; report actual worker balance and pipeline times |


### Risks and rollback

Measurements can become stale as the catalog and toolchain evolve.
A more balanced replay does not guarantee a faster live batch.
Keep the existing fallback and scheduler validation. If the change is
unsafe or unjustified, restore the previous weight data via normal
source integration; do not lower verification requirements.
