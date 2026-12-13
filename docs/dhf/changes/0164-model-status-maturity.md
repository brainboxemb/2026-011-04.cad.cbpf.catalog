# Change 0164 — Show model status and design maturity

| Field | Value |
| --- | --- |
| Status | DEV accepted; MAIN renderer rollout pending |
| Author | Catalog development agent |
| Decision | Maintainer, 2026-12-13 |
| Issue | #468 |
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

## Recorded results (2026-12-13)
| Gate | Result and evidence |
| --- | --- |
| Candidate metadata and Pages tests | [PR #469](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/469), [CI 49075898109](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49075898109): 62 tests, one skipped, no failures. The [candidate Pages run 49075898107](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49075898107) passed preview assembly and verification. |
| DEV integration | Repository merge policy accepted PR #469 at 07:32:56 UTC. Exact DEV revision: `ebd606ba21720f5efb476d2723c3ae31c7fe2fbe`. |
| Ordinary DEV | [CI 49082368391](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49082368391): 56 cases passed; CAD build and verification 126.97 s; total build pipeline 141.89 s. |
| Independent DEV verification | [Qualification 49082377589](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49082377589): 56 cases passed; CAD build and verification 334.98 s; total build pipeline 350.20 s. |
| Published Pages | [Pages 49082643591](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49082643591) and [deployment 49082709672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49082709672) passed. Published DEV provenance records the accepted DEV revision but the older MAIN renderer `e78d0555e880db3c109cdf81124675e2f90d563f`. The published Bracket page does not display the new labels yet. |
| Branch cleanup | [Sweep 49082369993](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49082369993) passed; the merged source branch is gone. The unmerged `issue/undefined-model-status` still exists and contains the initial change record. Do not delete it through a policy bypass. |

The initial 34 owners have Low maturity, one WIP and 33 provisional Concept statuses. The DEV checks passed. The current published site still uses the old renderer; the visual rollout needs the normal MAIN promotion. The promotion includes other DEV changes and must be qualified as a separate delivery.

## Open questions
- [ ] Initial individual status assignments other than explicitly documented WIP are provisional. Confirm printed/realized and other draft/WIP designs with the maintainer.
- [x] Candidate and permanent DEV checks passed; exact evidence recorded above.
- [ ] Promote the accepted renderer through the normal MAIN gate and verify actual card and model-page labels.
- [ ] Maintainer or authorized branch owner: remove the obsolete, unmerged temporary branch after checking its contents.
