# Change 0195 — Integrate independent Pages renderers and static publication

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; live delivery repaired by Change 0197 |
| Author | ChatGPT, at maintainer request |
| Decision | Each branch owns its renderer and each review owns its website |
| Issue | [#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514), [#465](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/465) |
| Base revision | `4fa8af3ccb93c8865d6fa3a8653ed77af1650351` |
| Dependencies | EXP Change 0194, PR #515, exact candidate 22e923b0; existing build and release contracts |

## Summary

Transfer the verified EXP publication core to DEV without merging EXP. Render a single website on its own source branch. Render TEST reviews from their own generated CAD files. Keep the existing live publisher until the replacement passes the integration checks.

## Problem

The MAIN renderer currently rebuilds every website and reinterprets candidate build configuration. This blocks MFT review #502 on a MAIN promotion, and new reviews displace unrelated reviews.

## Behaviour

| Current | Intended |
| --- | --- |
| One MAIN renderer for every environment | MAIN, DEV and EXP use their own renderer and durable CAD scope |
| TEST is one rolling scope | Each PR renders its own review, with downloads and status, at test/pr-N |
| Complete gh-pages replacement | The trusted publisher verifies a static package and changes only the authorized directory |

## Requirements and verification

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

## Out of scope

No new model or production release, CAD change, dependency pin change or bypass of existing verification. The first candidate is read-only. Same-origin HTML is not browser isolation; live TEST remains restricted to owner-authorized same-repository reviews.

## Rollout

1. Transfer only the accepted EXP publication files and their tests to a new DEV branch.
2. Implement the branch-local producer and exercise it against real durable output in PR CI.
3. Add self-contained TEST render and download handling, preserving failed and stale review semantics.
4. Qualify the trusted publisher against real GitHub metadata without writing.
5. Switch routing in a controlled promotion, stop the legacy writer and verify each environment and MFT TEST.

## Risks and rollback

Keep the legacy writer active until the new producer and trusted publisher pass their exact-head checks. At cutover, drain legacy jobs before enabling the new writer. Never force-push gh-pages. Restore the previous workflow only after stopping the new writer; retain review artifacts and source revisions. Review package size and GitHub Pages limits before enabling multiple full previews. A TEST index and cleanup run on publication and independently after closure, with periodic reconciliation to recover missed events. The publisher manages only its own review directories. Source-branch deletion is separate and must preserve unmerged work unless explicitly authorized.

## Open checks

- [x] DEV producer and module tests on exact source.
- [x] TEST producer with current, failed and stale output and local download links.
- [x] Live API and archive authorization in read-only mode; EXP producer accepted.
- [x] Controlled live cutover and publication (Change 0197).
- [x] Live TEST index and independent review cleanup (Change 0197).
- [ ] MFT visual review, tracked separately in #502.
- [x] One-time retirement of the superseded rolling TEST files; history retained.

## Maintainer clarification — 2026-12-16

The TEST root must list active published reviews by model or PR title. A PR number is an internal directory identifier, not a navigation requirement. Closing or merging a PR must remove its preview and index entry independently of source branch cleanup. The first implementation builds the index from trusted PR metadata and publisher receipts; wiring and live checks remain open.

## First DEV checkpoint

Candidate c91888ed passed regular CI 49734553106 and Pages 49734553235. The
TEST index and receipt-owned deletion are tested locally. Add the separate
permanent renderer that reads only its requested scope and keeps release
metadata. The DEV candidate workflow checks out only build/dev and uploads
a package without live publication. The old live publisher is unchanged.

## TEST lifecycle Git transaction

The publisher must update the index after a TEST package and independently
on PR closure and periodic reconciliation. The local Git transaction stages
index changes and only receipt-owned closed review removals. It checks all
other Git entries, rechecks current PR metadata, and retries competing pushes.
The real closure/schedule workflow remains disabled until cutover. The legacy
rolling TEST root is not automatically deleted during candidate testing.

## Independent TEST producer

Render only the selected public physical owners and their variants. This avoids copying an entire catalog into every PR. Candidate verification results remain independent of preview generation. For a failed build use the same review's previous artifact first, then the matching DEV variant, or show unavailable. Keep its actual built source and toolchain. Package only referenced CAD files under the review's own cad/ URL; no mutable build/test links. The candidate module validates its own build evidence; the trusted publisher does not interpret it. The permanent renderer remains unchanged. Exact Hugo and real TEST CI evidence remain to be demonstrated.

## Real TEST demonstration

Extend the existing read-only candidate workflow with a separate full Bolted
Flange CAD build and review render. The ordinary module CI still selects no
CAD owners. The demonstration uses the exact candidate source and records
its own run identity, local CAD files and static manifest. Its artifact name
cannot trigger the existing rolling TEST publication. No model file or
verification requirement changes. This demonstrates the producer before
attaching it to the normal requested TEST path.

## Trusted package receiver

The receiver resolves the exact GitHub run and artifact. It verifies the API
archive SHA-256 and size before extraction, bounds entry count and expanded
bytes, rejects links and path collisions, and verifies the static manifest.
Its dry-run route never writes Git. The explicit live route requires the
current MAIN checkout, rechecks authorization before the Git commit/push,
and refreshes the TEST index after review publication. It never checks out
or executes candidate source. The extraction limits are conservative pilot
limits (512 MiB total, 95 MiB per file); review real storage size before cutover.
No live workflow is enabled by this checkpoint.

## Production workflow candidate

Replace the full-tree Pages writer with a read-only lane renderer and a
single MAIN publisher. Ordinary builds continue to dispatch the legacy MAIN
workflow until pages-publish.yml is present on MAIN. After that marker appears,
each ordinary build dispatches its own source ref. TEST CI retains its exact
CAD output, then a separate read-only review job produces the static package,
including after failed verification. The existing TEST publication workflow
becomes a lifecycle notification only. It dispatches index reconciliation on
MAIN for closed, reopened, edited and updated reviews; scheduled reconciliation
recovers missed events, including token-driven merges. The actual live cutover
requires the legacy writer to be drained and EXP to have a compatible producer.
No workflow on this draft branch writes gh-pages.

## Exact normal TEST route and live API dry-run

The first real independent TEST demonstration passed at 0e6e6520 (run
49736077077): Bolted Flange full CAD verification passed, Hugo took 1.86 s,
and the producer uploaded 43 files (artifact 16970592241, 1,962,636 bytes).
Now select one existing model in the normal PR build request and exercise the
actual read-only CI review job. Rename the raw CAD artifact to cad-review-output
so the old MAIN rolling publisher ignores it during pre-cutover qualification.
This deliberately prevents the infrastructure PR from overwriting the existing
live TEST preview. The independent candidate workflow now waits for the exact
ordinary CI run and uses the real GitHub API and archive download to exercise
the new receiver in dry-run mode. It never writes to the website.

Normal PR CI 49737379987 produced exact TEST artifact 16970639579 (43 site files; 1,962,636 bytes). Receiver 49737379937 authenticated its actual GitHub run, attempt and archive without writing; all jobs passed. EXP #515 is merged at 2cfdc55d. Branch cleanup #518 is independently merged at 0fbd74db. Refresh from that DEV revision, make PR presentation verification consume only its requested scope, restrict the TEST-specific receiver pilot to this integration PR, and dispatch all three permanent renderers once on the first successful MAIN build after activation. Subsequent ordinary builds dispatch their own branch only. Existing gates and old route before activation remain.

## Live acceptance — 2026-12-16

DEV #516 merged at `c81644240c3c788fe502f53caae4b1282850fba8` and MAIN #513 at `0b23f39cfaa6167be7518147bd9864a76258e93e`. The first live TEST deployment succeeded. The permanent delivery and review closure defects were corrected in Changes 0197 (DEV and MAIN) and 0198 (EXP). See [0197](0197-pages-delivery-repair.md) for the exact acceptance evidence. The MFT geometry and its acceptance remain independent of this infrastructure change.

## Legacy TEST retirement — 2026-12-16

The independent review route replaced the old rolling site and durable TEST build. Diagnostic #524 confirmed that a failed verification publishes current geometry and that a failed build retains the previous geometry with its actual source. Both reviews were deployed, then the diagnostic was closed without merging. The trusted publisher removed only its 44 review files and updated the two index files. See [Change 0197](0197-pages-delivery-repair.md) for run evidence.

The maintainer requested continued work after the generated-data cleanup proposal. This was taken as authorization for a one-time generated-data retirement, not deletion of source branches. The replacement and both exact generated heads were verified before a non-force update. Each cleanup commit is a direct child of the old head; all historical files remain reachable from that parent.

| Generated branch | Old head | New head | Removed files | Removed bytes |
| --- | --- | --- | ---: | ---: |
| build | `586a57e37281c5a18d9413cd6aa432f4561246bd` | `988880a3fc232a24d92d48e291133b72d104077c` | 858 | 137,128,314 |
| gh-pages | `d5a6e8e096ad5284f053380ab0c2735310462858` | `6ef62e90127183357023c848c0750c5a04eae157` | 315 | 14,601,507 |

The recursive comparison found zero added files and zero changed retained blobs or modes in either branch. The current website TEST tree contains only `index.html`, `reviews.json` and `pr-502/`; the latter retains tree `768ddc39c13952f0708cd9391fcd63af83618fff`. The generated build tree contains only main, dev and exp. The exact Pages deployment [49758063756](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49758063756) succeeded. Old rolling links no longer resolve; use `/test/` to navigate current reviews. This removes bytes from current trees, not from Git history. Do not force-push or add legacy deletion to normal review cleanup. Restore only the affected historical paths in a new commit if needed.
