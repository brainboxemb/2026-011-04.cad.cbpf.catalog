# i004 — CI, build and Pages integration

## Objective

Transfer the reviewed CI, build and Pages architecture from EXP into DEV without changing product geometry or verification requirements.

## Previous situation and problem

The former CI and publication paths required consolidation. EXP contained experimental selection behavior that could not be copied wholesale into DEV.

## Implemented changes

Transferred the reviewed module and site implementation, preserved the existing model tree and source configuration, and retained independent TEST rendering and authorized static publication. Later changes repaired notifications, lifecycle triggering and generated-output retirement.

## Verification method

Compared the actual Git trees and overlapping files, ran the affected module suites and CAD gates, and exercised publication, stale-preview fallback, review retirement and sibling-scope isolation.

## Verification results

The original transfer covered 67 module/site files and two workflow definitions. Later live tests showed current previews after failed verification and stale previews after failed generation. Closing the diagnostic removed only its review files and two index entries. Retirement removed 1,173 superseded files (151,729,821 bytes) while preserving retained blobs.

## Deviations and limitations

The first publication cutover missed delivery notifications and the lifecycle trigger did not start. Changes 0197–0198 repaired these defects. A successful integration alone had not demonstrated live publication. Active labor and equivalent overall performance gain were not measured.

## Conclusion and acceptance

The architecture transfer was accepted on DEV; later publication corrections have their own acceptance evidence. The delivery did not approve MFT geometry or resolve overall CI performance.

## Remaining work

Require a live current-source publication and a failure-path test for each relevant workflow change. Retain the original failed cutover evidence. Keep historical branch disposition under #517 separate from generated output cleanup.

## Evidence

| Gate | Run | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | ---: | ---: |
| Full exact-head PR | [48264503867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264503867) | 5.02 | 18.68 |
| Merge policy | [48264715601](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264715601) | — | — |
| Permanent DEV baseline | [48264747831](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264747831) | 0.94 | 13.55 |
| Independent DEV full verification | [48264767440](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264767440) | 4.26 | 16.86 |
| Branch cleanup | [48264752334](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264752334) | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/i004-ci-build-pages.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
