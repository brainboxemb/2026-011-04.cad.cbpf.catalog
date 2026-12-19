# Step0021 — Latch verification specification

## Objective

Describe the fixed latch assembly and its independent body, sheet and reference checks.

## Previous situation and problem

The product has fixed geometry, not an editable dimensional model. The verification needed to describe its physical groups and actual sheet development evidence.

## Implemented changes

Documented Base (3 bodies), Handle (2) and Bail (3), with independent world bounds, volumes, frames, material and nominal reopen. Retained the original eight-body production STEP.

## Verification method

Checked all eight bodies, three physical groups and four sheet definitions at baseline and reopen; compared the original STEP.

## Verification results

The full candidate passed in 10.56 s CAD / 25.32 s pipeline (33 s job). Model creation took 5.08 s and reference comparison 2.65 s.

## Deviations and limitations

Handle and Bail have developed-feature counts, not a complete independent cutout coordinate proof. No joint motion, load, fatigue, physical fit or adjustable-input claim. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for the fixed source-pose product. No artificial edit or extra model root was introduced.

## Remaining work

Use separate design requirements for motion, fatigue or strength. Keep Markdown-only CI overhead under #259 rather than modifying latch geometry for performance.

## Evidence

Accepted on DEV on 2026-12-09. Issue #266, Change 0048, PR #267.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Full | cc803999 / [48287888461](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287888461) | Passed, eight bodies, three groups, four sheet bodies before and after reopen, eight-body STEP | 10.56 s | 25.32 s | 33 s |
| Merge policy | [48288066818](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288066818) | Passed | — | — | — |
| DEV build | [48288100428](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288100428) | Passed | — | — | — |
| DEV qualification | [48288116949](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288116949) | Passed | — | — | — |
| Branch cleanup | [48288104213](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288104213) | Passed | — | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0021-latch.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
