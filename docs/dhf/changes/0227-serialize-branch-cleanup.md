# Change 0227 — Serialize branch cleanup writers

| Field | Value |
| --- | --- |
| Status | Proposed correction |
| Issue | #517 |
| Base | `a686e9ad9ccf533ec5c2ad1f3a991db11c81235e` |
| Dependency | Change 0226 |

## Problem

The first live retirement removed all 70 redundant branches and retained all 69 exact unmerged heads. However, the MAIN promotion dispatched a sweep and a second manually requested sweep overlapped. Both reported failed competing ref writes, even though their combined outcome was correct. DEV merge-dispatched cleanup also skipped because Change 0226 restricted every write dispatch to MAIN.

## Intended behaviour

Only one branch-cleanup writer runs at a time across all triggers and source lanes. Queue write requests without cancelling pending work. The merged-PR path and accepted permanent-lane dispatch preserve integrated-head cleanup. Historical unmerged retirement remains restricted to MAIN, including its scheduled and owner-comment requests. Audit remains read-only. No change to archive identity, exact Git leases, accepted merge targets or CAD.

## Verification

- Parse the workflow contract: both write jobs share a repository-wide concurrency group with queue max; no cancel-in-progress; audit has no write permission.
- Test the integrated-only sweep: exact integrated heads removed, closed-unmerged heads retained, all existing archive/lease protections retained.
- Test repeat sweep against an already cleaned inventory and verify no archive writes.
- On MAIN, run cleanup with the final inventory and confirm success and no unintended removals. Check the actual DEV-dispatched cleanup, then the final inventory and archive tag identity.

GitHub Actions queue semantics: https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency . A full queue can reject a request; report it and retry explicitly. No change to permanent branch integration policy.

## Live evidence from Change 0226

- #613 accepted DEV, #614 accepted MAIN at `7e8c399c8dacd06400bb9b964d54f7eaaabb14ee`.
- 50510160819 archived 12 and deleted one integrated head; 51 competing attempts failed. 50510176748 archived the other 51; seven competing attempts failed. 50510241932 archived six exact no-PR heads successfully.
- Independent branch inventory: 10 remaining (six non-temporary refs, four open PR heads). All 69 archive tag names resolved to the expected original commit. No unmerged commit was lost.
- 50509356033 skipped the DEV-dispatched sweep. Restore it without enabling unmerged retirement from DEV or EXP.
