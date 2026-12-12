# Change 0150 — Require agents to write readable change documents

| Field | Value |
| --- | --- |
| Status | Proposed; updated skill awaiting review |
| Author | ChatGPT |
| Tracking | #441 (writing skill); #442 (implementation pull request) |
| Decision | Maintainer requested a writing skill on 12 December 2026. |
| Base (DEV) | `14284b573cf9a4ce51a5efc4de27da65e9d2ea36` |
| Dependency | Keep this pull request separate from #439, the TEST publication change. |

## Summary

Make change documents readable for engineers who do not know the history.
Add a mandatory writing skill based on the maintainer's review of Change 0149.
The skill requires a clear comparison of behaviour, testable requirements and
a rollback plan.

## Problem

The maintainer repeatedly has to ask for clearer engineering English.
Change 0149 puts several requirements in one paragraph. It does not explain
the problem or describe how to recover from a failed publication.

## Behaviour

| Today | After this change |
| --- | --- |
| General writing guidance in AGENTS.md | A dedicated skill with a fixed structure and examples |
| Requirements and tests may be mixed together | Numbered requirements mapped to verification checks |
| Missing details may be unclear | Unknown facts marked [TO CONFIRM] |
| Test scope may be reviewed too late | Check CI selection before implementing a change |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | The skill must define the document structure and writing rules from the maintainer's review. |
| R2 | Each requirement must have a test method and expected result. |
| R3 | The skill must require a review of test selection before implementation. |
| R4 | AGENTS.md and the change index must link to the skill. |
| R5 | The skill must require a self-review before requesting review. |

## Out of scope

No CAD model, test framework, CI workflow or publication policy changes.
Rewrite Change 0149 separately after the skill is established.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Document structure | R1 | Compare the skill with the supplied review. | All requested sections and English writing rules are present. |
| Test traceability | R2 | Read the example requirement and test. | A numbered requirement maps to a method and expected result. |
| CI selection | R3 | Read the verification guidance. | It requires checking both focused and permanent builds. |
| Links | R4 | Resolve both relative links in the branch. | Both point to the skill. |
| Self-review | R5 | Read the checklist. | It covers clarity, requirements, evidence, unknowns and rollback. |
| Scope | R1–R5 | Inspect the changed file list. | Only documentation and the required branch build selection change. |

## Rollout

1. Update the skill in pull request #442 using the supplied review.
2. Review the changed Markdown and links.
3. Integrate through the existing merge policy after the separate TEST
   publication promotion is complete.
4. Apply the accepted skill to Change 0149 in a separate documentation change.

## Risks and rollback

| Risk | Control |
| --- | --- |
| A small change becomes unnecessarily long. | Allow a one-line section where that is enough. |
| An agent invents missing facts. | Require [TO CONFIRM] and a review of the actual source. |
| The documentation change interferes with TEST activation. | Keep the pull requests separate. |

Rollback: revert the documentation change through the normal merge process.

## Open questions

- [ ] Review and accept the updated skill.
- [ ] Resolve the open technical questions in Change 0149 during its separate rewrite.
