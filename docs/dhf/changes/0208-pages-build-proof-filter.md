# Change 0208 — Retrieve build ancestry and the exact plan without unrelated CAD blobs

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; live measurement complete |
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

- [x] All Pages tests and read-only candidate render.
- [x] Permanent DEV and MAIN acceptance.
- [x] Actual build proof fetch timing, plan retrieval and publication receipt.

## Implementation checkpoint

The existing fetch helper requests blob:none only for the build ancestry and explicit no-filter for other fetches. No depth is applied to source or build proof. The exact plan read is timed separately after its hash is verified. Added four real-Git checks: unrelated CAD object remains missing before/after push, unfiltered current Pages objects after a filtered fetch, unsupported filter full-transfer fallback, and refusal of a wrong plan digest. Existing concurrency, ordering, source and scope movement tests now run against a filter-enabled remote.

## Permanent acceptance

PR #548 integrated on DEV at `817d6e96973021e77a83c81b9f8e920e36db098a`.
The candidate, ordinary DEV and independent DEV gates passed 137 Pages tests.
Both read-only candidate renderers and permanent DEV renderer passed.
PR #549 integrated on MAIN at `72e7d8c4af9ca222c492cb8e565237c7a85ae764`
after run 50126480929 passed 738 software tests and 82 full CAD variants
(361.11 s CAD, 374.82 s pipeline). Ordinary MAIN run 50144664929
passed 82 variants (183.64 s CAD, 199.81 s pipeline).

| Trusted MAIN writer measurement | Change 0207 (50124247724) | Change 0208 (50145911446) |
| --- | ---: | ---: |
| Initial Pages tip fetch | 0.94 s | 0.77 s |
| Initial renderer history fetch | 1.12 s | 1.39 s |
| Initial build history fetch | 25.08 s | 0.65 s |
| First exact plan read | not separately timed | 0.29 s |
| Build-history recheck | 0.19 s | 0.24 s |
| Plan recheck | not separately timed | 0.00 s |
| Entire trusted publication command (approximate) | 39.91 s | 16.20 s |

The first build history retrieval plus plan read is now 0.94 s.
The complete publication command is approximately 59% shorter in the
two observed runs. This is a comparison of live samples with different
generated revisions/runners, not a paired benchmark or a guarantee.
The live log reports blob:none requested and no unsupported-filter warning.

The published receipt identifies MAIN renderer/source
`72e7d8c4af9ca222c492cb8e565237c7a85ae764`, build
`5bfcbb23655590a7876a02f28ba26f01c24ad72f` and producer run 50145733977.
The build commit preserves all sibling trees. The website commit
`9b0b50cb5be2fbf42f2556ff526d16b155bdbfb7` preserves dev, exp, test,
.nojekyll and CNAME byte-identically.

A controlled local file:// benchmark with seven independent 4 MiB CAD
blobs measured median full 3.696 s / 29,371,287 object-store bytes and
filtered 0.055 s / 4,983 bytes, including ancestry, tree and plan proof.
Stored objects are not transferred bytes. All original trust checks and
normal push behavior remain. No CAD model, toolchain or release changed.
