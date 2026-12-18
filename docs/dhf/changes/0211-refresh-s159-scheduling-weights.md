# Change 0211 — Refresh CAD scheduling hints for all 82 cases

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; retain the measured scheduling data |
| Author | ChatGPT, at maintainer request |
| Decision | Update the existing data file, not the scheduler |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `3a02dc238fd0f1e8d92d4d53c47d73a00f11481c` |
| Dependencies | Changes 0131, 0209, 0210 |

## Summary

The catalog now runs 82 CAD cases, but its scheduling hints cover only 54.
The remaining cases receive a one-second default estimate. Refresh the
existing weights using the latest successful baseline and full measurements.
Keep three workers, the same partition algorithm and all verification.

## Problem

The existing weights were measured with CBPF S128 and SolidCraft 0.57.0.
The current catalog uses S159 and 0.61.0. In run 50242431319 the three
workers took 122.31, 152.77 and 121.28 s. In independent full run
50242487602 they took 432.53, 396.82 and 468.69 s. The last worker
determines the batch completion time.

## Behaviour

| Current | Proposed |
| --- | --- |
| 54 measured hints; 28 one-second defaults | 82 measured positive hints per profile |
| S128 / 0.57.0 measurements | S159 / 0.61.0 measurements |
| Existing three-worker longest-first partition | Unchanged |
| Independent full and ordinary baseline checks | Unchanged |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Use successful full and baseline profiles at the identical exact source, toolchain and case inventory. |
| R2 | Use the existing refresh tool; each of the 82 cases must have a positive finite hint in both profiles. |
| R3 | Keep the scheduler, worker count, model sources, dependency pins, verification and tolerances unchanged. |
| R4 | Retain generated-artifact dependency grouping and the exact case inventory; all existing build tests and all 82 full candidate cases must pass. |
| R5 | Measure actual worker balance in ordinary DEV, independent full DEV and normal MAIN acceptance; distinguish replay estimates and differing runners from controlled measurements. |

## Out of scope

No new scheduler, worker count, CAD model, toolchain, test-selection rule,
verification limit, publisher or workflow. Do not remove private
qualification cases. No guaranteed performance target.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1 | Inspect exact immutable baseline/full profiles and retained promotion receipt | Same DEV source, pins and 82 passing IDs |
| R2 | Execute existing refresh tool on the verified required profile fields and independently compare Git blob identity to output from the complete fetched profiles | Exact expected weight file, 82 positive finite values per profile |
| R3 | Review candidate diff and run all build software tests | Only scheduling data, work request and change documentation changed |
| R4 | Existing partition tests and full candidate CAD batch | 82/82 passing, three workers, zero missing hints |
| R5 | Permanent ordinary DEV and independent full DEV; normal MAIN promotion and build | All gates pass; report actual worker balance and pipeline times |

## Evidence

Baseline source run 50242431319; independent full run 50242487602.
Both profiles identify exact DEV `1341da245b5c2eb937365f9e5de445c79d5ff0b5`,
CBPF `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f` (step0159),
SolidCraft 0.61.0 and container 0.3.14. The baseline profile is
`dev/performance.json` in build commit
`37f6fa1b68d6526fee6047657a78fb63d6deceba` (blob
`bad3607163e7290c3fc856dec210f5681d504620`). The independent full
profile was retained through the exact promotion receipt in
`main/qualification/performance.json` of build commit
`8e8c993c539192f5fc1d7b8bc3f2e364443f4b8e` (blob
`e10c88acdee21079ddf125f7c1762f6753790b8f`).
Both profiles have 82 unique passing cases, identical IDs and pins.

The existing refresh tool matches Git blob
`4202778d217151329305bfce2b9adeb6f8917073`. Its executed output,
using the required fields extracted from both profiles, has Git blob
`a4fda4131ad3360b2d251adb7c0572e1f262525e`.
Independent generation directly from both full retrieved profiles
produces the same blob. No durations were invented.

### Held-out scheduling replay

The exact completed plan has no generated-artifact execution dependency
groups. Replay the existing partition algorithm and sum observed variant
durations from independent held-out runs using each schedule.

