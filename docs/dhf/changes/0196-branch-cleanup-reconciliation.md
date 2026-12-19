# Change 0196 — Reconcile temporary branches safely

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; historical unmerged work retained |
| Author | ChatGPT, at maintainer request |
| Decision | Clean up integrated temporary branches; report unmerged work separately |
| Issue | [#517](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/517) |
| Base revision | `4fa8af3ccb93c8865d6fa3a8653ed77af1650351` |
| Dependencies | Existing branch-cleanup module and merge policy |

## Objective

Remove integrated temporary branches automatically without deleting unmerged work. Identify the remaining branches so the maintainer can decide how to handle them.

## Previous situation and problem

The sweep read at most 100 branches and considered whether any earlier pull request had merged. It did not establish that the current branch head was the integrated revision. A rejected deletion could be reported as a success. Missed merge events left branches behind.

## Implemented changes

The branch-cleanup module reads all pages of branch and pull request data. It distinguishes active, integrated, advanced or reused, closed-unmerged and no-PR branches. Automatic deletion requires an exact merged head, no open pull request and a Git lease that rejects a moved ref.

A scheduled sweep and manual request apply the same policy. A read-only audit reports decisions without deleting anything. Permanent and generated branches remain outside the cleanup scope. TEST preview retirement is independent.

## Verification method

Use paginated API fixtures for each branch category and a real local bare Git remote to test a moved ref. Verify rejection of open, reused and unmerged branches, protected branches and incomplete data. Observe a real post-merge deletion and separately inspect the historical branch inventory.

## Verification results

| Check | Recorded result |
| --- | --- |
| Candidate CI | Passed. |
| Ordinary and independent DEV verification | Passed, as recorded in the historical report. |
| Real post-merge reconciliation | Removed the exact integrated head of PR #518 using a Git lease. |
| Historical inventory | 54 closed-unmerged branches had commits ahead of DEV and at least one differing branch-changed file outside build.yml. |
| No-PR inventory | Two of four were strict DEV ancestors; two diverged. None met the automatic deletion rule. |

The initial inspection counted 72 branches, including the Pages integration branch. Fourteen sampled older temporary branches had closed-unmerged pull requests; that sample was not the complete classification. No historical unmerged branch was deleted.

## Deviations and limitations

A differing file or commit ahead of DEV does not prove that the branch's useful changes are absent from DEV. The audit cannot replace a semantic review of that work. No comparable before/after sweep duration or scheduled live deletion measurement was recorded in the original report.

## Conclusion and acceptance

Accepted on DEV in #518 and promoted to MAIN in #513. Exact-head cleanup was demonstrated by the live deletion of the integrated PR branch. The historical inventory was intentionally retained, not treated as a cleanup failure. No model or release changes were made.

## Remaining work

The maintainer must decide whether to retain or explicitly dispose of the historical unmerged and no-PR branches. Do not relax the exact merged-head rule to clear the inventory.

## Evidence

- [Issue #517](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/517) contains the inventory audit.
- [PR #518](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/518), DEV merge `0fbd74db2e7c356ea85a4531a8af9aba652e0604`; MAIN promotion [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513).
- Candidate [49734919716](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49734919716), ordinary DEV [49737919453](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49737919453), independent DEV [49737941379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49737941379).
- Cleanup [49737922041](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49737922041) succeeded; recorded lease-protected deletion at 06:47:54 UTC on 16 December 2026.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a2dfc480677b2be16afe1ef1c38e9cd2f3ca0a15/docs/dhf/changes/0196-branch-cleanup-reconciliation.md) preserves the complete historical evidence and chronology. Selected PR and run metadata were checked during this retrospective; detailed historical measurements and tree comparisons are retained from the original records. No historical tests were rerun.

## Original acceptance contract

The following requirements, test expectations and rollout controls are preserved from the original proposal. They describe the original contract, not outstanding work.

### Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Classify every configured temporary branch using paginated current branch and PR data. | Simulated multiple pages: all branches appear once; active, exact merged, advanced, closed unmerged and no-PR cases are distinct. |
| R2 | Automatically remove only an exact merged temporary head with no open PR. | A reused branch, open PR or closed unmerged PR must not be deleted. |
| R3 | Protect deletion against a moved ref. | Local Git race: lease rejects a changed head; new commit remains reachable. |
| R4 | Recover missed cleanup events. | Scheduled and manual sweep use the same policy; a read-only audit reports decisions without writes. |
| R5 | Preserve permanent/generated branches and independent TEST cleanup. | No permanent/generated branch is eligible; no Pages or CAD output is changed. |

### Out of scope

No automatic deletion of closed unmerged or unproven branches. No model or release changes. No change to merge acceptance.

### Rollout

1. Reserve this change and add the read-only classification.
2. Apply exact-head checks to both post-merge and sweep paths.
3. Exercise lease-protected deletion using a local Git remote.
4. Qualify scheduled and manual workflow routes.
5. Review the real inventory before live cleanup.

### Risks and rollback

Deleting a reused branch can discard unmerged work. Require exact PR head evidence, a current open-PR check and an explicit Git lease. Fail closed if data are incomplete or a deletion is rejected. Revert the workflow and module through normal merge policy if the reconciliation is incorrect. Do not recover by force-pushing.
