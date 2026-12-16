# Change 0196 — Reconcile temporary branches safely

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; historical unmerged work retained |
| Author | ChatGPT, at maintainer request |
| Decision | Clean up integrated temporary branches; report unmerged work separately |
| Issue | [#517](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/517) |
| Base revision | `4fa8af3ccb93c8865d6fa3a8653ed77af1650351` |
| Dependencies | Existing branch-cleanup module and merge policy |

## Summary

Temporary branches accumulate when pull requests close without merging. The current sweep only recognizes merged requests and does not check the exact branch head. Add a complete inventory and make automatic cleanup safe and repeatable. Keep source cleanup separate from deleting a closed TEST preview.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| The sweep reads at most 100 branches and checks only whether any old PR merged. | Inspect all temporary branches and bind integration evidence to the exact current commit. |
| A rejected deletion can be reported as successful. | Report actual deletion results and errors. |
| Cleanup depends on merge dispatch or a manual request. | Reconcile periodically as well. |
| Closed unmerged work is left without explanation. | Identify it in an inventory and require explicit disposal rather than silently deleting it. |

The initial read-only inspection found 72 branches, including the new Pages integration branch. Fourteen sampled older temporary branches had closed, unmerged pull requests. This is a sample, not the complete classification.

## Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Classify every configured temporary branch using paginated current branch and PR data. | Simulated multiple pages: all branches appear once; active, exact merged, advanced, closed unmerged and no-PR cases are distinct. |
| R2 | Automatically remove only an exact merged temporary head with no open PR. | A reused branch, open PR or closed unmerged PR must not be deleted. |
| R3 | Protect deletion against a moved ref. | Local Git race: lease rejects a changed head; new commit remains reachable. |
| R4 | Recover missed cleanup events. | Scheduled and manual sweep use the same policy; a read-only audit reports decisions without writes. |
| R5 | Preserve permanent/generated branches and independent TEST cleanup. | No permanent/generated branch is eligible; no Pages or CAD output is changed. |

## Out of scope

No automatic deletion of closed unmerged or unproven branches. No model or release changes. No change to merge acceptance.

## Rollout

1. Reserve this change and add the read-only classification.
2. Apply exact-head checks to both post-merge and sweep paths.
3. Exercise lease-protected deletion using a local Git remote.
4. Qualify scheduled and manual workflow routes.
5. Review the real inventory before live cleanup.

## Risks and rollback

Deleting a reused branch can discard unmerged work. Require exact PR head evidence, a current open-PR check and an explicit Git lease. Fail closed if data are incomplete or a deletion is rejected. Revert the workflow and module through normal merge policy if the reconciliation is incorrect. Do not recover by force-pushing.

## Open checks

- [x] Complete live branch inventory.
- [x] Exact candidate CI and live merge-triggered reconciliation.
- [ ] Separate owner decision on historical unmerged and no-PR branches.

## Acceptance evidence — 2026-12-16

PR #518 merged into DEV at `0fbd74db2e7c356ea85a4531a8af9aba652e0604`. Candidate CI 49734919716, ordinary DEV 49737919453, independent qualification 49737941379 and real cleanup 49737922041 succeeded. The cleanup run removed the exact integrated #518 head with a Git lease at 06:47:54 UTC. MAIN promotion #513 included this change.

The later audit in #517 found 54 closed, unmerged branches with commits ahead of DEV and at least one differing branch-changed file outside build.yml. This is not semantic proof that none of their changes were transferred. Two of four no-PR branches are strict DEV ancestors; the other two diverge. None meets the current exact merged-PR-head deletion rule. No historical branch was deleted. An explicit disposal decision is required; keep scheduled reconciliation for eligible integrated heads.
