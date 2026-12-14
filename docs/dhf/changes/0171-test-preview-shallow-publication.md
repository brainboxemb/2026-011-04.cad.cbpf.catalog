# Change 0171 — Fetch only the revisions needed for TEST publication

Status: implemented on a draft branch; module tests pending. Not accepted. Issue #10. Related review behavior: #453.

## Objective
Shorten the time between completed CAD CI and the TEST review appearing online. Run 49244513357 started at 08:28:52 UTC; deployment 49244929119 completed at 08:31:49 UTC on 2026-12-14 (177 s). CAD pipeline: 29.56 s; CI workflow: 57 s; TEST publication workflow: 44 s; Pages workflow: 54 s; final deployment: 25 s. Workflow intervals overlap slightly and gaps exist; do not sum them as elapsed time. The trusted publisher checkout took about 19.5 s, the stable renderer checkout about 19.6 s. The actual four Hugo runs reported 2.44 s combined. The primary next target is Git transfer, not image generation.

## Scope
| Current | Proposed |
|---|---|
| Trusted TEST publisher fetches all branches and history. | Fetch only the exact stable source commit. |
| TEST publisher fetches the generated build branch with unrestricted history. | Fetch the current build tip only, including its complete tree, on each retry. |
| Permanent publisher and Pages check historical ancestry. | Leave their history and behavior unchanged. |

No CAD changes, toolchain changes, verification reductions, extra publication routes, source-branch writes or altered artifact authorization. The stable renderer's ancestry requirements are outside this first diagnostic.

## Requirements
| ID | Requirement |
|---|---|
| R1 | TEST executes only trusted stable code from the exact current stable SHA. Preserve candidate SHA, artifact identity and authorization checks. |
| R2 | A TEST publication from a depth-one stable checkout must preserve MAIN, DEV and EXP tree identities and the prior build commit as its parent. |
| R3 | A concurrent update must be fetched again without force push; an older review must not replace a newer review. |
| R4 | Permanent publishing must continue using the existing history fetch path. |
| R5 | Measure exact CI-to-deployment elapsed time after approved integration; do not claim a live speedup from local Git fixtures. |

## Ordered checks
1. Add the change reservation and select build/test-publication unit tests only.
2. Run the existing real Git fixture for TEST from a depth-one clone, including multiple generated commits; assert parent and sibling identities. Exercise the existing concurrent-review and stale-source tests.
3. Check workflow depth, permissions and exact source requirements. Run the selected module suites; review any failure without weakening requirements.
4. Only after owner-authorized integration and normal permanent promotion, measure repeated live TEST workflows with exact input identity and compare checkout and end-to-end time.

Risk: a shallow fetch may not support an ancestry check or non-fast-forward retry. Preserve all existing guards, prove the TEST-only path with actual Git remotes, and leave the permanent history path unchanged. Revert this isolated change if equivalent output or ordering cannot be demonstrated. No 60-second end-to-end claim until measured.

## Candidate implementation
The stable publisher workflow uses checkout depth one; the shared worktree helper adds an explicit `shallow` argument, enabled only for the TEST namespace. The permanent call uses the original fetch behavior. All existing local TEST publisher fixtures now start from a depth-one stable clone; a new real-Git test checks the new generated commit's exact parent, retained history on the remote, absence of the older generated commit in the shallow checkout and unchanged sibling trees. The existing ordering, concurrent push and stale-source tests are unchanged in their assertions. The workflow contract test also checks the checkout depth and credentials. No live timing claim.

## First CI result and correction
Run 49246115150 executed 333 build tests; two existing review-order tests failed after a second fetch. A depth-one ref update cannot prove the previous local tracking ref is an ancestor, so Git may reject the update. The original helper then treated fetch failure as branch absence. Refresh only the local remote-tracking ref with an explicit fetch refspec; this is not a force push and does not change remote branch history. Fail closed if a shallow TEST fetch fails, since a durable DEV baseline is required. Add a test proving a fetch error cannot create an orphan replacement or push. Existing repeated-review and concurrent-review tests retain their original expectations. New CI pending.
