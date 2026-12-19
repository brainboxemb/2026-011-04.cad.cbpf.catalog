# Change 0131 — Refresh S128 scheduling weights

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; no controlled total performance improvement |

## Objective

Refresh measured scheduling hints for all 54 active S128 cases without changing worker count or verification.

## Previous situation and problem

Old weights used fallback values for expensive Detailed V1/V2 cases. The previous full worker times were 214.02/318.43/364.06 s, showing an uneven allocation. Baseline worker times were 127.46/152.67/136.33 s.

## Implemented changes

Use the existing refresh tool on exact successful baseline and full artifacts with matching source, pins and complete case IDs. Replace only the measured weight file; preserve three workers, partition algorithm, requirements and verification profile.

## Verification method

Verify all 54 finite positive durations in both profiles and byte equality of the committed/generated weights. Replay the previous durations, then run full candidate and permanent ordinary/independent checks. Compare only equivalent profiles and distinguish replay from measured time.

## Verification results

| Measurement | Before | After / replay |
| --- | ---: | ---: |
| Full worker spread (s) | 214.02 / 318.43 / 364.06 | 298.64 / 298.29 / 298.69 (replay) |
| Baseline worker spread (s) | 127.46 / 152.67 / 136.33 | 138.77 / 138.72 / 138.63 (replay) |
| Measured baseline CAD | 152.98 s | 97.51 s |
| Measured full CAD | 364.37 s | 540.40 s |
| Measured baseline pipeline | 165.02 s | 112.39 s |
| Measured full pipeline | 379.41 s | 555.97 s |

The exact candidate and permanent 54/54 checks passed. Full weights for Detailed V1/V2 were refreshed to 58.601/85.645 s, baseline to 15.422/11.777 s, from fallback 1 s.

## Deviations and limitations

The replay is not measured performance. Prior baseline/full runners had different EPYC CPU models and the later full run used a different Intel runner. The full observed duration increased substantially; causality is not isolated. A balanced estimate does not demonstrate a durable system speedup.

## Conclusion and acceptance

Accepted via [#405](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/405) at DEV `761d853f61b611f89339483569d7bf55b702e864` and MAIN [#407](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/407). Weight coverage was corrected; the performance objective remains open.

## Remaining work

Investigate equivalent controlled full timings and worker distribution without reducing verification. Issue #10 stays open.

## Evidence

Before [48598212582](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48598212582) and [48598231523](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48598231523), artifacts 16429986969/16431166370. Tool blob `4202778d217151329305bfce2b9adeb6f8917073`, weight blob `2fc3944614f439157f1f4ae647eb254ac70edad5`. Candidate [48602801343](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48602801343), permanent [48604887258](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48604887258) and [48604919361](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48604919361), full artifact 16432509012. See #407 for exact timings.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0131-refresh-s128-scheduling-weights.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Objective and limits

Refresh only the existing measured scheduling hints for all 54 active cases using the successful ordinary baseline and independent full artifacts at the same exact source. No worker-count, partition algorithm, test selection, requirement, model, pin or workflow changes. No runtime improvement is assumed.

### Checkpoints and acceptance

1. Download exact workflow artifacts from 48598212582 (baseline, 54/54, 309 build tests, CAD 152.98 s / pipeline 165.02 s) and 48598231523 (full, 54/54, 309 build tests, CAD 364.37 s / pipeline 379.41 s). Verify the existing refresh tool's Git blob and use its validation of source, pins, status and case inventory. Both profiles must cover all 54 IDs with positive finite durations and no fallback weights.
2. Replace `modules/build/native-weights.json` with that tool's output. Preserve schema and evidence run IDs. Run all active models in full and the build module tests on the candidate. Check all 54 cases have weights, unchanged selection and three workers. Compare actual worker imbalance and CAD/pipeline timings with exact prior observations; runner variation and additional publication work prevent a controlled speed-up claim.
3. Governed integration only after successful candidate and current-base review. Require independent permanent full and ordinary DEV baseline. Review results and report any observed regression; never reduce verification to meet a timing target.
