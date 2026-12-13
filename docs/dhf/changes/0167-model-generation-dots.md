# Change 0167 — Show CAD generation as a dot on model cards

| Field | Value |
| --- | --- |
| Status | In progress |
| Author | Catalog development agent |
| Decision | Maintainer, 2026-12-13 |
| Issue | #468 |
| Base | ddc6cdd3b284d8d994c68e4aa9d6945c7ccde8e2 |
| Dependencies | Change 0164; existing durable build plan and TEST review results |

## Summary
Remove the Built badge from model cards and retain Family for multi-variant models. Show a small green or red dot for CAD generation instead. Keep design status and maturity separate from generation.

## Problem
Built can mean physical manufacture to a reader. Family identifies a model with multiple variants and must remain independent of generation.

## Behaviour
| Current | Intended |
| --- | --- |
| Built or Family badge | One generation dot beside the preview; retain Family only for multi-variant owners |
| TEST badge mixes generation and verification | Dot describes generation only; detail page retains both results |
| Design classification | Neutral text labels on cards; independent of generation |

## Requirements
| ID | Requirement |
| --- | --- |
| R1 | Every model and variant card must show one generation dot and no Built or TEST badge. Multi-variant owner cards must retain the Family badge; individual variant cards must not show it. |
| R2 | A successful published CAD artifact is green. An explicit failed TEST generation is red, even when an older image remains. Unknown generation is grey. Verification failure must not change a successful generation to red. |
| R3 | A multi-variant owner card must be red if any variant failed, green only if all variants passed, and grey otherwise. |
| R4 | The dot must have a text tooltip and accessible name. Status and maturity must remain visible when present. |
| R5 | Older metadata without classification must remain renderable. Existing technical evidence and publication policy must remain unchanged. |

## Out of scope
CAD geometry, model status assignments, verification criteria, build selection policy and storing failed permanent builds.

## Verification
| Check | Covers | Method and expected result |
| --- | --- | --- |
| V1 | R1, R4 | Render category and variant cards; check the generation marker, Family on owner cards only, and absence of Built and TEST badges. |
| V2 | R2, R3 | Test successful artifact, failed current attempt with stale or absent preview, successful generation with failed verification, missing evidence and mixed variant results. |
| V3 | R4, R5 | Existing classification, historical compatibility and Pages tests remain green; render existing durable scopes without running CAD. |

## Rollout
1. Reserve this change and select Pages tests only.
2. Update the shared card, generation state and rendered output checks.
3. Accept on DEV, then use the regular MAIN renderer promotion. Site-only changes select the Pages module on DEV; MAIN retains its existing promotion gates.
4. Verify actual published cards on MAIN and DEV and retained TEST when available.

## Risks and rollback
Permanent scopes retain their last successful generated result. A green dot is not a claim that every newer CI attempt succeeded or that a model was physically made. TEST carries explicit failed generation evidence. Revert this presentation change through the normal PR process if the dot or labels are misleading.

## Open questions
- [ ] Candidate and publication evidence pending.
