# Change 0153 — Reuse full CAD results after change-report edits

| Field | Value |
| --- | --- |
| Status | Integrated on DEV and MAIN; controlled live saving not established in original delivery |
| Author | ChatGPT, at maintainer request |
| Decision | Implement a restricted extension to existing promotion evidence reuse |
| Issue | #259 — redundant documentation CI |
| Infrastructure | i005 |
| Base revision | `456fcaca1c3b575eee23511612cd9d7b7e40c120` (Change 0152 candidate) |
| Dependencies | Change 0152; existing full DEV evidence and stable promotion receipts |

## Objective

Allow a complete earlier independent DEV result to support a promotion when Git proves that CAD inputs did not change. Retain the original verification evidence without relabeling it.

## Previous situation and problem

The existing promotion path could reuse only a full independent run at the exact source. A report-only commit made that evidence ineligible, causing repeated full CAD checks even when the geometry was unchanged.

## Implemented changes

Promotion prefers exact-source evidence, then considers earlier successful independent DEV runs. An earlier source must be an ancestor with changes restricted to regular numbered reports, their Markdown index or the ignored root work request. The workflow validates the original receipt, complete inventory, dependency pins and required model checks. The new promotion receipt identifies the target source separately; original plan and result files remain unchanged.

The retention and stable installation paths repeat the source comparison. Missing or invalid proof falls back to full verification. Existing baseline CAD builds and software tests remain required. Ordinary work-branch checkout stays shallow; the historical implementation requested full history for same-repository promotions.

## Verification method

Use real Git history and complete simulated qualification bundles with mocked GitHub transport. Exercise exact-source preference, incorrect repositories, changed inputs, incomplete bundles and tampered origin. Compare original evidence bytes through retention and installation. Run CI and workflow tests.

## Verification results

| Check | Result |
| --- | --- |
| Initial candidate | 154 CI tests in 1.492 s; no CAD selected. |
| Final candidate #447 | 156 CI tests in 2.182 s; no CAD selected; read-only Pages passed. |
| Ordinary permanent DEV | 54/54 cases; CAD build and verification 79.53 s; total build pipeline 91.40 s. |
| Independent permanent DEV | 54/54 cases; CAD build and verification 405.28 s; total build pipeline 415.76 s. |

The full independent run produced reusable evidence. The two permanent timings represent different verification profiles, not a before/after speed comparison.

## Deviations and limitations

The candidate proved the roundtrip with simulated evidence, not a live documentation-only promotion. Historical checkout samples were 2 s for an ordinary PR, 15 s for permanent DEV and 13 s for independent DEV; runner and revision conditions were not controlled. The original delivery did not demonstrate net savings or measure the cost of the new promotion history retrieval.

## Conclusion and acceptance

Integrated through #447 on DEV; subsequently included in MAIN promotion #450. The restricted reuse mechanism was implemented and its permanent DEV gates passed. No baseline build was removed by this change. Later Changes 0154–0157 address evidence retention and ordinary MAIN output separately.

## Remaining work

Evaluate live eligible promotion timing against equivalent work. Keep the original result identity and full fallback. Later checkout architecture changes must be assessed separately from this historical implementation.

## Evidence

Initial `d2ca27a6c854e4e2b6f66c4454cd3c0c654871c9`: [48971543903](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971543903), Pages [48971543897](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971543897). Final `0aa0642af2292c517774293748ff1f651f8f596a`: [48971930436](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971930436), Pages [48971930482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971930482). [#447](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/447) merged `f81f4b6c618740a18435150df9eedfb4cb8795d8`. Permanent [48972062169](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48972062169) and [48972071015](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48972071015); artifact 16616580270. Timing and integration recorded in [issue #259](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/259). MAIN inclusion [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0fa6017ca7b6de51a35ae99646df92735651ae68/docs/dhf/changes/0153-reuse-report-only-evidence.md) preserves the complete historical evidence, initial open questions and chronology. Selected PR and Actions metadata and issue #259 were checked during this retrospective. Detailed timings are retained from the historical reports; no historical tests were rerun. Later MAIN inclusion was checked through promotion #450 and Git ancestry; this does not establish every live reuse case.

## Original acceptance contract

The original requirements, verification methods, rollout and rollback controls follow. They describe the original contract, not current outstanding work.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Consider only successful independent DEV runs from the existing repository and workflow. Prefer exact-source evidence. |
| R2 | Accept an earlier source only if Git proves ancestry and all changed paths are regular numbered change reports, their Markdown index or root `build.yml`. Permanent selection ignores the latter. |
| R3 | Verify the earlier receipt against its actual Git tree and the complete current active inventory, pins and required model checks. |
| R4 | Retain the original receipt, full build plan and result files unchanged. The new promotion receipt identifies the promotion source separately. |
| R5 | Recheck the Git comparison when retaining and installing the promotion bundle. Reject tampered origin, missing history and incomplete evidence. |
| R6 | Do not reduce the existing primary baseline build, module tests or MAIN publication build. Never reduce checks when evidence is unavailable. |
| R7 | Keep ordinary work-branch checkout shallow; obtain history only for a same-repository promotion. |

### Out of scope

Skipping baseline CAD builds, changing module impact, general documentation exclusions, TEST publication, changing model requirements or reusing partial evidence.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Candidate selection | R1 | Exercise ordered workflow run fixtures, including failed, wrong-repository and invalid runs. | Exact successful complete evidence wins; unrelated runs cannot supply evidence. |
| Git changes | R2 | Compare real commits containing reports, index, work request, model inputs and unknown files. | Only permitted regular-file changes pass. |
| Complete evidence | R3 | Exercise the existing bundle validator against earlier complete and incomplete artifacts. | Only a complete matching bundle passes. |
| Origin retention | R4, R5 | Carry an earlier-source fixture through download, promotion retention and stable installation. Compare the original plan and proof; tamper with source/tree and change CAD inputs. | Original proof remains identical; altered inputs and provenance fail. |
| Existing gates | R6 | Run the CI and existing promotion tests. | Exact reuse and full fallback remain valid; no changes to primary build or publication selection. |
| Checkout | R7 | Inspect the parsed workflow in the existing workflow tests. | Only same-repository DEV-to-MAIN promotion requests full history. |

### Rollout

1. Record the successful Change 0152 diagnostic.
2. Extend the existing promotion module and its tests.
3. Run the existing CI tests on the candidate. Do not select CAD on the work branch.
4. Review the exact candidate and reconcile independent PR #445 if necessary.
5. Before permanent integration, check the full-impact CI rule and obtain the required DEV evidence. Do not promote solely on this diagnostic.

### Risks and rollback

Missing history, invalid receipt, changed model input or incomplete artifact must cause the existing full fallback. The allowlist is deliberately small. The work request does not select permanent builds; root `ci.yml` remains a CAD input. Roll back through a normal revert if the new reuse path fails. The current permanent CI policy treats changes to the CI module as full impact.
