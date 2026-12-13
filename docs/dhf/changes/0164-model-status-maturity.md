# Change 0164 — Show model status and design maturity

| Field | Value |
| --- | --- |
| Status | In progress |
| Author | Catalog development agent |
| Decision | Maintainer, 2026-12-13 |
| Issue | #undefined |
| Base | 740bc701143fbdeeebc62a7a743d685d4fde2de6 |
| Dependencies | Existing Pages renderer and model.yml |

## Summary
Show whether a model is being developed, remains a draft or concept, or has been physically realized. Show design maturity separately. Every existing model starts at Low maturity.

## Problem
A successful CAD build does not tell a reader whether a design exists physically or how far it has been refined. The Benchdog Clamp embeds WIP in its title rather than structured metadata.

## Behaviour
| Current | Intended |
| --- | --- |
| Status embedded in text or absent | Explicit model status: wip, draft, concept, realized, printed |
| No maturity indicator | Explicit maturity: low, medium, high |
| Build status visible | Keep build and verification independent |

WIP means actively being developed. Draft means an incomplete digital design. Concept means a worked-out digital design with no physical realization recorded; it may be a final result. Realized means physically made; Printed is the 3D-printed form of Realized. Maturity measures relative design refinement, not progress toward a mandatory final stage.

## Requirements
| ID | Requirement |
| --- | --- |
| R1 | Every current owner declares a status and maturity in model.yml, initially low. |
| R2 | Variants inherit both fields unless explicitly overridden. |
| R3 | Show the fields on model cards and owner/variant pages; distinguish them from build and verification. |
| R4 | Accept only the five statuses and three maturity values. Older source snapshots with absent fields remain renderable. |
| R5 | Do not infer physical realization from a CAD build, STEP, material or description of intended manufacture. |

## Out of scope
CAD changes, CI policy changes, automatic status transitions and automatic physical evidence inference.

## Verification
| Check | Covers | Method and expected result |
| --- | --- | --- |
| V1 | R1, R4 | Read all 34 owner metadata files; every owner declares allowed values, maturity low at introduction. |
| V2 | R2, R4 | Metadata tests cover inheritance, override, invalid values and historical absence. |
| V3 | R3 | Check shared Hugo templates and rendered model pages for the effective labels. |
| V4 | R5 | Review initial assignment: explicit WIP retained; uncertain physical realization remains Concept. No CAD source or verification limits change. |

## Rollout
1. Add metadata and its validation and display.
2. Run Pages module tests with no CAD selected on the work branch.
3. Follow normal DEV integration and MAIN renderer promotion. Existing permanent selection may rebuild affected owners because model.yml is watched; do not change selection policy in this change.

## Risks and rollback
A shared renderer must tolerate older metadata without these fields. Revert via normal change review if a render or metadata check fails. Do not mark unconfirmed physical models as realized.

## Open questions
- [ ] Initial individual status assignments other than explicitly documented WIP are provisional. Confirm printed/realized and other draft/WIP designs with the maintainer.
- [ ] Candidate and publication evidence pending.
