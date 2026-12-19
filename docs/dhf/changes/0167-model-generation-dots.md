# Change 0167 — Show CAD generation as a dot on model cards

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; promoted via #472 |

## Objective

Show generation separately from verification and physical design status.

## Previous situation and problem

Built and TEST badges were ambiguous; Family identifies variant grouping, not generation.

## Implemented changes

Replaced Built/TEST badges with accessible green/red/grey generation dots; retained Family on multi-variant owner cards. Red on explicit failed generation including stale preview, green on successful generation, grey unknown. Aggregate owners red if any failed, green only if all passed.

## Verification method

Check card rendering, historical compatibility, accessible labels and mixed variant outcomes; retain separate detail verification status.

## Verification results

PR #473 exact CI 49088943873 and Pages 49088943783 passed; ordinary DEV 49089023546 and independent 49089031179 passed. Included in #472 after title repair.

## Deviations and limitations

Permanent green refers to retained successful published artifact, not every newer attempt. No separate current live-card visual proof recovered here. No CAD or selection changes.

## Conclusion and acceptance

Accepted at 67f459df22cce169cd20fee522b508ee460a7644; MAIN renderer included in ee601699ef09980c21716eff4f5677af70684441.

## Remaining work

Preserve independent generation, verification, status and maturity indicators.

## Evidence

Historical runs: [49088943873](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49088943873), [49088943783](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49088943783), [49089023546](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49089023546), [49089031179](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49089031179), [49099950793](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099950793), [49099950868](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099950868).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0167-model-generation-dots.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Author | Catalog development agent |
| Decision | Maintainer, 2026-12-13 |
| Issue | #468 |
| Base | ddc6cdd3b284d8d994c68e4aa9d6945c7ccde8e2 |
| Dependencies | Change 0164; existing durable build plan and TEST review results |

### Summary
Remove the Built badge from model cards and retain Family for multi-variant models. Show a small green or red dot for CAD generation instead. Keep design status and maturity separate from generation.

### Problem
Built can mean physical manufacture to a reader. Family identifies a model with multiple variants and must remain independent of generation.

### Behaviour
| Current | Intended |
| --- | --- |
| Built or Family badge | One generation dot beside the preview; retain Family only for multi-variant owners |
| TEST badge mixes generation and verification | Dot describes generation only; detail page retains both results |
| Design classification | Neutral text labels on cards; independent of generation |

### Requirements
| ID | Requirement |
| --- | --- |
| R1 | Every model and variant card must show one generation dot and no Built or TEST badge. Multi-variant owner cards must retain the Family badge; individual variant cards must not show it. |
| R2 | A successful published CAD artifact is green. An explicit failed TEST generation is red, even when an older image remains. Unknown generation is grey. Verification failure must not change a successful generation to red. |
| R3 | A multi-variant owner card must be red if any variant failed, green only if all variants passed, and grey otherwise. |
| R4 | The dot must have a text tooltip and accessible name. Status and maturity must remain visible when present. |
| R5 | Older metadata without classification must remain renderable. Existing technical evidence and publication policy must remain unchanged. |

### Out of scope
CAD geometry, model status assignments, verification criteria, build selection policy and storing failed permanent builds.

### Verification
| Check | Covers | Method and expected result |
| --- | --- | --- |
| V1 | R1, R4 | Render category and variant cards; check the generation marker, Family on owner cards only, and absence of Built and TEST badges. |
| V2 | R2, R3 | Test successful artifact, failed current attempt with stale or absent preview, successful generation with failed verification, missing evidence and mixed variant results. |
| V3 | R4, R5 | Existing classification, historical compatibility and Pages tests remain green; render existing durable scopes without running CAD. |

### Rollout
1. Reserve this change and select Pages tests only.
2. Update the shared card, generation state and rendered output checks.
3. Accept on DEV, then use the regular MAIN renderer promotion. Site-only changes select the Pages module on DEV; MAIN retains its existing promotion gates.
4. Verify actual published cards on MAIN and DEV and retained TEST when available.

### Risks and rollback
Permanent scopes retain their last successful generated result. A green dot is not a claim that every newer CI attempt succeeded or that a model was physically made. TEST carries explicit failed generation evidence. Revert this presentation change through the normal PR process if the dot or labels are misleading.
