# Change 0156 — Check whether published MAIN CAD output can be reused

| Field | Value |
| --- | --- |
| Status | Draft; read-only check |
| Author | ChatGPT, at maintainer request |
| Decision | Check existing CAD output before designing a build skip |
| Issue | #259 — avoid redundant CI |
| Infrastructure | i005 |
| Base revision | `e9287043eaaff44443fb58855d03c4f40c74dce7` (Change 0155 candidate) |
| Dependencies | Changes 0152–0155; build plan and host report |

## Summary

Check whether an existing MAIN build still represents all active models. Require the original completed plan, its successful host report and the complete published model inventory. Compare the old source with the new source using the existing restricted Git check. This change does not skip builds or publish anything.

## Problem

The completed plan proves which cases ran. The public plan describes which model files users can download. Before reusing those files, CI must establish that both plans describe the same complete build, that the required files still exist and that no CAD inputs changed. A successful workflow alone cannot establish this.

## Behaviour

| Current | Intended |
| --- | --- |
| The publisher retains both plans after Change 0155. | The build module can check both plans against the current model configuration. |
| A published scope may contain inherited or incomplete output. | Reuse requires a complete MAIN build, without inherited rows or missing artifacts. |
| Earlier verification can be used after restricted report changes. | CI can also check whether the prior published MAIN source is an ancestor with unchanged CAD inputs. |
| MAIN still builds all active owners. | Unchanged; this check does not alter selection. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Accept only a complete MAIN publication with original completed plan, matching successful host report and baseline or full verification. |
| R2 | Check both plans against the current active owner inventory, including verification-only cases in the completed plan and excluding them from the public plan. |
| R3 | Check the exact source identity, configured pins and execution settings, and the original source and toolchain of every public row. |
| R4 | Require every declared model, command, export, preview, snapshot and drawing file to be a nonempty regular file within its model directory. Reject links and nested Git metadata. |
| R5 | Check the prior published source against the current checked-out MAIN commit using the existing restricted Git comparison. Do not treat unknown or missing history as unchanged. |
| R6 | Return a diagnostic result only. Do not modify the generated checkout, verification result, build selection or publication. |

## Out of scope

Skipping CAD builds, fetching generated branches during CI, modifying Git refs, changing promotion receipt requirements, recovering historical output and activating TEST publication.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Complete scope | R1–R4 | Generate a fixture from the real build-plan resolver, publish with the existing scope writer and validate its original and public plans. | Complete matching MAIN scope passes. |
| Incomplete and changed output | R1–R4 | Remove files, alter the host digest, change a row or toolchain, add inherited rows, substitute private or missing variants and change artifact paths. | Each invalid case is rejected. |
| Git comparison | R5 | Use real commits and the actual restricted comparison, including report-only, changed CAD and unavailable history. | Only a verified ancestor with permitted changes passes. |
| Side effects | R6 | Compare the input scope and Git refs before and after the diagnostic. Run the existing CI and build tests. | No output or ref changes; no CAD selected. |

## Rollout

1. Reserve this change and select CI and build module tests.
2. Implement the published-scope check in the build module. Use the existing Git comparison in CI.
3. Exercise the check using real Git commits and the existing publication helper.
4. Keep the candidate in draft until a later change connects the diagnostic to a verified promotion and handles freshness and concurrent publication.

## Risks and rollback

Missing proof must reject reuse. This first check deliberately accepts only a complete MAIN build, not a mixed incremental DEV scope. It checks declared files and plan consistency, not a new independent geometry result. A later change must bind the scope to an immutable generated Git revision and recheck freshness before it can affect build selection. Revert through the normal merge process.

## Open questions

- [ ] Define how the trusted workflow obtains and binds the generated revision without copying unnecessary CAD output.
- [ ] Verify the actual runtime image identity requirement; the current configured image tag is not an immutable digest.
- [ ] Establish the separate promotion receipt and final freshness checks before enabling a skip.

## Evidence

Candidate `b38c9e27e29c5c5a5dbf2ad1c768e72095c7e3a9`: [CI 48974695890](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48974695890), 317 build tests (8.686 s) and 159 CI tests (2.005 s) passed. No CAD selected. Tests use actual build-plan resolution, the existing publication helper and real Git histories. Existing generated MAIN output predates the new completed-plan file.
