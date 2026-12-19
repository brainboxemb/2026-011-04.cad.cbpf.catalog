# Change 0155 — Retain the completed build plan when publishing CAD output

| Field | Value |
| --- | --- |
| Status | Integrated with Changes 0156–0157 on DEV and MAIN |
| Author | ChatGPT, at maintainer request |
| Decision | Prepare exact evidence for later reuse of unchanged CAD output |
| Issue | #259 — redundant documentation CI |
| Infrastructure | i005 |
| Base revision | `8c7f69209fc4f7badcf3c61019028c26ff141d70` |
| Dependencies | Existing build publisher and completion report |

## Objective

Preserve the exact plan executed by a CAD build so its host report can be verified independently of the public catalog inventory.

## Previous situation and problem

The publisher rewrote the plan to describe public models, excluding private verification cases and adding inherited public rows during incremental builds. The host report still referred to the executed plan. At one historical MAIN and DEV publication, each public plan listed 51 variants but each host report recorded 54 executed cases. The public plan could not independently establish the original plan digest.

## Implemented changes

The existing publisher now retains the original candidate plan byte-for-byte as completed-build-plan.json beside the host report. Incremental publication replaces this technical file with the current run's plan rather than merging rows. The public plan and artifact layout remain separate. Private verification entries appear in the completed plan, not as public model directories. TEST retains the original plan without the review metadata added to the public plan.

## Verification method

Use existing full, incremental and authorized TEST publication fixtures against disposable Git remotes. Compare the retained blob and host digest directly. Include private cases and inherited public rows. Check that unrelated scopes remain unchanged.

## Verification results

The initial candidate passed 311 build tests in 6.915 s with no CAD selected. The tests compared retained Git blobs and the host report digest. The combined Changes 0155–0157 final candidate passed 322 build and 162 CI tests, and both permanent DEV CAD workflows succeeded.

The later MAIN promotion #450 reported 51 public and 54 executed cases in its accepted DEV generated plan. That count alone does not establish a byte-for-byte comparison of the live completed-plan file.

## Deviations and limitations

The original candidate did not publish the new file to a permanent scope. No historical missing plans were reconstructed. This change adds evidence, not a build skip; its independent performance effect was not measured.

## Conclusion and acceptance

Integrated with Changes 0156–0157 on DEV in #449 and subsequently included in MAIN promotion #450. The executed plan and public inventory are deliberately separate. The retained plan supports later output validation.

## Remaining work

Use Change 0156 to check the retained plan, host report and artifact inventory. Do not infer completion of a private case from a public model row.

## Evidence

Historical generated revision `e9e73526b420bfa32a09b11e4d85dd7de26f3fed`. Candidate `e9287043eaaff44443fb58855d03c4f40c74dce7`: [48973534723](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48973534723). Combined final candidate [48976281200](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976281200); [#449](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/449) merged `d023339f5948aa2104aa54a7da1cf0d13b706e0b`; permanent [48976418308](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976418308) and [48976431922](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976431922). See [issue #259](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/259) and [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450) for later integration evidence.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0fa6017ca7b6de51a35ae99646df92735651ae68/docs/dhf/changes/0155-retain-completed-plan.md) preserves the complete historical evidence, initial open questions and chronology. Selected PR and Actions metadata and issue #259 were checked during this retrospective. Detailed timings are retained from the historical reports; no historical tests were rerun. Later MAIN inclusion was checked through promotion #450 and Git ancestry; this does not establish every live reuse case.

## Original acceptance contract

The original requirements, verification methods, rollout and rollback controls follow. They describe the original contract, not current outstanding work.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Retain the candidate build plan byte-for-byte as `completed-build-plan.json` when a generated scope is published. |
| R2 | A later incremental publication must replace the completed plan with the current run's plan, not merge its rows. |
| R3 | Keep the existing public plan, model inventory, actual per-model source and toolchain identities, and publication authorization unchanged. |
| R4 | Retain only the original candidate plan in TEST, without the review metadata added during publication. |
| R5 | The retained plan must match its host report's digest and executed variant count. |

### Out of scope

Skipping CAD builds, altering stable promotion receipts, recovering historical plans, changing acceptance checks or activating TEST publication.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Complete and incremental publication | R1, R2, R3, R5 | Run the existing publisher against a disposable Git remote; independently compare the retained Git blob with the candidate plan and check the host report's digest. | Exact plan retained; inherited public rows are not added to the completed plan. Other scopes unchanged. |
| Private test case | R1, R3 | Publish a fixture with one public and one private variant. | Public plan and directories exclude the private case; completed plan contains both executed entries. |
| TEST review metadata | R4 | Use the existing authorized TEST publisher fixture. | Retained plan is the original candidate; public plan alone contains review metadata. |
| Regression | R3 | Existing build module tests. | All pass; no CAD selected on the work branch. |

### Rollout

1. Reserve this change and select build tests only.
2. Retain the original plan in the existing publisher.
3. Verify with the existing local Git publication tests.
4. Keep in draft until the preceding permanent DEV gate and the next output-reuse design are reviewed. Do not incur another full permanent build merely for a diagnostic.

### Risks and rollback

Do not replace the public plan or copy private CAD model directories into the public catalog. The new file is technical run evidence, not a second catalog. The existing publication gate validates the candidate before copying it. Revert through the normal merge process if the new evidence file causes a problem.
