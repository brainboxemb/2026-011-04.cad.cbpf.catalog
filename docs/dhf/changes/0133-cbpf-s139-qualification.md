# Change 0133 — Qualify CBPF S139

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; later promotion separate |

## Objective

Qualify the exact accepted S139 CBPF dependency before adopting its new CAD capabilities.

## Previous situation and problem

S138 had been accepted with SolidCraft 0.61.0. S139 became available and required a full catalog candidate check before use in the MFT feature-pattern work.

## Implemented changes

Change only the CBPF snapshot and immutable version fields to S139. Keep the SolidCraft version/image, model sources, references, limits, scheduling and workers unchanged. The MFT feature-pattern diagnostic remains separate.

## Verification method

Check the upstream archive and expected runtime identity, run all modules and 54 full cases at the exact candidate, then ordinary and independent permanent DEV gates. Do not modify models or relax acceptance limits.

## Verification results

Exact candidate [48840328234](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48840328234) succeeded; #412 merged. Permanent ordinary [48841627191](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48841627191) and independent [48841644527](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48841644527) succeeded at the accepted DEV revision. The original record does not contain final measured times or per-case counts; no new timings are inferred from workflow success.

## Deviations and limitations

Upstream agent publication alone failed because its source moved; upstream qualification/archive and extended run passed. No S139 MAIN promotion was authorized by this change. A successful dependency check does not demonstrate a speedup or adoption of new feature APIs.

## Conclusion and acceptance

Accepted on DEV via [#412](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/412) at `a4ba8459b17ab1061321df5b056b274dc8884da1`. Production model geometry remained unchanged.

## Remaining work

See the separate MFT pattern diagnostic #286 and upstream #939 before changing model construction.

## Evidence

S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, upstream accepted source `fe15634f097e096fe3dd83fd51c3e8608ae1b437`; upstream primary 48836088010 and extended 48837197693. Candidate `3b88469eb0d5dc8a9245942d5fbbd88d9f26763b`: [48840328234](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48840328234). Permanent [48841627191](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48841627191), [48841644527](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48841644527), [48841631811](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48841631811). Issue #411.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0133-cbpf-s139-qualification.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Objective and limits

Qualify exact accepted S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, source `fe15634f097e096fe3dd83fd51c3e8608ae1b437`. Primary 48836088010 qualification and archive jobs passed; agent publication alone failed (Publication source moved). Extended 48837197693 passed. SolidCraft 0.61.0 and Docker v0.3.14 unchanged. No model, reference, tolerance, worker or scheduling changes. EXP and TEST stay unchanged. No S139 MAIN promotion authorized.

### Checkpoints and acceptance

1. Reserve change and verify archive and exact upstream evidence.
2. Change only CBPF pin fields and select all modules and 54 full cases in exact work-branch build.yml. Preserve independent reference and edit checks.
3. Require green exact candidate, expected image digest and complete scope. Review current DEV and S138 stable publication before /merge. Require ordinary and independent permanent DEV gates, record publication and measured timings.
4. Separately test MFT pattern construction under #286 and upstream #939 in a non-public diagnostic; trial bevel is not part of this dependency change. Preserve production geometry and historical references.