| Held-out run | Old longest worker | Refreshed longest worker | Replay change |
| --- | ---: | ---: | ---: |
| MAIN baseline 50248227204 | 186.889 s | 164.215 s | -12.1% |
| Earlier DEV baseline 50146535964 | 166.153 s | 144.471 s | -13.1% |
| Earlier independent full 50146558230 | 421.121 s | 390.624 s | -7.2% |

The replay assumes durations do not change under a different assignment.
It is not a measured improvement. The actual candidate and permanent
runs may use different machines and experience contention.

## Rollout

1. Reserve this change and commit the exact generated weight file.
2. Run the existing build tests and all 82 full cases on the candidate.
3. Review the exact candidate and integrate through the prescribed merge
   workflow. Run ordinary DEV and independent full verification.
4. Promote through the normal MAIN gates and record actual results.

## Risks and rollback

Measurements can become stale as the catalog and toolchain evolve.
A more balanced replay does not guarantee a faster live batch.
Keep the existing fallback and scheduler validation. If the change is
unsafe or unjustified, restore the previous weight data via normal
source integration; do not lower verification requirements.

## Open questions

- [x] Candidate results and complete scheduling coverage.
- [x] Permanent DEV and MAIN acceptance and actual timing.

## Implementation checkpoint

Committed weight blob `a4fda4131ad3360b2d251adb7c0572e1f262525e` matches the locally executed existing refresh tool exactly. Both profiles have 82 positive finite values and no fallback cases. No executable source or model changes. The branch requests all models, full verification and build-module tests, following Change 0131. Candidate CI is pending.

## Permanent acceptance

The full candidate #558 passed 347 build tests and all 82 CAD cases in
[50249901001](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50249901001).
The merge workflow integrated DEV at
`7590a396d82e98548ee1abc05e690a269634ece5`.
All 82 cases have measured hints in both profiles.

| Run | CAD build and verification | Total build pipeline | Worker times (s) |
| --- | ---: | ---: | --- |
| 50242431319, before, baseline DEV | 153.03 s | 169.99 s | 122.31 / 152.77 / 121.28 |
| 50242487602, before, full DEV | 469.11 s | 486.04 s | 432.53 / 396.82 / 468.69 |
| 50249901001, candidate full | 397.86 s | 420.13 s | See run |
| 50251670598, baseline DEV | 136.68 s | 154.53 s | 136.36 / 127.04 / 126.76 |
| 50251706605, full DEV | 307.16 s | 321.48 s | 286.54 / 278.64 / 306.91 |
| 50277865689, full DEV after 0212 | 291.00 s | 311.28 s | 230.91 / 265.93 / 290.71 |
| 50280395121, combined promotion | 173.86 s | 185.42 s | See run |
| 50283791143, permanent MAIN | 136.84 s | 150.73 s | 136.49 / 126.30 / 124.91 |

The first full DEV sample after refreshing hints was 34.5% shorter
than the preceding full run. Worker spread fell from 71.87 s to
28.27 s. The machines and workload contention can differ; the
measurements do not isolate the effect of scheduling.

Promotion #563 combined this change with the fixed worktop pilot
(0212). The exact full evidence for DEV
`38bc46e18e8f2ceb599feea11ed5aa7be1a9458a` is retained in
MAIN build `4d0cb27a2b6cdd4761568139d68184d8afb49ab2`.
MAIN source `c0c353e5e56b5676605fec5fa498a8c9ff11bf13`
passed 749 software tests and all 82 baseline cases.
Renderer 50284441572, trusted publication 50284587033 and deployment
50284653475 passed. MAIN's build commit preserved DEV and EXP tree
identities; the website commit
`15610a9c5077c0ab72e7d60557c04d5cd69d18dd` preserved DEV, EXP and TEST.

### Decision

Retain the 82-case measured file. A later scheduling replay using
three full profiles gave mixed results when only the fixed worktop
weights were updated. A complete refresh was also inconsistent on
held-out runs. Do not refresh after every minor model change.
The existing partition algorithm and three workers are unchanged.
Further scheduling and performance work is parked by maintainer direction.
Retain the current file unless a specific release-blocking defect is shown.
