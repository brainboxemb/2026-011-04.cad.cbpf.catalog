# Change 0210 — Fetch only the scopes required by the ordinary CAD writer

| Field | Value |
| --- | --- |
| Status | Implemented on candidate branch; CI and permanent acceptance open |
| Author | ChatGPT, at maintainer request |
| Decision | Trial selective checkout within the existing publisher |
| Issue | [#554](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/554) |
| Base revision | `068f2b65bcbb18168dd81438a610316996445eb4` |
| Dependencies | Changes 0205, 0208, 0209 |

## Summary

The writer now fetches only the current build revision but still materializes every environment. Retrieve the current commit and tree metadata without unrelated file contents. Materialize only the scopes needed by the existing update operation. Keep every other tree intact and use ordinary Git pushes.

## Problem

The ordinary DEV writer spent 7.42 s fetching the current build tree in run 50146535964. The later MAIN writer spent 0.25 s on the same stage, possibly because proof retrieval had already populated its object store. The prior generated tree contained 409.79 MB of logical files; these are not network transfer measurements. Independent environment writes need not read one another's files.

## Behaviour

| Current | Proposed |
| --- | --- |
| Depth-1 fetch from origin, checkout complete tip | Depth-1 blob-filtered fetch using a dedicated local remote alias; sparse linked worktree |
| Ordinary permanent write reads the complete tree | Materialize only the target scope |
| Historical rolling TEST reads DEV and TEST plus unrelated scopes | Materialize DEV and TEST, keep all validation |
| Ordinary source fetch and historical proof | Unchanged origin configuration and full historical proof |
| Push and retry | Same non-forced push to origin; re-fetch current tip after rejection |

A Git promisor remote provides missing blobs on demand. A dedicated repository-local alias uses the same URL as origin and retains that role for subsequent reads. Do not configure origin as a partial clone. A server may ignore the requested filter; log its warning and keep sparse checkout and normal proof.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | With a filter-enabled remote and a fresh writer, no unrelated scope blob or retired historical blob is retrieved. |
| R2 | A successful write must preserve every sibling tree ID and create a direct child of the current remote build tip. |
| R3 | Full and incremental writes, rolling TEST baseline and previous review reads, and first publication must retain existing behavior. |
| R4 | Source checkout, source refs, ordinary origin fetch configuration and historical MAIN proof must remain unaffected. |
| R5 | Failed fetch, invalid alias, stale input, and staged-diff errors must fail without writing. Competing writes must retry from the latest tip. |
| R6 | An unsupported Git filter must be logged and publication must remain correct. |
| R7 | Record requested scope, fetch, checkout and push durations and compare real production samples without attributing runner differences to this change. |

## Out of scope

No new publisher, generated branch, workflow, CAD source, pin, verification limit, history rewrite, or change to the separate MAIN reuse proof. No integration into the historical EXP branch.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R2 | Real filter-enabled bare Git remote; unique retired and sibling blobs; inspect with no lazy fetch | Missing blobs remain absent after push; parent and all sibling tree IDs match |
| R2, R3 | Existing real publication tests including incremental update, full MAIN, EXP and rolling TEST | Exact output and completion archive; no sibling change |
| R4 | Real origin source fetch after filtered publication and inspect source HEAD, file and remote settings | Source untouched; origin fetch obtains new blob normally; existing MAIN proof tests pass |
| R5 | Existing failure and competing-push tests; alias collision test | No unsafe write; rejected stale push retries and preserves competing write |
| R6 | Real local remote with filtering disabled | Warning recorded; exact result and sibling trees unchanged |
| R7 | DEV ordinary publication and subsequent MAIN gate | Actual stage timings and scope identity; no loss of acceptance evidence |

Local feasibility: three fresh Git 2.47.3 file:// clones per mode, 22 independent 1 MiB blobs. Median full shallow fetch and checkout 2.948 s / 23,078,408 local object bytes; sparse DEV 0.625 s / 8,396,227 bytes. Two competing writers, replacement, deletion, normal push, and unsupported-filter fallback passed. A separate alias fixture preserved ordinary origin fetch behavior, retained 14 missing sibling blobs, and materialized DEV plus TEST correctly. Synthetic observations are not production benchmarks.

## Rollout

1. Reserve this record and use the existing build module.
2. Change only the writer's fetch and worktree preparation; test with real Git.
3. Run focused candidate build tests. The build module has model impact, so permanent DEV builds and independent verification retain normal model selection.
4. Verify DEV scope publication; use the normal exact-source promotion and MAIN gates.
5. Record live timings and unchanged sibling trees before accepting.

## Risks and rollback

Sparse checkout must never cause unselected tracked files to be staged as deletions. Compare sibling tree IDs in real Git tests. Keep the dedicated alias restricted to the same origin; refuse a conflicting alias. The alias remains available for lazy retrieval while the checkout exists. Restore the accepted 0209 fetch and checkout through normal source integration if the candidate is unsafe or does not justify its complexity.

## Open questions

- [ ] Candidate real Git tests and existing build tests.
- [ ] Permanent DEV and MAIN behavior, including actual GitHub filtering and benefit.
- [ ] Whether any further optimization is justified after production measurement.

## Implementation checkpoint

The existing worktree helper now uses a dedicated local remote alias, rejects an alias that points to a different URL, and requests blob:none at depth 1. It materializes the required scope in a sparse linked worktree and retains ordinary push to origin. Three additional real Git tests cover alias collision, unsupported filter and filtered rolling TEST; the existing retired-object and concurrency checks now exercise filtering. Actual candidate results are pending.
