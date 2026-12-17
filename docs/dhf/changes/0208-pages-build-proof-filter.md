# Change 0208 — Retrieve build ancestry and the exact plan without unrelated CAD blobs

| Field | Value |
| --- | --- |
| Status | Implemented; candidate verification open |
| Author | ChatGPT, at maintainer request |
| Decision | Blob-filter only the build history in trusted Pages publication |
| Issue | [#547](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/547) |
| Base revision | `411fc82994ad3b4c6b4bafa6f93e49465bec385b` |
| Dependencies | Changes 0195, 0205, 0207 |

## Problem and measured evidence

The MAIN static writer in run 50124247724 took 39.91 s from command environment to successful publication. The first build fetch alone took 25.08 s. The gh-pages tip fetch took 0.94 s; the renderer history fetch took 1.12 s. Fetching build ancestry currently transfers unrelated CAD bodies, exports and historical preview objects, although the proof needs only commit ancestry, tree identity and the exact build plan.

## Proposed contract

Keep the existing shared fetch helper, with an explicit optional blob filter. Use the filter only for the build history; do not make that branch shallow. Explicitly disable filtering for Pages and renderer retrieval, because Git remembers the partial-clone filter on the remote. Preserve exact SHA and ref checks, the ancestor relation, the scope tree identity comparison and SHA-256 verification of the actual plan. Fetch a missing plan blob on demand through Git's promisor remote; a failed fetch or invalid proof must stop publication. Servers that ignore filtering retain the complete-history transfer; log the Git warning rather than reporting a guaranteed filtered transfer.

| Requirement | Verification |
| --- | --- |
| R1: retain build history and tree proof, omit unrelated CAD blobs on a supporting remote | Real filter-enabled bare Git remote; check missing object IDs with rev-list without triggering lazy retrieval. |
| R2: retrieve and hash the exact plan; reject changed scope or non-ancestor | Existing stale build tests and real filtered ancestor and plan fixtures, including incorrect digest. |
| R3: current Pages contents remain materialized; ordinary fast-forward push and competing updates remain safe | Existing static writer/lifecycle tests, plus a competing Pages push with a filtered build remote. |
| R4: filter not inherited by later unfiltered fetches | Assert new Pages sibling content is available after a competing remote update; retain exact current Pages tree. |
| R5: log requested mode, revision and timing; distinguish unsupported filter | Run real Git fixture with filter disabled; full fallback must remain correct. Measure live MAIN after acceptance. |

## Boundaries

No model or toolchain change, new public release, separate publication path,
source branch reset, or reduction in proof. Candidate workflow remains read-only.
No performance target is promised until measured. Change 0207 remains accepted
and its lifecycle-only live measurement is tracked separately.

## Preliminary feasibility

A local Git 2.47.3 experiment against a filter-enabled file:// bare remote
successfully used --filter=blob:none with unchanged ancestry checks. Both the
unrelated 1 MiB CAD blob and plan blob were initially missing. Reading the
specific plan fetched that blob; the CAD blob stayed absent before and after
an ordinary fast-forward Pages push from the mixed shallow/partial repository.
This is a local feasibility result, not live performance evidence.

## Open checks

- [ ] All Pages tests and read-only candidate render.
- [ ] Permanent DEV and MAIN acceptance.
- [ ] Actual build proof fetch timing, plan retrieval and publication receipt.

## Implementation checkpoint

The existing fetch helper requests blob:none only for the build ancestry and explicit no-filter for other fetches. No depth is applied to source or build proof. The exact plan read is timed separately after its hash is verified. Added four real-Git checks: unrelated CAD object remains missing before/after push, unfiltered current Pages objects after a filtered fetch, unsupported filter full-transfer fallback, and refusal of a wrong plan digest. Existing concurrency, ordering, source and scope movement tests now run against a filter-enabled remote.
