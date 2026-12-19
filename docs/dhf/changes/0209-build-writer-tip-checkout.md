# Change 0209 — Current generated tree for ordinary CAD publication

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; live publication verified |
| Author | ChatGPT, at maintainer request |
| Issue | [#550](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/550) |
| Base revision | `817d6e96973021e77a83c81b9f8e920e36db098a` |
| Dependencies | Changes 0205, 0207, 0208 |

## Objective

Avoid fetching obsolete CAD output when the ordinary publisher updates the generated build branch.

## Previous situation and problem

The linked worktree fetched all build history. An earlier MAIN command took 15.89 s without stage timings. A failed fetch was treated as a missing branch, potentially initiating an unnecessary orphan publication.

## Implemented changes

The existing worktree helper retrieves only the current build tip at depth one. The plus refspec updates the local tracking ref only; remote pushes remain ordinary. After a fetch failure the writer checks the exact remote branch and initializes an orphan only for confirmed absence. Staged-diff inspection failure stops publication. Historical MAIN proof remains unchanged.

## Verification method

Compare full and shallow retrieval of the same Git tip with retired blobs; test first publication, existing-branch fetch failure, failed staged diff, concurrent updates and sibling preservation. Run the build suite and normal permanent gates, inspect commit parents and actual timings.

## Verification results

Local median fetch: 0.975 s full, 0.021 s shallow; 10,556,560 versus 66,128 local object bytes. All 344 candidate tests passed. Live DEV fetch/worktree/push took 7.42/1.12/6.02 s; complete command 17.65 s. Live MAIN took 0.25/1.50/8.77 s; complete command 13.28 s. Earlier MAIN: 15.89 s.

## Deviations and limitations

Different runners and revisions prevent a controlled live comparison. MAIN may contain objects from promotion proof. The observed 16.4% MAIN reduction is not a controlled cold-fetch saving. Network bytes were not measured.

## Conclusion and acceptance

Accepted on DEV and MAIN via #551 and #552. History reduction and fetch-failure behavior were demonstrated; permanent publication retained sibling trees. Controlled live elapsed-time saving was not established.

## Remaining work

Evaluate selective environment retrieval in Change 0210. Measure fetch plus checkout because lazy retrieval can move work between stages.

## Evidence

Candidate [50145830710](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50145830710) (344 tests); DEV #551, ordinary [50146535964](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50146535964) (82 baseline, 166.60/189.53 s CAD/pipeline), independent [50146558230](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50146558230) (82 full, 421.58/437.51 s). MAIN #552, promotion [50237169405](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50237169405), permanent [50239260167](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50239260167) (82 baseline, 130.55/142.58 s). MAIN Pages [50239810143](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50239810143) / [50239928451](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50239928451) / [50239985517](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50239985517).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0209-build-writer-tip-checkout.md) preserves the complete historical evidence and chronology. No historical tests were rerun.

## Original acceptance contract

### Proposed contract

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
