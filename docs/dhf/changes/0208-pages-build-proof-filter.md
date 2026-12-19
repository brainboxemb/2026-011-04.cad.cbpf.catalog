# Change 0208 — Retrieve build ancestry and the exact plan without unrelated CAD blobs

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; live measurement complete |
| Author | ChatGPT, at maintainer request |
| Decision | Blob-filter only the build history in trusted Pages publication |
| Issue | [#547](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/547) |
| Base revision | `411fc82994ad3b4c6b4bafa6f93e49465bec385b` |
| Dependencies | Changes 0195, 0205, 0207 |

## Objective

Reduce trusted Pages publication time by retrieving build ancestry and the exact plan without unrelated CAD files.

## Previous situation and problem

After Change 0207 the trusted MAIN writer spent 25.08 s on its first build-history fetch. The proof needs ancestry, scope tree identity and the exact build plan, not unrelated exports and old images.

## Implemented changes

The existing Git helper requests blob:none only for build history. Source and Pages fetches explicitly disable filtering. The required plan blob is retrieved on demand and its digest verified. Exact ancestry, scope, source and normal push checks remain. Unsupported filtering falls back to full retrieval with a warning.

## Verification method

Use real Git remotes containing unrelated CAD blobs and a missing plan blob. Check selective retrieval and later unfiltered fetches; test invalid digests, unsupported filters, changed scope and competing pushes. Observe actual MAIN publication and compare sibling trees.

## Verification results

| Measurement | Before | After |
| --- | ---: | ---: |
| Initial build-history fetch | 25.08 s | 0.65 s |
| First exact plan read | Not separately timed | 0.29 s |
| Complete trusted publication command | 39.91 s | 16.20 s |

Observed command reduction: 59.4%. Initial build retrieval plus plan read took 0.94 s. A controlled local fixture measured median retrieval of 3.696 s full and 0.055 s filtered, with 29,371,287 versus 4,983 local object-store bytes.

## Deviations and limitations

Production runs used different revisions and runners. The local fixture isolates retrieval, not GitHub network performance. Local object bytes are not measured network bytes. Live filtering was requested and no unsupported-filter warning appeared; actual transfer bytes were not measured.

## Conclusion and acceptance

Accepted on DEV and MAIN via #548 and #549. Exact proof and publication safeguards passed. Selective retrieval is demonstrated, but the observed live reduction does not prove a controlled whole-workflow speedup.

## Remaining work

Retain the filtered proof retrieval and measure publication as part of the end-to-end path. Do not weaken ancestry, scope or plan verification.

## Evidence

DEV #548: 137 Pages tests; revision `817d6e96973021e77a83c81b9f8e920e36db098a`. MAIN #549: [50126480929](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50126480929) (738 tests, 82 full cases); ordinary MAIN [50144664929](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50144664929). Before/after writer [50124247724](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50124247724) / [50145911446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50145911446). MAIN source `72e7d8c4af9ca222c492cb8e565237c7a85ae764`; build `5bfcbb23655590a7876a02f28ba26f01c24ad72f`; website `9b0b50cb5be2fbf42f2556ff526d16b155bdbfb7`.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0208-pages-build-proof-filter.md) preserves the complete historical evidence and chronology. No historical tests were rerun.

## Original acceptance contract

### Proposed contract

Keep the existing shared fetch helper, with an explicit optional blob filter. Use the filter only for the build history; do not make that branch shallow. Explicitly disable filtering for Pages and renderer retrieval, because Git remembers the partial-clone filter on the remote. Preserve exact SHA and ref checks, the ancestor relation, the scope tree identity comparison and SHA-256 verification of the actual plan. Fetch a missing plan blob on demand through Git's promisor remote; a failed fetch or invalid proof must stop publication. Servers that ignore filtering retain the complete-history transfer; log the Git warning rather than reporting a guaranteed filtered transfer.

| Requirement | Verification |
| --- | --- |
| R1: retain build history and tree proof, omit unrelated CAD blobs on a supporting remote | Real filter-enabled bare Git remote; check missing object IDs with rev-list without triggering lazy retrieval. |
| R2: retrieve and hash the exact plan; reject changed scope or non-ancestor | Existing stale build tests and real filtered ancestor and plan fixtures, including incorrect digest. |
| R3: current Pages contents remain materialized; ordinary fast-forward push and competing updates remain safe | Existing static writer/lifecycle tests, plus a competing Pages push with a filtered build remote. |
| R4: filter not inherited by later unfiltered fetches | Assert new Pages sibling content is available after a competing remote update; retain exact current Pages tree. |
| R5: log requested mode, revision and timing; distinguish unsupported filter | Run real Git fixture with filter disabled; full fallback must remain correct. Measure live MAIN after acceptance. |


### Boundaries

No model or toolchain change, new public release, separate publication path,
source branch reset, or reduction in proof. Candidate workflow remains read-only.
No performance target is promised until measured. Change 0207 remains accepted
and its lifecycle-only live measurement is tracked separately.
