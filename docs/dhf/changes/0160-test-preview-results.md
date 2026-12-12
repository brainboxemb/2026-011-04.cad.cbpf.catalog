# Change 0160 — Publish TEST previews independently of model verification

| Item | Value |
| --- | --- |
| Status | In development |
| Date | 2026-12-12 |
| Decision | Maintainer requests TEST review before all checks pass |
| Issue | [#453](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/453) |
| Delivery | i006 |
| Dependency | Existing trusted TEST publisher, Change 0158 |

## Summary

TEST must show a generated model even if its verification fails. Separate artifact generation from model checks and report both results. Keep permanent build and merge requirements unchanged.

## Problem

The Star Knob Luxury could be generated, but a volume check prevented export and publication. A later source error prevented generation altogether. A reviewer needs to see these different outcomes.

## Behaviour

| Current | Intended |
| --- | --- |
| Export follows successful verification | TEST exports the saved nominal model before checks |
| CI failure prevents TEST publication | Trusted publisher accepts explicitly requested, validated preview artifacts with failed checks |
| A failed variant blocks other variants | Independent variants retain their outputs; failures remain visible |
| Latest unsuccessful build leaves no visible status | Keep the prior preview with its actual source revision and show the latest failure; no preview if none exists |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Produce model exports and drawings before verification for explicit TEST runs only. |
| R2 | Retain exact per-variant build and verification results even on failure. Continue independent variants. |
| R3 | Publish only safe, complete generated artifacts from the exact current same-repository PR and attempt, using trusted MAIN code. |
| R4 | Retain previous preview provenance and show failure for unbuilt variants, including first builds. |
| R5 | Leave DEV/MAIN completion checks, independent verification, tolerances and merge policy unchanged. |

## Out of scope

No model changes, library changes, dependency upgrades, parallel test framework or acceptance bypass.

## Verification

| Requirement | Test and expected result |
| --- | --- |
| R1 | TEST model verification raises after export; saved nominal output remains. Permanent run still fails before publishing. |
| R2 | Two variants, first fails, second builds; separate status and original CI failure retained. |
| R3 | Exact failed-check review artifact accepted; cancelled, stale, malformed, missing-file and foreign PR artifacts rejected. |
| R4 | Successful, failed-verification and failed-build reviews show matching source, red status and stale preview where applicable. |
| R5 | Existing full build, publication, promotion and merge tests remain green. |

## Rollout

1. Retain preview exports and distinct outcomes in the existing build pipeline.
2. Extend the trusted publication contract and rolling scope.
3. Render the review status; verify exact source and artifact identity.
4. Integrate through the normal DEV merge process, then activate on MAIN through the governed route.
5. Demonstrate the three real review outcomes using the existing Star Knob review.

## Risks and rollback

Never label a failed check as passing. Never execute candidate code in the publisher. Validate artifact paths and retain source provenance. Revert the infrastructure change through normal review if permanent behavior changes.

## Open questions

- [ ] Verify which existing renderer fields can carry the review status without changing permanent pages.
- [ ] Verify end-to-end behavior after trusted MAIN activation.
