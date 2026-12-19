# Change 0114 — Restore isolated EXP architecture

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; live EXP activation completed separately |

## Objective

Restore an isolated experimental source and publication lane using the existing shared infrastructure.

## Previous situation and problem

The standalone catalog had omitted explicit EXP configuration. Its historical branch retained 85 commits not on DEV and could not safely be reset or merged wholesale. A real experiment needs one active owner and isolated output.

## Implemented changes

Restore explicit experimental: exp, persistent one-owner full/regression selection, exact-source ordinary routing, temporary EXP PR integration and cleanup, and complete EXP-only generated publication. Reuse shared discovery, build, publisher and stable renderer. Reject cross-lane merges and keep independent DEV qualification out of EXP.

## Verification method

Test exact source, selection, PR isolation, cleanup and invalid integration routes. Use a real local Git remote to show complete EXP scope replacement and unchanged siblings. Run full DEV candidate and permanent gates before stable activation.

## Verification results

Candidate passed 531 software tests plus one existing skip and 52/52 full cases (243.34 s pipeline); read-only Pages passed. Permanent DEV baseline and full qualification passed 52/52, with 49 public variants. Promotion #385 installed the stable dispatcher and renderer.

## Deviations and limitations

The historical EXP ref remained unchanged by this DEV delivery. A local Git fixture does not establish live EXP publication. Reconciliation and the actual one-owner publication were completed under Changes 0116 and 0117.

## Conclusion and acceptance

Accepted via [#384](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/384) at DEV `c84f7152d39608023019e0d05da7123adce89500` and MAIN [#385](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/385). The shared isolated route is implemented.

## Remaining work

Retain the historical EXP branch and pin. See 0117 for live activation; never merge EXP into DEV/MAIN.

## Evidence

Prior EXP `122ec9e2055ef0308813921fadf8a3e650f93757`; candidate `36e5ebf48817753fec6c2a523105efc7876c7293`: [48545080295](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48545080295), Pages [48545080158](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48545080158). Permanent [48545989282](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48545989282), [48546014861](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48546014861). Issue #383.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0114-restore-exp-lane.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Checkpoints and acceptance

1. Preserve existing EXP ref 122ec9e2055ef0308813921fadf8a3e650f93757 and its 85 commits not on DEV. Do not reset, merge or activate it during this DEV architecture change. Existing i004 experiment history stays intact.
2. Extend existing unit tests for exact source, explicit one-owner EXP selection, namespace and PR isolation, rejected cross-lane merges, eligible cleanup and full experimental publication. A real local Git remote test must show EXP output replaces its entire prior scope while MAIN, DEV and TEST trees and all other source refs are unchanged. No publication of independent qualification or stale source.
3. Full DEV PR qualification (modules: all, models: all, verification: full) because root configuration and shared CI/build policy change. No CAD source, verification requirements, pins, activation flags or DEV/MAIN policy relaxation. Normal permanent checks remain.
4. Activate the dispatcher by normal stable promotion (#178/#378) before using new EXP merge routing. Reconcile the existing divergent EXP branch with accepted infrastructure in a separate governed change; select one actual experimental owner and verify live build/exp and /exp/ website. Do not imply those are active from a DEV candidate.
