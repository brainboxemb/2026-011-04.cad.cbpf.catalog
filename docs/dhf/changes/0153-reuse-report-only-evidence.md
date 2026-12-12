# Change 0153 — Reuse full CAD results after change-report edits

| Field | Value |
| --- | --- |
| Status | Draft |
| Author | ChatGPT, at maintainer request |
| Decision | Implement a restricted extension to existing promotion evidence reuse |
| Issue | #259 — redundant documentation CI |
| Infrastructure | i005 |
| Base revision | `456fcaca1c3b575eee23511612cd9d7b7e40c120` (Change 0152 candidate) |
| Dependencies | Change 0152; existing full DEV evidence and stable promotion receipts |

## Summary

A DEV change report can cause the promotion workflow to repeat every full CAD check. Let the workflow use a complete earlier DEV result if Git proves that only change reports and their index or the ignored work request changed. Preserve the actual source revision of every retained result. Keep the existing baseline build and software tests until separate changes can safely reduce them.

## Problem

The existing workflow already reuses a full independent DEV run at the exact promotion source. It cannot use an earlier result, even if the only differences are Markdown reports. The extra full CAD checks cost several minutes without testing different geometry.

## Behaviour

| Current | Intended |
| --- | --- |
| Search successful independent DEV runs for the exact source. | Prefer the exact source, then consider earlier ancestors with permitted changes only. |
| Check each bundle against the promotion source. | Check each bundle against its original source and prove that its CAD inputs match the promotion source. |
| PR checkout is shallow. | Only a same-repository DEV-to-MAIN promotion needs full history. |
| Missing or incomplete full evidence causes a full build. | Same fallback. |
| All software tests and a baseline CAD build after successful reuse. | Unchanged. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Consider only successful independent DEV runs from the existing repository and workflow. Prefer exact-source evidence. |
| R2 | Accept an earlier source only if Git proves ancestry and all changed paths are regular numbered change reports, their Markdown index or root `build.yml`. Permanent selection ignores the latter. |
| R3 | Verify the earlier receipt against its actual Git tree and the complete current active inventory, pins and required model checks. |
| R4 | Retain the original receipt, full build plan and result files unchanged. The new promotion receipt identifies the promotion source separately. |
| R5 | Recheck the Git comparison when retaining and installing the promotion bundle. Reject tampered origin, missing history and incomplete evidence. |
| R6 | Do not reduce the existing primary baseline build, module tests or MAIN publication build. Never reduce checks when evidence is unavailable. |
| R7 | Keep ordinary work-branch checkout shallow; obtain history only for a same-repository promotion. |

## Out of scope

Skipping baseline CAD builds, changing module impact, general documentation exclusions, TEST publication, changing model requirements or reusing partial evidence.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Candidate selection | R1 | Exercise ordered workflow run fixtures, including failed, wrong-repository and invalid runs. | Exact successful complete evidence wins; unrelated runs cannot supply evidence. |
| Git changes | R2 | Compare real commits containing reports, index, work request, model inputs and unknown files. | Only permitted regular-file changes pass. |
| Complete evidence | R3 | Exercise the existing bundle validator against earlier complete and incomplete artifacts. | Only a complete matching bundle passes. |
| Origin retention | R4, R5 | Carry an earlier-source fixture through download, promotion retention and stable installation. Compare the original plan and proof; tamper with source/tree and change CAD inputs. | Original proof remains identical; altered inputs and provenance fail. |
| Existing gates | R6 | Run the CI and existing promotion tests. | Exact reuse and full fallback remain valid; no changes to primary build or publication selection. |
| Checkout | R7 | Inspect the parsed workflow in the existing workflow tests. | Only same-repository DEV-to-MAIN promotion requests full history. |

## Rollout

1. Record the successful Change 0152 diagnostic.
2. Extend the existing promotion module and its tests.
3. Run the existing CI tests on the candidate. Do not select CAD on the work branch.
4. Review the exact candidate and reconcile independent PR #445 if necessary.
5. Before permanent integration, check the full-impact CI rule and obtain the required DEV evidence. Do not promote solely on this diagnostic.

## Risks and rollback

Missing history, invalid receipt, changed model input or incomplete artifact must cause the existing full fallback. The allowlist is deliberately small. The work request does not select permanent builds; root `ci.yml` remains a CAD input. Roll back through a normal revert if the new reuse path fails. The current permanent CI policy treats changes to the CI module as full impact.

## Open questions

- [ ] Measure checkout cost and actual reduction in full CAD work on a controlled promotion.
- [ ] Verify the permanent selection and exact merged evidence before enabling stable publication.
- [ ] Decide separately how to reuse baseline build outputs and independently tested modules.

## Evidence

Change 0152 diagnostic: 151 CI tests passed in run 48971000236, no CAD selected. Initial Change 0153 candidate `d2ca27a6c854e4e2b6f66c4454cd3c0c654871c9`: [CI 48971543903](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971543903), 154 tests passed in 1.492 s. The full roundtrip used real Git commits, synthetic complete evidence and mocked GitHub transport; it did not build CAD. [Pages 48971543897](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971543897) also passed. No live promotion yet.

Observed checkout steps on existing runs: ordinary PR 2 s (48971543903), permanent DEV 15 s (48966328849), independent DEV 13 s (48963077077). These are different runs, not a controlled comparison. The new promotion-only full-history checkout still needs a measured live test.
