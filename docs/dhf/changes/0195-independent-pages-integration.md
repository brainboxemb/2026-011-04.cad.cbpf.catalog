# Change 0195 — Integrate independent Pages renderers and static publication

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; live delivery repaired by Change 0197 |
| Author | ChatGPT, at maintainer request |
| Decision | Each branch owns its renderer and each review owns its website |
| Issue | [#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514), [#465](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/465) |
| Base revision | `4fa8af3ccb93c8865d6fa3a8653ed77af1650351` |
| Dependencies | EXP Change 0194, PR #515, exact candidate 22e923b0; existing build and release contracts |

## Objective

Let MAIN, DEV and EXP render their own websites. Give each TEST pull request a separate preview, with its own downloads and verification status. Remove the dependency on a MAIN promotion for a DEV model review.

## Previous situation and problem

MAIN rendered all environments and interpreted the candidate's build configuration. TEST had one rolling directory, so a new review could displace another. The old writer replaced the full website tree. This blocked timely review of the MFT assembly in #502.

## Implemented changes

The DEV integration transferred the accepted static publication core from EXP without merging the EXP branch. Each permanent renderer reads its own durable CAD scope. A TEST renderer uses the pull request's own code and packages only the selected public models, including their referenced CAD files.

A single trusted MAIN publisher checks the exact run, archive digest, manifest, source and authorized destination before writing. It does not execute candidate code. The TEST index displays review titles and links to source and CI. Closure reconciliation removes only the directory belonging to a verified closed review. Source-branch deletion is independent.

Failed verification can display current generated geometry. Failed generation can display earlier geometry with its actual source, or report that none is available. The publisher preserves unrelated Git paths and never force-pushes.

## Verification method

Compare the transferred modules with the accepted EXP implementation. Exercise archive refusal, authorization, scope isolation and closure using local Git and API fixtures. Run real read-only producers and the receiver before activating writes. After cutover, inspect each deployed environment and compare unrelated Git blobs. Keep the existing CAD and promotion gates.

## Verification results

| Check | Recorded result |
| --- | --- |
| First Bolted Flange full CAD and TEST demonstration | Passed; Hugo render 1.86 s, 43 files, 1,962,636 bytes. |
| Normal PR review producer and receiver dry run | Both passed; same package size and file count. No live write by the dry run. |
| First live TEST publication | Successful; MFT and diagnostic reviews coexisted. |
| Permanent publication and closure | Initial cutover failed to deliver these automatically. Change 0197 repaired and demonstrated both. |
| Retire old rolling TEST output | Removed 858 files (137,128,314 bytes) from the current build tree and 315 files (14,601,507 bytes) from the current website tree. No retained blob or mode changed. |

The old TEST directories were removed only after the replacement worked. Their Git history remains reachable. The MFT review directory was preserved.

## Deviations and limitations

The first promotion did not complete the entire delivery objective: permanent renderers completed without downstream publication, and diagnostic closure failed to start cleanup. The repair belongs to Change 0197 and the EXP counterpart 0198. No controlled end-to-end before/after timing was recorded here. The package size and Hugo time describe one Bolted Flange review, not a full catalog. Same-origin HTML is not browser isolation. The legacy rolling URLs no longer resolve.

## Conclusion and acceptance

The independent renderer architecture was integrated on DEV and MAIN on 16 December 2026. Full live delivery and review retirement were demonstrated only after Change 0197. The result is independent publication by scope, not a demonstrated overall speedup. No CAD geometry, toolchain or production release was changed.

## Remaining work

Keep scope isolation and exact publication authorization in regression tests. MFT visual acceptance remains a separate decision in #502. Measure end-to-end performance independently; do not treat the small pilot render as a catalog benchmark.

## Evidence

- DEV [#516](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/516), merge `c81644240c3c788fe502f53caae4b1282850fba8`; MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513), merge `0b23f39cfaa6167be7518147bd9864a76258e93e`.
- Candidate [49736077077](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49736077077), source `0e6e6520`, artifact 16970592241. Normal review [49737379987](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49737379987), artifact 16970639579; receiver [49737379937](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49737379937).
- [Change 0197](0197-pages-delivery-repair.md) records the live correction and isolation evidence.
- Legacy retirement: build `586a57e37281c5a18d9413cd6aa432f4561246bd` to `988880a3fc232a24d92d48e291133b72d104077c`; website `d5a6e8e096ad5284f053380ab0c2735310462858` to `6ef62e90127183357023c848c0750c5a04eae157`. Deployment [49758063756](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49758063756) succeeded. MFT subtree `768ddc39c13952f0708cd9391fcd63af83618fff` retained.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a2dfc480677b2be16afe1ef1c38e9cd2f3ca0a15/docs/dhf/changes/0195-independent-pages-integration.md) preserves the complete historical evidence and chronology. Selected PR and run metadata were checked during this retrospective; detailed historical measurements and tree comparisons are retained from the original records. No historical tests were rerun.

## Original acceptance contract

The following requirements, test expectations and rollout controls are preserved from the original proposal. They describe the original contract, not outstanding work.

### Requirements and verification

| ID | Requirement | Verification and pass condition |
| --- | --- | --- |
| R1 | Transfer the proven static package, Git publisher and authorization modules unchanged unless adaptation is needed. | Compare file hashes with EXP; all 23 retained tests pass. |
| R2 | A permanent renderer must consume only its own durable CAD scope and keep release links. | Render one real DEV scope in read-only CI; record separate source, renderer and generated commit; no sibling reads required for assembly. |
| R3 | TEST must render from the exact PR CAD output using its own code, without requiring the stable build schema. | Test candidate overlay against DEV baseline, current/stale/unavailable states, local CAD links and exact run evidence. Demonstrate MFT output in a subsequent exact-head review. |
| R4 | The publisher must derive the route from the authorized GitHub run and artifact, never execute a renderer, and preserve sibling Git blobs. | Local Git and API fixtures, then read-only live API check followed by controlled live publication. |
| R5 | The old full-tree writer and the new scope writer must not run together. | Inspect workflow routes and pending jobs before cutover; verify unchanged sibling paths after each publication. |
| R6 | Preserve permanent CAD, release and merge gates. | Module tests and ordinary independent DEV/MAIN qualification; no model geometry or pin changes. |
| R7 | TEST must list reviews by their title, not require a known PR number. | Generate the index from trusted PR metadata; show source, CI link and stale status; escape titles. |
| R8 | Remove the published preview when its PR closes, including unmerged closure. | Simulate closure and deleted branch; only the receipt-owned review disappears. Incomplete API results must not remove data. |

### Out of scope

No new model or production release, CAD change, dependency pin change or bypass of existing verification. The first candidate is read-only. Same-origin HTML is not browser isolation; live TEST remains restricted to owner-authorized same-repository reviews.

### Rollout

1. Transfer only the accepted EXP publication files and their tests to a new DEV branch.
2. Implement the branch-local producer and exercise it against real durable output in PR CI.
3. Add self-contained TEST render and download handling, preserving failed and stale review semantics.
4. Qualify the trusted publisher against real GitHub metadata without writing.
5. Switch routing in a controlled promotion, stop the legacy writer and verify each environment and MFT TEST.

### Risks and rollback

Keep the legacy writer active until the new producer and trusted publisher pass their exact-head checks. At cutover, drain legacy jobs before enabling the new writer. Never force-push gh-pages. Restore the previous workflow only after stopping the new writer; retain review artifacts and source revisions. Review package size and GitHub Pages limits before enabling multiple full previews. A TEST index and cleanup run on publication and independently after closure, with periodic reconciliation to recover missed events. The publisher manages only its own review directories. Source-branch deletion is separate and must preserve unmerged work unless explicitly authorized.
