# Change 0209 — Current generated tree for ordinary CAD publication

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; live publication verified |
| Author | ChatGPT, at maintainer request |
| Issue | [#550](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/550) |
| Base revision | `817d6e96973021e77a83c81b9f8e920e36db098a` |
| Dependencies | Changes 0205, 0207, 0208 |

## Problem

The existing build publisher uses a detached linked worktree of the generated
build branch. Its fetch retrieves the entire branch history, even though
ordinary publication only modifies the selected namespace in the current tree.
MAIN run 50123062112 took 15.89 s between the build publication command and
commit message. That includes all fetch, checkout, staging, commit and push
work; the individual costs have not yet been measured.

A failed fetch is currently treated as an absent generated branch, even if the
branch exists. This obscures network errors and can attempt an unnecessary
orphan initialization.

## Proposed contract

Keep the existing publication worktree and scope-update operations. Fetch only
the current generated tip at depth 1, no tags, no submodule recursion, with an
explicit local tracking ref and empty refmap. A shallow boundary can prevent
local fast-forward proof when another writer advances the branch; update only
the local remote-tracking ref with the usual plus refspec. The remote push
remains ordinary and non-forced; retries read the newest remote tip.

On fetch failure, query the exact remote branch. Initialize an orphan only
when the remote confirms absence. Otherwise fail without staging or pushing.
Report fetch and checkout timing. Preserve all prior source freshness checks,
scope update rules and exact candidate evidence. The separate historical MAIN
reuse proof continues to use complete history and must not be changed.

| ID | Verification |
| --- | --- |
| R1 | Real Git: retired generated blobs absent in a fresh writer, source unchanged, new commit direct child of current build tip, original remote history intact. |
| R2 | Existing real publication tests preserve MAIN, DEV, EXP and historical TEST sibling trees, incremental output and completion archive. |
| R3 | Existing competing-push retry with a shallow tracking ref succeeds without rewriting remote history. |
| R4 | Explicit missing branch creates an orphan; existing branch fetch failure refuses publication and does not create an orphan. |
| R5 | Fail if staged diff cannot be inspected; preserve no-op and source-freshness checks. |
| R6 | Record measured fetch/worktree and eventual live publication time. |

No CAD model, library pin, release, generated branch reset or new publisher.
Do not change EXP's historical implementation as part of this candidate.

## Local feasibility

Git 2.47.3, same immutable tip, five retired 2 MiB random blobs and one current
64 KiB blob, alternating three full and three depth-1 fetches in source
checkouts. Median full: 0.975 s and 10,556,560 object-store bytes. Median shallow:
0.021 s and 66,128 bytes. A linked worktree push created a direct child of the
current build tip, retained the earlier remote commit as ancestor and preserved
the sibling file. A separate shallow re-fetch without the plus refspec was
rejected locally after the remote advanced; use a plus only for the local
tracking ref, not for remote pushes. These are local transport observations,
not a production performance estimate.

## Open checks

- [x] Focused build-module and actual Git publication tests.
- [x] Permanent DEV and MAIN acceptance.
- [x] Live timing and generated scope isolation.

## Implementation checkpoint

The existing worktree helper retrieves only the current generated tip. The plus refspec affects only the local tracking ref; publication still uses an ordinary push. A failed fetch checks the exact remote branch before allowing orphan initialization. Added stage timings, refusal of a failed staged diff, and a fresh-source recheck before a no-op return. Historical MAIN reuse functions remain untouched. Four new real Git cases cover retired blobs, initial branch creation, fetch failure and failed staging inspection. The existing concurrency, stale source and sibling tests continue to execute the real publisher.

Candidate checkpoint: 3b5f50f042cecf71e515c61f92ebb33550a14e4b passed 344 build tests in run 50145830710 (including the four new cases and competing push); the Pages candidate run 50145830804 passed. No CAD requested. The exact final documentation-only update will be rechecked before integration.

## Permanent acceptance

PR [#551](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/551) integrated on DEV at
`b4827a5838438a17915ad7d0708a1cd228eb3164`.
Ordinary DEV run [50146535964](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50146535964)
passed all 82 baseline CAD cases (166.60 s CAD, 189.53 s pipeline).
Independent DEV run [50146558230](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50146558230)
passed all 82 full cases (421.58 s CAD, 437.51 s pipeline).

Promotion [#552](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/552) passed 742 software
tests and all 82 baseline CAD cases in run 50237169405, reusing the exact
independent DEV proof. The repository merge workflow integrated MAIN at
`5c556929c4f532e463a68e5f9b0ed5091142ae17`; its source tree equals the
qualified DEV tree. Permanent MAIN run
[50239260167](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50239260167)
passed 742 software tests and 82 baseline cases (130.55 s CAD, 142.58 s
pipeline).

| Live build writer | DEV | MAIN |
| --- | ---: | ---: |
| Fetch current tip | 7.42 s | 0.25 s |
| Create worktree | 1.12 s | 1.50 s |
| Push (first attempt accepted) | 6.02 s | 8.77 s |
| Complete command to commit message | 17.65 s | 13.28 s |

The earlier MAIN sample (50123062112) was 15.89 s. The latest MAIN sample
is 16.4% shorter, but these are different runners and revisions, not a
controlled benchmark. MAIN may already have generated Git objects from
promotion evidence checks. The fetch timing alone does not establish
a cold-fetch improvement. Transfer bytes were not measured.

The DEV build commit `19dd314b4aa37238dd8b95dfc6264c5f7d13b9d3`
is a direct child of the previous build tip and leaves MAIN and EXP
tree IDs unchanged. MAIN build commit
`cba184de322ec9007fa93bf3b1aa1361ea9de936` is its direct child and
preserves the DEV and EXP tree IDs. The MAIN Pages renderer 50239810143,
trusted writer 50239928451 and deployment 50239985517 succeeded.
Publication receipt names the exact MAIN source and generated build
revision above. Website commit `d1b74df04a3cb044d66035a44d4f240bf0787f11`
preserves DEV, EXP and TEST tree IDs from its predecessor.

All six requirements are met. No verification limits, model sources or
dependency pins changed. Selective retrieval of individual namespaces is
a separate performance investigation, not an acceptance requirement.
