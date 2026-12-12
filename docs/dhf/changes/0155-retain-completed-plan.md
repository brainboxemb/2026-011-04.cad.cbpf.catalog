# Change 0155 — Retain the completed build plan when publishing CAD output

| Field | Value |
| --- | --- |
| Status | Draft |
| Author | ChatGPT, at maintainer request |
| Decision | Prepare exact evidence for later reuse of unchanged CAD output |
| Issue | #259 — redundant documentation CI |
| Infrastructure | i005 |
| Base revision | `8c7f69209fc4f7badcf3c61019028c26ff141d70` |
| Dependencies | Existing build publisher and completion report |

## Summary

Publication changes the build plan to describe the complete public catalog. The host report describes the original executed plan, not that public catalog. Retain the original completed plan separately so that a later check can verify the exact build without confusing inherited output or private test cases with newly built products.

## Problem

The generated branch revision `e9e73526b420bfa32a09b11e4d85dd7de26f3fed` contains 51 public rows in both MAIN and DEV. Both host reports record 54 executed cases. The publisher removes non-public verification cases and can also add inherited rows to the public plan. The host report's plan digest therefore cannot be checked against the public plan alone.

## Behaviour

| Current | Intended |
| --- | --- |
| One published plan describes the complete public scope. | Keep that plan unchanged. |
| The host report refers to the original plan, which is not retained in the generated scope. | Copy the exact executed plan to `completed-build-plan.json` beside its host report. |
| Incremental scope retains inherited model output. | Retain only the current run's executed plan with its report, while the public plan still describes all active products. |
| Private test cases stay outside the public catalog. | Keep their technical plan entries only in the completed plan; do not publish their model directories. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Retain the candidate build plan byte-for-byte as `completed-build-plan.json` when a generated scope is published. |
| R2 | A later incremental publication must replace the completed plan with the current run's plan, not merge its rows. |
| R3 | Keep the existing public plan, model inventory, actual per-model source and toolchain identities, and publication authorization unchanged. |
| R4 | Retain only the original candidate plan in TEST, without the review metadata added during publication. |
| R5 | The retained plan must match its host report's digest and executed variant count. |

## Out of scope

Skipping CAD builds, altering stable promotion receipts, recovering historical plans, changing acceptance checks or activating TEST publication.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Complete and incremental publication | R1, R2, R3, R5 | Run the existing publisher against a disposable Git remote; independently compare the retained Git blob with the candidate plan and check the host report's digest. | Exact plan retained; inherited public rows are not added to the completed plan. Other scopes unchanged. |
| Private test case | R1, R3 | Publish a fixture with one public and one private variant. | Public plan and directories exclude the private case; completed plan contains both executed entries. |
| TEST review metadata | R4 | Use the existing authorized TEST publisher fixture. | Retained plan is the original candidate; public plan alone contains review metadata. |
| Regression | R3 | Existing build module tests. | All pass; no CAD selected on the work branch. |

## Rollout

1. Reserve this change and select build tests only.
2. Retain the original plan in the existing publisher.
3. Verify with the existing local Git publication tests.
4. Keep in draft until the preceding permanent DEV gate and the next output-reuse design are reviewed. Do not incur another full permanent build merely for a diagnostic.

## Risks and rollback

Do not replace the public plan or copy private CAD model directories into the public catalog. The new file is technical run evidence, not a second catalog. The existing publication gate validates the candidate before copying it. Revert through the normal merge process if the new evidence file causes a problem.

## Open questions

- [ ] Verify the actual generated file after integration.
- [ ] Define separately how to validate the unchanged public artifact inventory and prior build identity before skipping a baseline build.

## Evidence

Observed generated MAIN and DEV plans at the revision above. MAIN host report: 54 cases, digest `78eb5a0dbae934cc505b4f74f27b832a25024b9b324bbd4873d68397068ec977`. DEV host report: 54 cases, digest `0bdb4bbdd1f101e14d7d618f100ab66e46f30d5fcc719c5691a5009afd3905b1`. Both public plans contain 51 variants. Candidate `e9287043eaaff44443fb58855d03c4f40c74dce7`: [CI 48973534723](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48973534723), 311 build tests passed in 6.915 s; no CAD selected. Tests compare retained Git blobs and the host report digest. No permanent publication of the new file yet.
