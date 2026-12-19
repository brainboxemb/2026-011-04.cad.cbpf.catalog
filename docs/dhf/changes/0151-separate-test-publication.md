# Change 0151 — Separate TEST publication from CAD builds

| Field | Value |
| --- | --- |
| Status | Accepted with Change 0158 on DEV and MAIN |
| Author | ChatGPT |
| Tracking | #444 (separate TEST publication checks) |
| Decision | Maintainer requested efficient, independent policy tests on 12 December 2026. |
| Base (DEV) | `14284b573cf9a4ce51a5efc4de27da65e9d2ea36` |
| Dependencies | #443 (activate TEST on MAIN), first live TEST review, and #442 (writing skill). |

## Objective

Separate TEST publication policy and tests from shared CAD CI so isolated policy edits need not select the whole catalog.

## Previous situation and problem

Change 0149 changed no models, yet shared workflow impact selected 54 CAD cases twice (121.38 s ordinary and 257.30 s independent pipeline). TEST-specific policy was also mixed with general CI.

## Implemented changes

Move TEST-specific workflow, policy and tests into their own module with self impact. Reuse existing CI plan and build publisher; preserve shared CI/build and model impact rules. The initial manual route was superseded by automatic successful-run publication in 0158 before integration. Shared configuration changes remain conservatively broad.

## Verification method

Replay actual module selection for isolated publication and mixed CAD changes. Test artifact validation, sibling scope preservation and trusted workflow boundary. Run module/Pages tests and normal permanent gates, then demonstrate real automatic reviews under 0158.

## Verification results

Initial workflow-only and policy-module candidates each passed 515 tests without CAD. Four publication tests took 0.143 s. Final combined #445 CI passed 547 discovered tests (one skipped), no CAD, and Pages. Permanent DEV ordinary and independent passed 54/54; the one-time shared workflow migration still required catalog checks. MAIN #450 accepted the combined delivery; two live automatic reviews followed.

## Deviations and limitations

The focused candidate is not evidence that permanent migration avoids all CAD work. The original manual live requirement was superseded, not separately exercised. No controlled total speedup for later isolated policy edits was established in this record.

## Conclusion and acceptance

Accepted with 0158 via [#445](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/445) at DEV `8ccd5e65a478e1b960788f13c243e9c333ec775e` and MAIN [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450). Module separation and trusted publication behavior are implemented.

## Remaining work

Evaluate actual selection and end-to-end timing for equivalent future isolated policy edits. Preserve the existing shared impact and exact evidence checks.

## Evidence

Initial [48965224033](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965224033), [48965224042](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965224042), policy [48965783118](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965783118), [48965783091](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965783091). Final [48979615901](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979615901), Pages [48979615899](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979615899). Permanent [48979748120](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979748120), [48979757352](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979757352). See 0158 for live review proof; issue #444.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0151-separate-test-publication.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Only the repository owner must be able to start or rerun TEST publication from MAIN. |
| R2 | The publisher must reuse the exact successful CAD CI artifact. |
| R3 | Pages must start only after successful publication. |
| R4 | The old CI workflow must not provide a second TEST publication route. |
| R5 | An isolated edit to the TEST workflow, policy code or its tests must select only the test-publication module and zero CAD models on DEV. |
| R6 | Shared CAD CI and build changes, dependency changes and model changes must retain their current checks. |
| R7 | Publication must not change MAIN, DEV or EXP model output. |
| R8 | The new module must reuse the existing CI plan and build publisher. |

### Out of scope

No model, toolchain, publication authorization or geometry-test changes.
No adoption of the shared CI reference in production in this change.
MAIN promotion and permanent acceptance rules remain in force.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Manual workflow | R1, R4 | Inspect both workflow definitions in existing unit tests. | One owner-only MAIN route; no automatic publication. |
| Artifact staging | R2, R7 | Run existing CI and Git publication tests. | Exact artifact accepted; invalid, stale or incomplete input rejected. |
| Pages | R3 | Verify job order and success condition. | Publication precedes Pages; failure prevents dispatch. |
| Selection replay | R5, R6 | Use the actual catalog module configuration in ordinary and independent DEV selection tests. | Publication paths select only test-publication; other policy owners remain independent; shared CI and build changes retain existing impact. |
| Module boundary | R8 | Compare the moved policy functions and negative tests with their original versions. | No duplicated publisher or removed acceptance checks. |
| Live review | R1–R4, R7 | Owner dispatches the new workflow after permanent acceptance. | Selected TEST source and run match; other output scopes unchanged. |

### Rollout

1. Prepare and test the separate workflow on a draft branch.
2. Move the TEST-specific policy and tests to their own module. Reuse shared CI and build interfaces.
3. Finish #443, its first live review and #442 before integrating this change.
4. Integrate with the repository merge policy and verify permanent DEV.
5. Promote through the existing MAIN gates.
6. Verify the new manual workflow using a real TEST candidate.

### Risks and rollback

| Risk | Control |
| --- | --- |
| Two publication routes remain active. | Remove the old job and test both workflow definitions. |
| Authorization is weakened. | Retain the exact actor, branch and event checks. |
| Tests miss a shared CAD change. | Keep broad existing module impact; test mixed changes. |
| The new workflow fails in production. | Do not accept it until a live publication succeeds. |

Rollback: revert this change through the normal merge process. Restore
the existing publication job and documented command; do not rewrite generated output.
