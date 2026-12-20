# Change 0236 — Refresh measured CAD scheduling weights

| Field | Value |
| --- | --- |
| Status | Generated exact measured data; candidate acceptance pending |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Continue approved CI and CAD cost improvement |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| DEV base | `71f32f19be231a14d93d4e0a84be3c4bdc61bfcc` |
| Dependencies | Change 0235 must pass permanent DEV before integration; existing native_weights and dependency-safe partition |

## Summary

The current scheduling hints predate seven active CAD variants. The scheduler estimates each missing variant at one second, although some take over 30 seconds. Refresh the existing baseline and full weights from a successful matching pair of measured profiles. Keep three workers, all tests and the existing scheduling algorithm.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| 77 of 84 active variants have a measured weight. | All 84 active variants have measured weights for both profiles. |
| Missing Guide Rail Square uses a 1 s estimate; a full run measured 32.257 s. | Use measured durations as relative scheduling hints. |
| Full workload is imbalanced, e.g. 383.49 / 413.94 / 471.90 s across three workers in #632. | Reduce estimated maximum worker load without changing dependencies or test cases. |

Source pair: successful ordinary DEV [50596284683](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596284683) and independent full DEV [50596299633](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596299633), both at `f676d0af307055a59a8a5a27bd042897a564a078`. Their host reports bind exact plans, identical model inventory, toolchain and observed image. Current model sources and root pins have not changed. The existing `native_weights.py` CLI generates both profiles from these archives.

Offline replay uses actual held-out variant durations, not a measured runtime improvement. The existing dependency grouping remains unchanged.

| Held-out run | Profile | Previous max sum (s) | New max sum (s) | Predicted reduction |
| --- | --- | ---: | ---: | ---: |
| 50594625949 | Baseline | 121.52 | 115.90 | 4.62% |
| 50604208441 | Baseline | 185.17 | 178.73 | 3.48% |
| 50594666924 | Full | 347.92 | 308.13 | 11.44% |
| 50600173025 | Full | 318.68 | 289.30 | 9.22% |
| 50602157051 | Full | 471.67 | 431.58 | 8.50% |
| 50604220147 | Full | 365.28 | 327.79 | 10.26% |

## Requirements and verification

| ID | Requirement | Check and expected result |
| --- | --- | --- |
| R1 | Both weight profiles must cover exactly the current 84-case inventory. | Run existing refresh CLI with exact source pair; compare generated IDs to plans. |
| R2 | Use positive measured durations with exact provenance. | Validate source, plan digests, pins, runtime digest, successful host and variant profiles. Preserve both run IDs. |
| R3 | Keep three workers, dependency grouping, model selection, independent verification, tolerances and pins. | Git diff must affect only scheduling data, controlled request and documentation. Run existing Build tests and all 84 full cases on candidate. |
| R4 | Measure actual candidate and permanent workloads before accepting performance claims. | Record CPU, actual worker times, CAD and pipeline durations and missing-weight count. Compare only like profiles and state runner variability. |

## Out of scope

No new scheduler, worker-count tuning, geometry, runtime upgrade, verification changes, EXP or NRK. No claim that scheduling alone meets 90 s baseline or 240 s full target.

## Rollout

1. Reserve change and validate exact profiles from retained archives.
2. Run the existing weight-refresh CLI; commit its generated JSON unchanged.
3. Run Build tests and full active catalog candidate. Hold integration until Change 0235 permanent DEV passes.
4. Integrate with /merge; measure ordinary and independent DEV and later MAIN.
5. Record actual coverage, comparison limits and remaining bottlenecks.

## Risks and rollback

Runner CPU and co-scheduled load vary. Relative model times may move, even with unchanged geometry. If the measured distribution degrades, restore the previous weights through normal integration. No verification result is reused because of a weight change.

## Open questions

- [ ] Exact candidate and permanent measured results.
- [ ] A controlled same-runner performance comparison remains separate from this scheduling refresh.
