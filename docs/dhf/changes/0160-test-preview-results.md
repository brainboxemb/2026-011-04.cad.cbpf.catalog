# Change 0160 — Publish TEST previews independently of model verification

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and promoted to MAIN |

## Objective

Separate TEST nominal preview generation from verification, preserving exact evidence for both outcomes.

## Previous situation and problem

Previously a failed verification could prevent useful review exports even when nominal CAD had generated successfully.

## Implemented changes

Export model and drawing artifacts before verification on explicit TEST requests; retain results per variant, continue independent variants, and preserve previous preview provenance when new generation fails. Trusted publisher checks PR/run/attempt, plan, artifacts and status. Permanent build and merge policy unchanged.

## Verification method

Infrastructure tests, actual two-variant Star Knob diagnostics, and subsequent trusted promotion; distinguish successful build, failed verification and failed generation.

## Verification results

Infrastructure 49011487900 passed 558 tests (one skipped); Pages passed retry after external CDN failure. Diagnostic 49011651208 retained both variants despite Luxury volume failure (artifact 16632542133); 49011851378 retained Standard and explicit Luxury generation failure (16632706740). Exact #454 and permanent DEV checks passed. Joint MAIN promotion #463 succeeded after the link corrections 0161/0162.

## Deviations and limitations

The diagnostic artifacts alone did not establish live publication. Historical rolling publisher was subsequently superseded by later publication architecture. No failed geometry accepted for permanent delivery.

## Conclusion and acceptance

Accepted at DEV 8ee1f327c9dcc2a7cae2a0e5b21619f7be1d2331 and MAIN e78d0555e880db3c109cdf81124675e2f90d563f.

## Remaining work

Preserve the distinction between generated preview and verified model in later publication changes.

## Evidence

Historical runs: [49011487900](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49011487900), [49011487905](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49011487905), [49011651208](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49011651208), [49011851378](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49011851378), [49012217414](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49012217414), [49012319823](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49012319823), [49012329274](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49012329274), [49014902382](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49014902382).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0160-test-preview-results.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

| Item | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Date | 2026-12-12 |
| Decision | Maintainer requests TEST review before all checks pass |
| Issue | [#453](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/453) |
| Delivery | i006 |
| Dependency | Existing trusted TEST publisher, Change 0158 |

### Summary

TEST must show a generated model even if its verification fails. Separate artifact generation from model checks and report both results. Keep permanent build and merge requirements unchanged.

### Problem

The Star Knob Luxury could be generated, but a volume check prevented export and publication. A later source error prevented generation altogether. A reviewer needs to see these different outcomes.

### Behaviour

| Current | Intended |
| --- | --- |
| Export follows successful verification | TEST exports the saved nominal model before checks |
| CI failure prevents TEST publication | Trusted publisher accepts explicitly requested, validated preview artifacts with failed checks |
| A failed variant blocks other variants | Independent variants retain their outputs; failures remain visible |
| Latest unsuccessful build leaves no visible status | Keep the prior preview with its actual source revision and show the latest failure; no preview if none exists |

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Produce model exports and drawings before verification for explicit TEST runs only. |
| R2 | Retain exact per-variant build and verification results even on failure. Continue independent variants. |
| R3 | Publish only safe, complete generated artifacts from the exact current same-repository PR and attempt, using trusted MAIN code. |
| R4 | Retain previous preview provenance and show failure for unbuilt variants, including first builds. |
| R5 | Leave DEV/MAIN completion checks, independent verification, tolerances and merge policy unchanged. |

### Out of scope

No model changes, library changes, dependency upgrades, parallel test framework or acceptance bypass.

### Verification

| Requirement | Test and expected result |
| --- | --- |
| R1 | TEST model verification raises after export; saved nominal output remains. Permanent run still fails before publishing. |
| R2 | Two variants, first fails, second builds; separate status and original CI failure retained. |
| R3 | Exact failed-check review artifact accepted; cancelled, stale, malformed, missing-file and foreign PR artifacts rejected. |
| R4 | Successful, failed-verification and failed-build reviews show matching source, red status and stale preview where applicable. |
| R5 | Existing full build, publication, promotion and merge tests remain green. |

### Rollout

1. Retain preview exports and distinct outcomes in the existing build pipeline.
2. Extend the trusted publication contract and rolling scope.
3. Render the review status; verify exact source and artifact identity.
4. Integrate through the normal DEV merge process, then activate on MAIN through the governed route.
5. Demonstrate the three real review outcomes using the existing Star Knob review.

### Risks and rollback

Never label a failed check as passing. Never execute candidate code in the publisher. Validate artifact paths and retain source provenance. Revert the infrastructure change through normal review if permanent behavior changes.
