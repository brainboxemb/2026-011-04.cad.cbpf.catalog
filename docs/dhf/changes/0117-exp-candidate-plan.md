# Change 0117 — Exact EXP candidate plan routing

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; actual isolated EXP build and Pages demonstrated |

## Objective

Allow a temporary EXP review to resolve its build plan while preserving exact candidate identity and permanent publication restrictions.

## Previous situation and problem

Actual EXP PR #387 passed all software suites and selected one owner, but the plan resolver rejected its temporary source ref before CAD. Treating the PR as the permanent EXP branch would hide the actual source.

## Implemented changes

The shared CI runner forwards explicit PR base identity through the existing pipeline. The resolver accepts a temporary source for EXP only with an EXP base and records the actual candidate ref and SHA. Permanent EXP and generated publication guards are unchanged. Identical accepted source/test files were transferred to the EXP reconciliation candidate.

## Verification method

Test valid temporary EXP routing, missing/wrong base, permanent sources and cross-scope rejection. Exercise one DEV Bolted Flange with build/CI tests, then actual EXP PR and ordinary publication. Compare generated scope trees and website provenance.

## Verification results

Initial CI failed before merge because of an extra quote in a new test assertion; corrected without changing the model or acceptance. Final DEV integration and permanent gates passed. Exact EXP candidate [48555619107](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555619107) passed; ordinary EXP and cleanup succeeded. Generated build changed only EXP; MAIN, DEV and TEST trees were identical to the parent. Stable Pages published one Bolted Flange owner with exact EXP provenance.

## Deviations and limitations

The historical EXP S121 pin was intentionally retained. Public HTTP was not independently verified. This is source routing and scope isolation, not a new CAD capability.

## Conclusion and acceptance

Accepted via [#388](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/388) at DEV `fd07d5d1d0341fcddc5ab5399551f2b74091ac26`. EXP [#387](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/387) merged `6cf99228adae1311e871c209b8901f0963211efc`. Issue #383 closed.

## Remaining work

Keep experiment source and publication isolated. The separate Change 0116 remains on EXP, not copied into DEV.

## Evidence

Initial [48554462058](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48554462058) and [48555171935](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555171935); DEV [48555742334](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555742334), [48555761787](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555761787), [48555746500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555746500). EXP candidate `d9f47001752035e0269698317484858a562bf0e5`: [48555619107](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555619107), ordinary [48555894804](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555894804), cleanup [48555898982](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48555898982), Pages [48556072916](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48556072916). Build `ba5f9a4613cdedf4cac4f4ea29799d940b52df0c`.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0117-exp-candidate-plan.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Acceptance

- CI runner forwards the PR base identity to the existing build pipeline; the plan resolver accepts a temporary source for EXP only with an explicit EXP base, retains its actual source ref and SHA, and rejects missing/wrong base, permanent sources or cross-scope routes.
- Permanent EXP plans still require the EXP ref; publisher remains unchanged and rejects temporary source refs and mismatched plans. No PR publication or independent DEV qualification in EXP.
- Existing build and CI module suites pass; one full DEV Bolted Flange build verifies normal execution. Permanent DEV impact checks unchanged.
- Transfer identical shared changes to #387; verify actual EXP PR, then exact ordinary EXP and Pages publication under Change 0116.
