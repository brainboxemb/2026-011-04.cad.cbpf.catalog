# Change 0210 — Fetch only the scopes required by the ordinary CAD writer

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN for selective object retrieval; no established elapsed-time improvement |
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

- [x] Candidate real Git tests and existing build tests.
- [x] Permanent DEV and MAIN behavior and live timings.
- [x] No further writer optimization justified by these samples.

## Implementation checkpoint

The existing worktree helper now uses a dedicated local remote alias, rejects an alias that points to a different URL, and requests blob:none at depth 1. It materializes the required scope in a sparse linked worktree and retains ordinary push to origin. Three additional real Git tests cover alias collision, unsupported filter and filtered rolling TEST; the existing retired-object and concurrency checks now exercise filtering. Actual candidate results are pending.

## Permanent acceptance

Candidate #555 passed 347 build tests and Pages verification in runs
50242236193 and 50242236167. The prescribed merge workflow integrated DEV
at `1341da245b5c2eb937365f9e5de445c79d5ff0b5`. Ordinary DEV
[50242431319](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242431319)
passed 82 baseline cases (153.03 s CAD, 169.99 s pipeline). Independent
DEV [50242487602](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242487602)
passed 82 full cases (469.11 s CAD, 486.04 s pipeline), retaining the
exact full qualification bundle. DEV renderer 50242974049, trusted
publication 50243117510 and deployment 50243171040 succeeded.

Promotion #556 passed 745 software tests and 82 baseline cases
(151.63 s CAD, 166.29 s pipeline) in run 50247645804, using the exact
independent DEV proof. MAIN revision
`3f7336ed1979b85739ef4219561a28dcbfa8a2fe` has the same source tree.
Permanent MAIN [50248227204](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50248227204)
passed 745 software tests and 82 baseline cases (187.41 s CAD, 199.87 s
pipeline). The renderer 50248945215, trusted writer 50249061107 and
deployment 50249137630 succeeded.

| Ordinary CAD writer | DEV 0209 | DEV 0210 | MAIN 0209 | MAIN 0210 |
| --- | ---: | ---: | ---: | ---: |
| Tip fetch | 7.42 s | 0.26 s | 0.25 s | 0.31 s |
| Worktree (including lazy retrieval) | 1.12 s | 9.11 s | 1.50 s | 0.87 s |
| Combined fetch and worktree | 8.54 s | 9.37 s | 1.75 s | 1.18 s |
| Push, first attempt accepted | 6.02 s | 5.74 s | 8.77 s | 9.48 s |
| Command to commit message | 17.65 s | 17.39 s | 13.28 s | 14.66 s |

DEV is 1.5% shorter and MAIN 10.4% longer in these live samples. Neither
is a controlled speed comparison. The new DEV worktree time includes the
lazy download of required files; a faster initial fetch is not a faster
complete download. No unsupported-filter warning occurred during the
live writes. Actual network transfer bytes were not measured.

The DEV build commit `37f6fa1b68d6526fee6047657a78fb63d6deceba`
descends directly from `cba184de322ec9007fa93bf3b1aa1361ea9de936`
and preserves MAIN and EXP trees. MAIN build commit
`8e8c993c539192f5fc1d7b8bc3f2e364443f4b8e` is its direct child and
preserves DEV and EXP. Website commit
`e7c626c1018c5ddfa0818d2aff461f0a0725fef7` preserves DEV, EXP and TEST
from its parent. The published MAIN receipt identifies the exact
source and build revisions.

## Additional controlled evidence and decision

A further local Git 2.47.3 probe used three fresh clones per method
and 22 independent 1 MiB blobs. Median full fetch plus checkout:
3.072 s and 23,078,435 local object bytes. Sparse DEV:
0.631 s and 8,396,255 bytes. Sparse checkout configuration alone did
not materialize the selected files; reset was necessary and triggered
one lazy fetch per trial. All commits preserved sibling trees, source
HEAD and exact parent. A warm MAIN probe with the full tip already
available measured 2.423 s versus 0.050 s, without a lazy fetch in the
sparse path. These file:// results are not predictions for GitHub.

The actual previous generated tip contained 300.72 MB of unique logical
blob data; DEV required 169.00 MB. Selective retrieval can therefore
omit up to 131.73 MB of that logical content on a cold DEV checkout.
Compression, prior objects and transfer bytes are different quantities.
The DEV write introduced 61.77 MB of logical blobs absent from the previous
tip, mainly editable model and session files. Keep those files and all
verification evidence intact.

Retain the scoped checkout for demonstrated isolation and reduced object
retrieval, not for an established elapsed-time gain. Do not add another
publisher or further Git optimization based on these timings alone.
The current independent TEST review route does not use this writer.
Historical EXP source remains unchanged. Existing scheduler hints cover
only 54 of 82 cases; follow-up profiling is recorded in #10.

## Work record

No CAD model, pin, test-selection rule or acceptance limit changed.
The candidate and promotion passed the required gates without a rerun.
The additional probes and scheduling analysis were completed while CI ran.
Active labor duration was not measured; the requested 30-minute block
cannot be claimed from workflow timestamps.
