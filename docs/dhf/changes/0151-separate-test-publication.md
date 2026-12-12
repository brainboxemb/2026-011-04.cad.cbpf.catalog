# Change 0151 — Separate TEST publication from CAD builds

| Field | Value |
| --- | --- |
| Status | Draft module tested; automatic trigger supersedes manual route in Change 0158 |
| Author | ChatGPT |
| Tracking | #444 (separate TEST publication checks) |
| Decision | Maintainer requested efficient, independent policy tests on 12 December 2026. |
| Base (DEV) | `14284b573cf9a4ce51a5efc4de27da65e9d2ea36` |
| Dependencies | #443 (activate TEST on MAIN), first live TEST review, and #442 (writing skill). |

## Summary

Separate the TEST publication workflow from the CAD CI workflow.
A change to the TEST publication policy should run its own tests, not rebuild every CAD model.
Move the TEST-specific checks into their own Python module. Keep the existing publisher, authorization rules and CAD acceptance checks.

## Problem

The TEST activation changed no model or dependency. However, the shared CI
workflow has a full-catalog impact rule. DEV rebuilt 54 CAD cases twice:
121.38 s for the ordinary pipeline and 257.30 s for the independent check.
See runs 48963067979 and 48963077077.

## Behaviour

| Today | After this change |
| --- | --- |
| TEST publication is a job in ci.yml. | A separate manual workflow, test-publication.yml, owns TEST publication. |
| A TEST-specific policy or workflow edit can select every CAD model. | An isolated edit selects the test-publication module and no CAD models on DEV. |
| TEST policy code and tests share the CI module. | The test-publication module owns its policy, workflow and tests. |
| CAD source, dependency and shared build changes use existing selection. | Unchanged. |

## Requirements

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

## Out of scope

No model, toolchain, publication authorization or geometry-test changes.
No adoption of the shared CI reference in production in this change.
MAIN promotion and permanent acceptance rules remain in force.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Manual workflow | R1, R4 | Inspect both workflow definitions in existing unit tests. | One owner-only MAIN route; no automatic publication. |
| Artifact staging | R2, R7 | Run existing CI and Git publication tests. | Exact artifact accepted; invalid, stale or incomplete input rejected. |
| Pages | R3 | Verify job order and success condition. | Publication precedes Pages; failure prevents dispatch. |
| Selection replay | R5, R6 | Use the actual catalog module configuration in ordinary and independent DEV selection tests. | Publication paths select only test-publication; other policy owners remain independent; shared CI and build changes retain existing impact. |
| Module boundary | R8 | Compare the moved policy functions and negative tests with their original versions. | No duplicated publisher or removed acceptance checks. |
| Live review | R1–R4, R7 | Owner dispatches the new workflow after permanent acceptance. | Selected TEST source and run match; other output scopes unchanged. |

The initial workflow-only PR check passed 515 tests without starting CAD
(run 48965224033); the read-only Pages check 48965224042 passed.
That version still left TEST-specific Python policy in the shared CI module.
Move those checks and their tests into a dedicated module with self impact.
The policy-module PR check passed 515 tests (143 CI, 309 build, 59 Pages,
4 publication tests) in run 48965783118. It selected no CAD models.
The four publication tests took 0.143 s, including their negative cases.
The read-only Pages check 48965783091 passed.
The reconciled draft also watches the new module's configuration in CI.
Removing or changing that configuration must retain full impact; it defines
which checks run. Ordinary policy source and test edits remain isolated.
The one-time migration also edits the shared CI workflow. Its existing
permanent DEV and MAIN gates still apply. Later isolated TEST workflow edits
must not trigger a full DEV CAD build. MAIN promotion optimization is separate.

The independent reference test repository checks its installed reference.
The catalog has not adopted that reference. Reuse local tests for the actual
publisher rather than treating reference-only results as catalog evidence.

## Reconciliation after Changes 0152–0154

DEV now includes the earlier-source promotion evidence check and the stable
archive-retention correction. Keep both changes when splitting TEST publication.
The conditional full-history checkout for same-repository promotions stays in
CI; ordinary PRs remain shallow. The new TEST workflow retains its existing
authorization and independent module selection. No live owner dispatch has
been performed. The reconciled candidate uses DEV `8c7f69209fc4f7badcf3c61019028c26ff141d70` and the existing
CI, build, Pages and TEST publication test suites.

The next reconciliation preserves Changes 0155–0157: completed-plan
retention, read-only MAIN scope validation and the ordinary MAIN no-CAD path.
The MAIN decision artifact retains the full promotion evidence separately.
The TEST policy and its authorization remain unchanged. Candidate base:
`d023339f5948aa2104aa54a7da1cf0d13b706e0b`. No live owner dispatch has been observed.

## Superseding decision

Change 0158 replaces the manual authorization requirement and live-dispatch
steps below with automatic publication of explicitly requested successful CI
output. The module separation and existing artifact and scope checks remain.
The original manual route is retained here as the earlier design, not as the
current acceptance target. First live review now follows MAIN installation
of both changes; it is not a prerequisite for integrating the replacement.

## Rollout

1. Prepare and test the separate workflow on a draft branch.
2. Move the TEST-specific policy and tests to their own module. Reuse shared CI and build interfaces.
3. Finish #443, its first live review and #442 before integrating this change.
4. Integrate with the repository merge policy and verify permanent DEV.
5. Promote through the existing MAIN gates.
6. Verify the new manual workflow using a real TEST candidate.

## Risks and rollback

| Risk | Control |
| --- | --- |
| Two publication routes remain active. | Remove the old job and test both workflow definitions. |
| Authorization is weakened. | Retain the exact actor, branch and event checks. |
| Tests miss a shared CAD change. | Keep broad existing module impact; test mixed changes. |
| The new workflow fails in production. | Do not accept it until a live publication succeeds. |

Rollback: revert this change through the normal merge process. Restore
the existing publication job and documented command; do not rewrite generated output.

## Open questions

- [ ] Complete the first live TEST publication under #443 (MAIN installed; owner dispatch required).
- [ ] Confirm the separate workflow using a live candidate after promotion.
- [ ] Evaluate exact evidence reuse for infrastructure-only MAIN promotions separately.
