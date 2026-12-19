# Change 0156 — Check whether published MAIN CAD output can be reused

| Field | Value |
| --- | --- |
| Status | Integrated with Changes 0155–0157 on DEV and MAIN; read-only diagnostic |
| Author | ChatGPT, at maintainer request |
| Decision | Check existing CAD output before designing a build skip |
| Issue | #259 — avoid redundant CI |
| Infrastructure | i005 |
| Base revision | `e9287043eaaff44443fb58855d03c4f40c74dce7` (Change 0155 candidate) |
| Dependencies | Changes 0152–0155; build plan and host report |

## Objective

Determine whether a complete published MAIN CAD scope still represents the current active model inventory, before permitting any build skip.

## Previous situation and problem

A successful prior workflow does not establish that all published files still exist or that the original build inputs remain valid. Public and executed plans describe different inventories. An inherited incremental row is not evidence that the corresponding model ran in the current build.

## Implemented changes

The build module gained a read-only check for a complete MAIN publication. It validates the original completed plan, successful host report, supported verification profile, active owners, public and private cases, source, configured toolchain and execution settings.

It checks that all declared model artifacts are nonempty regular files within the appropriate directory and rejects links and nested Git metadata. The existing restricted Git comparison proves unchanged CAD inputs between the earlier source and the current MAIN source. Unknown history fails the check. This diagnostic does not change selection or publication.

## Verification method

Create a fixture through the real build-plan resolver and existing publisher. Remove or alter files, plan rows, host digest, toolchain and paths. Compare actual Git histories including report-only and CAD changes. Check that input scope and Git refs remain unchanged.

## Verification results

The candidate passed 317 build tests (8.686 s) and 159 CI tests (2.005 s), with no CAD selected. The combined final candidate with Changes 0155 and 0157 passed 484 software tests; permanent DEV ordinary and independent workflows succeeded.

## Deviations and limitations

The original published MAIN output predated the completed-plan file and was ineligible for the new check. The diagnostic validates plan and artifact consistency; it is not a new independent geometry result. No build was skipped by this change. The configured image tag was not an immutable runtime identity; Change 0157 separately checks the actual image.

## Conclusion and acceptance

The read-only validation was incorporated in #449 on DEV and subsequently included in MAIN promotion #450. The diagnostic is a necessary but insufficient condition for reuse. Binding the generated Git revision and checking freshness are handled by Change 0157.

## Remaining work

Retain the complete-scope requirement and reject unknown inputs. Do not extend the check to mixed incremental DEV output without an independent design and verification contract.

## Evidence

Candidate `b38c9e27e29c5c5a5dbf2ad1c768e72095c7e3a9`: [48974695890](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48974695890). Combined final [48976281200](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976281200); [#449](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/449) merged `d023339f5948aa2104aa54a7da1cf0d13b706e0b`. Permanent [48976418308](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976418308) and [48976431922](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48976431922); MAIN inclusion [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0fa6017ca7b6de51a35ae99646df92735651ae68/docs/dhf/changes/0156-check-published-main-output.md) preserves the complete historical evidence, initial open questions and chronology. Selected PR and Actions metadata and issue #259 were checked during this retrospective. Detailed timings are retained from the historical reports; no historical tests were rerun. Later MAIN inclusion was checked through promotion #450 and Git ancestry; this does not establish every live reuse case.

## Original acceptance contract

The original requirements, verification methods, rollout and rollback controls follow. They describe the original contract, not current outstanding work.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Accept only a complete MAIN publication with original completed plan, matching successful host report and baseline or full verification. |
| R2 | Check both plans against the current active owner inventory, including verification-only cases in the completed plan and excluding them from the public plan. |
| R3 | Check the exact source identity, configured pins and execution settings, and the original source and toolchain of every public row. |
| R4 | Require every declared model, command, export, preview, snapshot and drawing file to be a nonempty regular file within its model directory. Reject links and nested Git metadata. |
| R5 | Check the prior published source against the current checked-out MAIN commit using the existing restricted Git comparison. Do not treat unknown or missing history as unchanged. |
| R6 | Return a diagnostic result only. Do not modify the generated checkout, verification result, build selection or publication. |

### Out of scope

Skipping CAD builds, fetching generated branches during CI, modifying Git refs, changing promotion receipt requirements, recovering historical output and activating TEST publication.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Complete scope | R1–R4 | Generate a fixture from the real build-plan resolver, publish with the existing scope writer and validate its original and public plans. | Complete matching MAIN scope passes. |
| Incomplete and changed output | R1–R4 | Remove files, alter the host digest, change a row or toolchain, add inherited rows, substitute private or missing variants and change artifact paths. | Each invalid case is rejected. |
| Git comparison | R5 | Use real commits and the actual restricted comparison, including report-only, changed CAD and unavailable history. | Only a verified ancestor with permitted changes passes. |
| Side effects | R6 | Compare the input scope and Git refs before and after the diagnostic. Run the existing CI and build tests. | No output or ref changes; no CAD selected. |

### Rollout

1. Reserve this change and select CI and build module tests.
2. Implement the published-scope check in the build module. Use the existing Git comparison in CI.
3. Exercise the check using real Git commits and the existing publication helper.
4. Keep the candidate in draft until a later change connects the diagnostic to a verified promotion and handles freshness and concurrent publication.

### Risks and rollback

Missing proof must reject reuse. This first check deliberately accepts only a complete MAIN build, not a mixed incremental DEV scope. It checks declared files and plan consistency, not a new independent geometry result. A later change must bind the scope to an immutable generated Git revision and recheck freshness before it can affect build selection. Revert through the normal merge process.
