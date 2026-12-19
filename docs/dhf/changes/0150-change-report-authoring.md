# Change 0150 — Require agents to write readable change documents

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and included in MAIN |
| Author | ChatGPT |
| Tracking | #441 (writing skill); #442 (implementation pull request) |
| Decision | Maintainer requested a writing skill on 12 December 2026. |
| Base (DEV) | `14284b573cf9a4ce51a5efc4de27da65e9d2ea36` |
| Dependency | Keep this pull request separate from #439, the TEST publication change. |

## Objective

Make numbered change documents understandable to engineers who do not know the implementation history.

## Previous situation and problem

The maintainer repeatedly requested clearer engineering English, explicit problems, testable requirements and recovery instructions. Existing reports mixed decisions, planned checks and execution details.

## Implemented changes

Add a mandatory repository-local change-report authoring skill, including structure, plain English rules, numbered requirements, test mapping, CI selection review, missing-fact markers, rollback and a self-review checklist. Link it from AGENTS and the change index.

## Verification method

Review the skill against maintainer feedback, resolve both links, check the worked requirement/test example, inspect the checklist and ensure no production code or model behavior changes.

## Verification results

PR #442 merged to DEV. MAIN #450 subsequently included Changes 0150–0158. The original document contains no measured writing-quality score or final test count. The current repository guidance continues to require the skill; this confirms its presence, not the quality of every historical report.

## Deviations and limitations

Installing guidance does not establish compliance by itself. Subsequent repeated readability problems require retrospective correction and actual review. No CAD performance effect is claimed.

## Conclusion and acceptance

Accepted via [#442](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/442) at DEV `51eb3ab39a7f7f271d74112d10ba0811703ffc89`; MAIN inclusion [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450). The skill is established as the authoring contract.

## Remaining work

Apply it to each numbered change and final delivery review. Keep the narrative concise and preserve requirements and evidence.

## Evidence

Issue #441; [#442](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/442); [authoring skill](../../../.agents/skills/change-report-authoring/SKILL.md).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0150-change-report-authoring.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | The skill must define the document structure and writing rules from the maintainer's review. |
| R2 | Each requirement must have a test method and expected result. |
| R3 | The skill must require a review of test selection before implementation. |
| R4 | AGENTS.md and the change index must link to the skill. |
| R5 | The skill must require a self-review before requesting review. |

### Out of scope

No CAD model, test framework, CI workflow or publication policy changes.
Rewrite Change 0149 separately after the skill is established.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Document structure | R1 | Compare the skill with the supplied review. | All requested sections and English writing rules are present. |
| Test traceability | R2 | Read the example requirement and test. | A numbered requirement maps to a method and expected result. |
| CI selection | R3 | Read the verification guidance. | It requires checking both focused and permanent builds. |
| Links | R4 | Resolve both relative links in the branch. | Both point to the skill. |
| Self-review | R5 | Read the checklist. | It covers clarity, requirements, evidence, unknowns and rollback. |
| Scope | R1–R5 | Inspect the changed file list. | Only documentation and the required branch build selection change. |

### Rollout

1. Update the skill in pull request #442 using the supplied review.
2. Review the changed Markdown and links.
3. Integrate through the existing merge policy after the separate TEST
   publication promotion is complete.
4. Apply the accepted skill to Change 0149 in a separate documentation change.

### Risks and rollback

| Risk | Control |
| --- | --- |
| A small change becomes unnecessarily long. | Allow a one-line section where that is enough. |
| An agent invents missing facts. | Require [TO CONFIRM] and a review of the actual source. |
| The documentation change interferes with TEST activation. | Keep the pull requests separate. |

Rollback: revert the documentation change through the normal merge process.
