# Documentation consolidation — Changes 0228 and 0229

## Objective

Give engineers and agents a current, understandable documentation set with clear ownership. Keep historical evidence accessible without treating it as present-day instructions.

## Previous situation and problem

The repository contained eleven direct entries under docs, multiple redirect-only files, lengthy agent guidance, duplicated procedures and obsolete rollout instructions. Several model documents still described superseded designs or pointed to moved sources. This made it difficult to identify the controlling requirement.

## Implemented changes

Only DHF and Notes remain directly below docs. DHF owns current technical guidance, numbered changes and historical evidence. Notes owns open work. AGENTS.md is an instruction file; the two mandatory skills own task-specific procedures. Current product requirements and reference provenance remain with each model. Removed 13 central and 19 model-local redirect files. Moved historical investigations, corrected MFT and HUB75 documentation and consolidated the change index. No new milestone was assigned.

| Measure | Before | Accepted DEV |
| --- | ---: | ---: |
| Direct docs entries | 11 | 2 |
| Markdown files | 467 | 437 |
| AGENTS.md lines | 548 | about 120 |
| Open plan lines | 204 | 47 |
| Current model Markdown files checked for local links | Not measured | 96 |
| Non-Markdown model files | 593 | 593, all identical Git blobs |

The reduction is not an objective in itself. Existing engineering requirements, independent references and history were retained. The original process-reuse study retains blob `0ab10359544d534a8a086f54ba653001e7a2c6ed`.

## Verification method

Check the actual Git tree for ownership, the numbered change index, local file references in current guides and models, and retired-path references in all tracked Markdown. Compare every non-Markdown model path and blob against the pre-cleanup tree. Run the existing independent software and CAD acceptance gates without relaxing selection or tolerances. The exact publication receipts bind the rendered site to the accepted source and generated build.

## Results

| Gate | Software tests reported | CAD cases | CAD build and verification (s) | Pipeline (s) | Workflow (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| [0228 final candidate](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513837443) | 380 | Not selected | — | — | 66 |
| [0228 ordinary DEV](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514061091) | 789 | 84/84 | 145.78 | 161.37 | 244 |
| [0228 independent full DEV](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514098341) | 789 | 84/84 | 305.79 | 316.16 | 383 |
| [0228 MAIN candidate](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514838307) | 789 | 84/84 | 115.89 | 130.04 | 197 |
| [0228 permanent MAIN](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515271625) | 789 | 84/84 | 185.69 | 197.88 | 321 |
| [0229 final candidate](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515354454) | 237 | Not selected | — | — | 36 |
| [0229 ordinary DEV](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515525464) | 791 | 84/84 | 127.36 | 140.39 | 231 |
| [0229 independent full DEV](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515545310) | 791 | 84/84 | 349.66 | 365.54 | 436 |
| [0229 MAIN candidate](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50516467385) | 791 | 84/84 | 209.03 | 222.49 | 317 |
| [0229 permanent MAIN](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50517147228) | 791 | 84/84 | 184.42 | 198.52 | 323 |

Ordinary DEV CAD elapsed decreased by 12.6%; full DEV increased by 14.3% on separate shared runners. Seven scheduling hints remained missing, and worker 3 was the critical full worker in 0229. These observations are not evidence of a causal performance change. No performance optimization was part of this delivery. Both MAIN promotion candidates reused the original independent DEV evidence, not a new independent full run. The permanent checks selected the full inventory because the shared CI module changed.

## Deviations and limitations

- 0228's initial retired-path scan found 34 obsolete links in 22 files. A partial fix still failed; a superseded candidate was cancelled. The final candidate passed.
- 0229's first model link check failed on five links, and a second run caught the remaining Sheet Metal Bracket link. All were corrected before integration.
- One publication request (50515249718) was rejected because MAIN advanced while the trusted writer was running. A subsequent exact publication succeeded. This failed request is retained in the evidence.
- All current model Markdown paths were checked for local file existence. External URLs, heading anchors and every historical prose statement were not independently validated. This is not a physical fit or manufacture approval.
- Active labor time is unknown. Workflow wall times and parallel operations overlap; do not sum them.

## Conclusion and acceptance

Both changes are accepted on MAIN and published. Change 0229 passed ordinary and independent full DEV verification, the MAIN promotion candidate and the permanent MAIN build. The MAIN site was rendered and published from the exact accepted source; the retained receipt confirms the source, renderer and generated build. No CAD acceptance requirement was changed.

## Remaining work

No remaining delivery work for Changes 0228 and 0229. Continue the existing engineering backlog separately. No additional documentation architecture or cleanup milestone is required.

## Evidence

- [Change 0228](../../changes/0228-documentation-ownership.md), [DEV PR #617](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/617), [MAIN PR #618](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/618).
- [Change 0229](../../changes/0229-model-documentation-cleanup.md), [DEV PR #619](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/619), [MAIN PR #620](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/620).
- Pre-cleanup source: `2ca360f851de7b5ed39226dc66d00d81ae472ac2`; 0228 DEV: `cb81c1e8c97f588560c657d264c3910e989c7af5`; 0228 MAIN: `df2b3f8cb97b5360ea2f45b3a94c0701b07d8849`; 0229 DEV: `941d81bda8695070c358f1f436c1fe7e2b131783`.
- [Verified MAIN receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a1b7eda6eb96d3b33fffff27547ebffe95fdbd34/publication-receipt.json), [verified DEV receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a1b7eda6eb96d3b33fffff27547ebffe95fdbd34/dev/publication-receipt.json), [deployment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50516065149).
- Change 0229 MAIN: source `1aa19f04a4dc91f467ee91661abfe588ce02e55c`; [permanent CI](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50517147228), [renderer](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50517697235), [trusted publisher](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50517779943), [exact publication receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c74e61cf6de4fd67c0be743f5f5a4511e7a1780a/publication-receipt.json). The receipt identifies MAIN source and renderer as the accepted source, build `0fe93fc856fd00de831961ccf7de1bd4b642a245`, and renderer run 50517697235.
- Detailed original per-job and step tables: [0228 DEV](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/617#issuecomment-7871185437), [0228 MAIN](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/618#issuecomment-7871379438), [0229 candidate](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/619#issuecomment-7871222225), [0229 permanent DEV](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/619#issuecomment-7871361441).

The detailed timing tables are retained in the linked PR reviews, not repeated in current technical manuals. The original CI summaries retain model-level timings, counters and exact nested operation measurements; unavailable instrumentation is not estimated.

## Detailed execution evidence

The tables below retain the original measured job and step intervals from the PR reviews. They are separate from the engineering conclusions. Skipped steps did no work, and parallel durations are not additive.

<details>
<summary>Change 0228 — candidate workflow and documentation acceptance</summary>

### [Pages 50513261302](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513261302) — success; 37 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 31 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Test release navigation with Hugo | Check candidate contract | 1 | success |
| ↳ Test model license presentation with Hugo | Check candidate contract | 0 | success |
| ↳ Resolve Pages verification route | Resolve source and scope | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 14 | success |
| ↳ Verify matching durable scope | Check candidate contract | 6 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out pull request renderer | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages-render** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | — | skipped |

### [CI 617/merge 50513261354](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513261354) — success; 52 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 44 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 2 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 34 | success |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check candidate contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 0 | success |
| ↳ Detect rolling test output | Resolve source and scope | 0 | success |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | 1 | success |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [TEST review lifecycle 50513485260](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513485260) — success; 11 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **notify** | Job elapsed | 2 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Signal review lifecycle change | Workflow control | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Pages 50513485368](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513485368) — success; 38 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 32 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 2 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 0 | success |
| ↳ Test release navigation with Hugo | Check candidate contract | 4 | success |
| ↳ Test model license presentation with Hugo | Check candidate contract | 0 | success |
| ↳ Resolve Pages verification route | Resolve source and scope | 1 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 13 | success |
| ↳ Verify matching durable scope | Check candidate contract | 6 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 1 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out pull request renderer | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages-render** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | — | skipped |

### [CI 617/merge 50513485279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513485279) — failure; 41 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 23 | failure |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 1 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 3 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 11 | failure |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check candidate contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 0 | success |
| ↳ Detect rolling test output | Resolve source and scope | 0 | success |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | — | skipped |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [TEST review lifecycle 50513716964](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513716964) — success; 11 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **notify** | Job elapsed | 4 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Signal review lifecycle change | Workflow control | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Pages 50513716949](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513716949) — success; 39 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 31 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Test release navigation with Hugo | Check candidate contract | 1 | success |
| ↳ Test model license presentation with Hugo | Check candidate contract | 0 | success |
| ↳ Resolve Pages verification route | Resolve source and scope | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 14 | success |
| ↳ Verify matching durable scope | Check candidate contract | 7 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out pull request renderer | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages-render** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | — | skipped |

### [CI 617/merge 50513717102](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513717102) — failure; 40 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 33 | failure |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 1 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 24 | failure |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check candidate contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 0 | success |
| ↳ Detect rolling test output | Resolve source and scope | 0 | success |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | — | skipped |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [TEST review lifecycle 50513790134](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513790134) — success; 9 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **notify** | Job elapsed | 4 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Signal review lifecycle change | Workflow control | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Pages 50513790174](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513790174) — cancelled; 33 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 26 | cancelled |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Test release navigation with Hugo | Check candidate contract | 0 | success |
| ↳ Test model license presentation with Hugo | Check candidate contract | 1 | success |
| ↳ Resolve Pages verification route | Resolve source and scope | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 14 | success |
| ↳ Verify matching durable scope | Check candidate contract | 4 | cancelled |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 1 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | — | skipped |
| ↳ Post Check out pull request renderer | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages-render** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | — | skipped |

### [CI 617/merge 50513790149](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513790149) — cancelled; 44 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 32 | cancelled |
| ↳ Set up job | Prepare runner/runtime | 2 | success |
| ↳ Check out source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 2 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 3 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 20 | cancelled |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check candidate contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 0 | success |
| ↳ Detect rolling test output | Resolve source and scope | — | skipped |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | — | skipped |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [TEST review lifecycle 50513837337](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513837337) — success; 10 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **notify** | Job elapsed | 3 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Signal review lifecycle change | Workflow control | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [CI 617/merge 50513837443](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513837443) — success; 66 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 42 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 1 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 3 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 32 | success |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check candidate contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 0 | success |
| ↳ Detect rolling test output | Resolve source and scope | 0 | success |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out source | Retrieve exact revision | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [Pages 50513837344](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513837344) — success; 35 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 24 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 0 | success |
| ↳ Test release navigation with Hugo | Check candidate contract | 1 | success |
| ↳ Test model license presentation with Hugo | Check candidate contract | 0 | success |
| ↳ Resolve Pages verification route | Resolve source and scope | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 14 | success |
| ↳ Verify matching durable scope | Check candidate contract | 3 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out pull request renderer | Retrieve exact revision | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **Request trusted publication** | Job elapsed | — | skipped |
| **pages-render** | Job elapsed | — | skipped |

</details>

<details>
<summary>Change 0228 — permanent DEV acceptance</summary>

### [Merge policy 50514037845](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514037845) — success; 19 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **merge** | Job elapsed | 12 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out policy source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Execute repository merge policy | Apply authorized source integration | 7 | success |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out policy source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Branch cleanup 50514062849](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514062849) — success; 22 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **sweep** | Job elapsed | 13 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Run actions/checkout@v7 | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 2 | success |
| ↳ Reconcile or archive inactive branches | Inspect lifecycle or exact refs | 5 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Post Run actions/checkout@v7 | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **post_merge** | Job elapsed | — | skipped |
| **audit** | Job elapsed | — | skipped |

### [CI dev 50514061091](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514061091) — success; 244 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **schedule-qualification** | Job elapsed | 7 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Require exact scheduled revision | Workflow control | 1 | success |
| ↳ Dispatch independent impacted catalog regression | Request separate downstream workflow | 3 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | 235 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 1 | success |
| ↳ Require exact permanent source | Resolve source and scope | 1 | success |
| ↳ Run selected project items | Execute selected software/CAD checks | 200 | success |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | 2 | success |
| ↳ Retain stable publication verification decision | Transport or retain evidence | — | skipped |
| ↳ Publish build scope | Generate or publish output | 22 | success |
| ↳ Dispatch Pages | Request separate downstream workflow | 3 | success |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [Catalog qualification cb81c1e8c97f588560c657d264c3910e989c7af5 50514098341](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514098341) — success; 383 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **catalog-qualification** | Job elapsed | 368 | success |
| ↳ Set up job | Prepare runner/runtime | 2 | success |
| ↳ Validate requested revision | Workflow control | 0 | success |
| ↳ Check out qualified source | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 1 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 3 | success |
| ↳ Require exact qualified DEV source | Resolve source and scope | 1 | success |
| ↳ Qualify selected active catalog owners | Workflow control | 347 | success |
| ↳ Retain complete independent qualification for promotion | Execute selected software/CAD checks | 3 | success |
| ↳ Summarize qualification scope | Execute selected software/CAD checks | 0 | success |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Retain immutable qualification evidence | Execute selected software/CAD checks | 4 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out qualified source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [Pages 50514468337](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514468337) — success; 47 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **pages-render** | Job elapsed | 31 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out exact lane renderer | Retrieve exact revision | 1 | success |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 15 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render independent static scope | Generate or publish output | 5 | success |
| ↳ Upload static Pages package | Transport or retain evidence | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 1 | success |
| ↳ Post Check out exact lane renderer | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | 3 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Send exact completed-run request to MAIN | Finalize runner | 2 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Pages publication 50514560217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514560217) — success; 36 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **publish** | Job elapsed | 26 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Configure Git for the trusted writer | Workflow control | 1 | success |
| ↳ Validate and publish authorized static scope | Generate or publish output | 20 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out exact trusted publisher | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **reconcile** | Job elapsed | — | skipped |

</details>

<details>
<summary>Change 0228 — MAIN acceptance</summary>

### [CI 618/merge 50514838307](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514838307) — success; 197 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **ci** | Job elapsed | 190 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Check out source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 1 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | 1 | success |
| ↳ Run selected project items | Execute selected software/CAD checks | 176 | success |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | 1 | success |
| ↳ Summarize CAD verification and performance | Check required contract | 1 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | 2 | success |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 3 | success |
| ↳ Detect rolling test output | Resolve source and scope | — | skipped |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [Pages 50514838252](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514838252) — success; 54 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **pages** | Job elapsed | 32 | success |
| ↳ Set up job | Prepare runner/runtime | 2 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 6 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 0 | success |
| ↳ Test release navigation with Hugo | Check required contract | 2 | success |
| ↳ Test model license presentation with Hugo | Check required contract | 0 | success |
| ↳ Resolve Pages verification route | Resolve source and scope | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 13 | success |
| ↳ Verify matching durable scope | Check required contract | 5 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out pull request renderer | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages-render** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | — | skipped |

### [Merge policy 50515244794](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515244794) — success; 17 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **merge** | Job elapsed | 11 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out policy source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Execute repository merge policy | Apply authorized source integration | 6 | success |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out policy source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Branch cleanup 50515273447](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515273447) — success; 15 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **sweep** | Job elapsed | 8 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Run actions/checkout@v7 | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Reconcile or archive inactive branches | Inspect lifecycle or exact refs | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Post Run actions/checkout@v7 | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **audit** | Job elapsed | — | skipped |
| **post_merge** | Job elapsed | — | skipped |

### [CI main 50515271625](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515271625) — success; 321 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **build** | Job elapsed | 312 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 2 | success |
| ↳ Require exact permanent source | Resolve source and scope | 1 | success |
| ↳ Run selected project items | Execute selected software/CAD checks | 283 | success |
| ↳ Summarize CAD verification and performance | Check required contract | 1 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | 2 | success |
| ↳ Retain stable publication verification decision | Transport or retain evidence | 1 | success |
| ↳ Publish build scope | Generate or publish output | 14 | success |
| ↳ Dispatch Pages | Request separate downstream workflow | 2 | success |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |

### [Pages 50515838038](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515838038) — success; 48 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **pages-render** | Job elapsed | 30 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out exact lane renderer | Retrieve exact revision | 1 | success |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 15 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 0 | success |
| ↳ Render independent static scope | Generate or publish output | 6 | success |
| ↳ Upload static Pages package | Transport or retain evidence | 1 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 0 | success |
| ↳ Post Check out exact lane renderer | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | 3 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Send exact completed-run request to MAIN | Finalize runner | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Pages publication 50515915574](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515915574) — success; 25 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **publish** | Job elapsed | 17 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Check out exact trusted publisher | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Configure Git for the trusted writer | Workflow control | 0 | success |
| ↳ Validate and publish authorized static scope | Generate or publish output | 12 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out exact trusted publisher | Retrieve exact revision | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **reconcile** | Job elapsed | — | skipped |

### [Pages publication 50515249718](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515249718) — failure; 12 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **publish** | Job elapsed | 5 | failure |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Configure Git for the trusted writer | Workflow control | 0 | success |
| ↳ Validate and publish authorized static scope | Generate or publish output | 0 | failure |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | — | skipped |
| ↳ Post Check out exact trusted publisher | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **reconcile** | Job elapsed | — | skipped |

</details>

<details>
<summary>Change 0229 — candidate evidence</summary>

### [CI 619/merge 50515035766](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515035766) — failure; 36 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **ci** | Job elapsed | 29 | failure |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Check out source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 1 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 22 | failure |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 1 | success |
| ↳ Detect rolling test output | Resolve source and scope | 0 | success |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | — | skipped |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [CI 619/merge 50515194365](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515194365) — failure; 29 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **ci** | Job elapsed | 22 | failure |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 1 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 16 | failure |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 0 | success |
| ↳ Detect rolling test output | Resolve source and scope | 0 | success |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | — | skipped |
| ↳ Post Check out source | Retrieve exact revision | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [CI 619/merge 50515354454](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515354454) — success; 36 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **ci** | Job elapsed | 27 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare runner/runtime | 1 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 1 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | — | skipped |
| ↳ Run selected project items | Execute selected software checks | 21 | success |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | — | skipped |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | — | skipped |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 0 | success |
| ↳ Detect rolling test output | Resolve source and scope | 0 | success |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 1 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

</details>

<details>
<summary>Change 0229 — permanent DEV acceptance</summary>

### [Merge policy 50515494042](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515494042) — success; 21 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **merge** | Job elapsed | 12 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Check out policy source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare runner/runtime | 1 | success |
| ↳ Execute repository merge policy | Apply authorized source integration | 6 | success |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out policy source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Branch cleanup 50515527633](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515527633) — success; 20 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **sweep** | Job elapsed | 11 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Run actions/checkout@v7 | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 2 | success |
| ↳ Reconcile or archive inactive branches | Inspect lifecycle or exact refs | 4 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Post Run actions/checkout@v7 | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **post_merge** | Job elapsed | — | skipped |
| **audit** | Job elapsed | — | skipped |

### [CI dev 50515525464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515525464) — success; 231 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **schedule-qualification** | Job elapsed | 4 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Require exact scheduled revision | Workflow control | 0 | success |
| ↳ Dispatch independent impacted catalog regression | Request separate downstream workflow | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | 215 | success |
| ↳ Set up job | Prepare runner/runtime | 2 | success |
| ↳ Check out source | Retrieve exact revision | 3 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 1 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 4 | success |
| ↳ Require exact permanent source | Resolve source and scope | 1 | success |
| ↳ Run selected project items | Execute selected software/CAD checks | 171 | success |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | 2 | success |
| ↳ Retain stable publication verification decision | Transport or retain evidence | — | skipped |
| ↳ Publish build scope | Generate or publish output | 23 | success |
| ↳ Dispatch Pages | Request separate downstream workflow | 4 | success |
| ↳ Post Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Post Check out source | Retrieve exact revision | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **ci** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [Catalog qualification 941d81bda8695070c358f1f436c1fe7e2b131783 50515545310](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515545310) — success; 436 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **catalog-qualification** | Job elapsed | 428 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Validate requested revision | Workflow control | 0 | success |
| ↳ Check out qualified source | Retrieve exact revision | 3 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| ↳ Require exact qualified DEV source | Resolve source and scope | 2 | success |
| ↳ Qualify selected active catalog owners | Workflow control | 415 | success |
| ↳ Retain complete independent qualification for promotion | Execute selected software/CAD checks | 2 | success |
| ↳ Summarize qualification scope | Execute selected software/CAD checks | 0 | success |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Retain immutable qualification evidence | Execute selected software/CAD checks | 3 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out qualified source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

### [Pages 50515921843](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515921843) — success; 54 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **pages-render** | Job elapsed | 34 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out exact lane renderer | Retrieve exact revision | 1 | success |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 14 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 2 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render independent static scope | Generate or publish output | 6 | success |
| ↳ Upload static Pages package | Transport or retain evidence | 3 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out only matching durable CAD scope | Retrieve exact revision | 0 | success |
| ↳ Post Check out exact lane renderer | Retrieve exact revision | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | 6 | success |
| ↳ Set up job | Prepare runner/runtime | 0 | success |
| ↳ Send exact completed-run request to MAIN | Finalize runner | 3 | success |
| ↳ Complete job | Finalize runner | 0 | success |

### [Pages publication 50516007330](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50516007330) — success; 33 s

| Job / step | Purpose | Elapsed (s) | Result |
| --- | --- | ---: | --- |
| **publish** | Job elapsed | 24 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| ↳ Configure Git for the trusted writer | Workflow control | 0 | success |
| ↳ Validate and publish authorized static scope | Generate or publish output | 18 | success |
| ↳ Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| ↳ Post Check out exact trusted publisher | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **reconcile** | Job elapsed | — | skipped |

</details>

<details>
<summary>Change 0229 — MAIN promotion candidate</summary>

### [CI 620/merge 50516467385](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50516467385) — success, 317 s

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **ci** | Job elapsed | 309 | success |
| ↳ Set up job | Prepare runner/runtime | 1 | success |
| ↳ Check out source | Retrieve exact revision | 2 | success |
| ↳ Set up Python | Prepare runner/runtime | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve source and scope | 0 | success |
| ↳ Install CI runtime dependencies | Prepare runner/runtime | 2 | success |
| ↳ Retrieve exact promotion ancestry | Resolve source and scope | 0 | success |
| ↳ Run selected project items | Execute selected software/CAD checks | 294 | success |
| ↳ Retain complete full development candidate evidence | Transport or retain evidence | — | skipped |
| ↳ Retain successful stable promotion receipt | Transport or retain evidence | 2 | success |
| ↳ Summarize CAD verification and performance | Check required contract | 0 | success |
| ↳ Upload current performance evidence | Transport or retain evidence | 3 | success |
| ↳ Retain current PR verification evidence | Transport or retain evidence | 3 | success |
| ↳ Detect rolling test output | Resolve source and scope | — | skipped |
| ↳ Upload TEST CAD candidate | Transport or retain evidence | — | skipped |
| ↳ Post Set up Python | Prepare runner/runtime | 1 | success |
| ↳ Post Check out source | Retrieve exact revision | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

</details>


<details>
<summary>Change 0229 — permanent MAIN verification and publication</summary>

### [Permanent MAIN CI 50517147228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50517147228) — success; 323 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **build** | Job elapsed | 314 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out source | Retrieve the exact accepted source | 1 | success |
| ↳ Set up Python | Prepare Python | 0 | success |
| ↳ Resolve exact source and evidence layout | Identify the source and retained evidence | 0 | success |
| ↳ Install CI runtime dependencies | Install CI dependencies | 1 | success |
| ↳ Require exact permanent source | Reject an unexpected source revision | 2 | success |
| ↳ Run selected project items | Execute six software suites and the complete CAD inventory | 286 | success |
| ↳ Summarize CAD verification and performance | Record verification and measured performance | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 2 | success |
| ↳ Retain stable publication verification decision | Record successful permanent verification | 2 | success |
| ↳ Publish build scope | Publish generated CAD artifacts | 13 | success |
| ↳ Dispatch Pages | Start the separate site renderer | 2 | success |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |

### [MAIN site rendering 50517697235](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50517697235) — success; 48 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **pages-render** | Job elapsed | 30 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out exact lane renderer | Retrieve the accepted rendering source | 1 | success |
| ↳ Check out only matching durable CAD scope | Retrieve generated CAD artifacts for the accepted source | 15 | success |
| ↳ Run actions/setup-python@v7 | Prepare Python | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Install renderer dependency | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Install Hugo | 1 | success |
| ↳ Render independent static scope | Build the MAIN static website | 6 | success |
| ↳ Upload static Pages package | Retain the static site package | 1 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 1 | success |
| ↳ Post Check out exact lane renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **pages** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | 3 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Send exact completed-run request to MAIN | Request publication of the exact renderer package | 1 | success |
| ↳ Complete job | Finalize the runner | 0 | success |

### [Trusted MAIN publication 50517779943](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50517779943) — success; 27 s

| Job / step | Purpose | Elapsed (s) | Result |
|---|---|---:|---|
| **publish** | Job elapsed | 17 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve the trusted publisher | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare Python | 0 | success |
| ↳ Configure Git for the trusted writer | Prepare authenticated publication | 1 | success |
| ↳ Validate and publish authorized static scope | Validate exact scope and update the generated branch | 13 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out exact trusted publisher | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **reconcile** | Job elapsed | — | skipped |

The six software suites reported 22, 358, 237, 23, 145 and 6 tests, respectively (791 total). The MAIN build used the baseline profile; independent full verification was already completed on DEV. Workflow time includes dispatch and runner overhead. The 286 s selected-items step includes software testing and the CAD pipeline; it is not CAD-only time.

</details>

## Measured CAD pipeline phases and model totals

The phase and worker tables are extracted from the actual run summaries. Runtime preparation overlaps image and wheel preparation. Each model total includes its selected checks and exports; it is not kernel-only time. The linked verification reports retain individual parameter-change and comparison evidence. No uninstrumented subphase is estimated.

<details>
<summary>Run 50514061091 — actual pipeline, worker and model timings</summary>

[Original run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514061091)

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 10.16 |
| docker_pull | 9.59 |
| forge_wheel | 10.16 |
| docker_inspect | 0.04 |
| docker_run | 151.20 |
| finalize_plan | 0.01 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 127.76 | passed |
| 2 | 31 | 132.54 | 145.45 | passed |
| 3 | 26 | 132.20 | 131.00 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 35.74 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 30.24 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 26.86 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 17.84 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 17.44 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 17.03 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel | 15.09 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 12.50 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 11.41 | 0 | 0 | 0 | 8 |
| guide-rail-square | 10.77 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 10.03 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 9.22 | 0 | 0 | 0 | 0 |
| hub75-screen | 9.14 | 0 | 0 | 0 | 0 |
| latch | 8.94 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 8.60 | 0 | 0 | 0 | 0 |
| hub75-panel | 8.16 | 0 | 1 | 6 | 1 |
| mft-guide-rail-800 | 7.70 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 6.86 | 0 | 0 | 0 | 0 |
| simple-mft | 6.52 | 0 | 1 | 92 | 1 |
| guide-rail-square-base | 6.40 | 0 | 0 | 0 | 0 |
| wall-hook | 6.14 | 0 | 1 | 4 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 5.35 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 4.73 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.30 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 4.25 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 3.91 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 3.75 | 0 | 0 | 0 | 0 |
| star-knob | 3.71 | 0 | 1 | 1 | 1 |
| busprint-drill-template-right | 3.61 | 0 | 1 | 12 | 1 |
| wood-leddisplay-v1 | 3.49 | 0 | 0 | 0 | 8 |
| mft-rail-corner-assembly | 3.25 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 3.00 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 2.87 | 0 | 1 | 10 | 1 |
| wood-leddisplay-v2 | 2.62 | 0 | 0 | 0 | 11 |
| hub75-frame-coupler-center | 2.60 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 2.55 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 2.51 | 0 | 1 | 12 | 1 |
| hub75-frame-coupler-corner-right-tube | 2.48 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.48 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 2.43 | 0 | 1 | 24 | 1 |
| busprint-mount | 2.35 | 0 | 1 | 12 | 1 |
| hub75-tube-clamp | 2.22 | 0 | 1 | 2 | 1 |
| busprint-mount-right-clamp | 2.12 | 0 | 1 | 6 | 1 |
| corner-bracket-chamfer | 2.10 | 0 | 1 | 8 | 1 |
| plastic-enclosure-pi | 2.01 | 0 | 0 | 0 | 0 |
| corner-bracket | 1.98 | 0 | 1 | 8 | 1 |
| mounting-rail-m8 | 1.90 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 1.88 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.87 | 0 | 1 | 6 | 1 |
| flex-bench-dog | 1.86 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 1.86 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 1.82 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.80 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 1.77 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 1.76 | 0 | 1 | 8 | 1 |
| mft-rail-support-bracket | 1.71 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.61 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.50 | 0 | 0 | 0 | 0 |
| bracket | 1.50 | 0 | 1 | 4 | 1 |
| hinge | 1.46 | 0 | 0 | 0 | 0 |
| bolted-flange | 1.40 | 0 | 1 | 14 | 1 |
| hub75-frame-coupler-corner-left | 1.37 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.30 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-rear | 1.28 | 0 | 1 | 6 | 1 |
| mft-bench-dog-installed | 1.21 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.20 | 0 | 0 | 0 | 0 |
| guide-rail | 1.17 | 0 | 0 | 0 | 0 |
| csg-cube | 1.16 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 0.94 | 0 | 0 | 0 | 1 |
| latch-hook | 0.85 | 0 | 0 | 0 | 1 |
| mft-rail-straight-coupler | 0.84 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 0.79 | 0 | 0 | 0 | 1 |
| mft-fence-stop | 0.78 | 0 | 0 | 0 | 0 |
| sample-plate | 0.72 | 0 | 1 | 6 | 1 |
| plate | 0.68 | 0 | 1 | 8 | 1 |
| vent-plate | 0.65 | 0 | 0 | 0 | 1 |
| mft-wood-rear-strip | 0.64 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.61 | 0 | 0 | 0 | 0 |
| simple-box | 0.61 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.60 | 0 | 1 | 2 | 1 |
| mft-wood-front-strip | 0.54 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.38 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.35 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.34 | 0 | 0 | 0 | 1 |

</details>

<details>
<summary>Run 50514098341 — actual pipeline, worker and model timings</summary>

[Original run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514098341)

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 7.57 |
| docker_pull | 6.74 |
| forge_wheel | 7.57 |
| docker_inspect | 0.03 |
| docker_run | 308.58 |
| finalize_plan | 0.00 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.32 | 232.25 | passed |
| 2 | 28 | 432.60 | 264.57 | passed |
| 3 | 30 | 432.34 | 305.49 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 66.42 | 5 | 3 | 195 | 39 |
| wood-leddisplay-v1-detailed | 58.06 | 24 | 0 | 0 | 80 |
| guide-rail-square | 37.19 | 5 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 34.30 | 28 | 0 | 0 | 211 |
| mft-rail-corner-assembly | 33.59 | 3 | 0 | 0 | 13 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 27.15 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 27.13 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 25.28 | 28 | 0 | 0 | 248 |
| hub75-display-frame-2panel-tube | 22.25 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 20.42 | 28 | 0 | 0 | 34 |
| wood-leddisplay-v1 | 20.38 | 24 | 0 | 0 | 111 |
| hub75-display-frame-2panel-tube-dovetail | 18.04 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 17.42 | 0 | 1 | 1 | 1 |
| wall-hook | 16.94 | 11 | 11 | 44 | 13 |
| plastic-enclosure-pi | 16.72 | 7 | 0 | 0 | 0 |
| guide-rail-square-base | 15.45 | 3 | 0 | 0 | 0 |
| corner-bracket | 15.02 | 14 | 20 | 140 | 16 |
| mft-fence-assembly | 13.95 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 12.63 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 12.02 | 9 | 0 | 0 | 19 |
| mft-support-frame-assembly | 11.61 | 0 | 0 | 0 | 0 |
| star-knob | 11.61 | 12 | 13 | 13 | 25 |
| latch | 10.84 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 10.60 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 10.44 | 14 | 20 | 140 | 16 |
| mft-rail-corner-bracket | 10.19 | 9 | 10 | 100 | 19 |
| simple-mft | 9.68 | 0 | 2 | 184 | 5 |
| corner-bracket-sharp | 9.42 | 13 | 18 | 129 | 15 |
| hub75-frame-coupler-edge-tube-receiver | 9.01 | 3 | 0 | 0 | 0 |
| sheet-metal-bracket | 8.99 | 20 | 0 | 0 | 1 |
| hub75-screen | 8.91 | 0 | 0 | 0 | 0 |
| hub75-panel | 8.72 | 0 | 2 | 12 | 2 |
| benchdog-clamp | 8.66 | 8 | 0 | 0 | 2 |
| flex-bench-dog | 7.96 | 15 | 12 | 116 | 0 |
| mft-rail-support-bracket | 7.95 | 14 | 0 | 0 | 0 |
| busprint-mount-assembly | 7.70 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 7.49 | 2 | 0 | 0 | 0 |
| mft-guide-rail-800 | 7.28 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 7.04 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 6.68 | 0 | 0 | 0 | 0 |
| sample-plate | 6.33 | 5 | 6 | 36 | 6 |
| hub75-frame-coupler-edge | 6.04 | 3 | 0 | 0 | 0 |
| mft-work-surface-assembly | 5.57 | 0 | 0 | 0 | 0 |
| bolted-flange | 4.99 | 16 | 17 | 266 | 17 |
| busprint-drill-template-right | 4.67 | 2 | 7 | 72 | 4 |
| busprint-mount-right-clamp | 4.57 | 4 | 11 | 46 | 6 |
| hub75-frame-coupler-corner-right-tube-receiver | 4.41 | 3 | 0 | 0 | 0 |
| busprint-drill-template | 4.38 | 2 | 7 | 144 | 4 |
| hub75-frame-coupler-center | 3.98 | 3 | 0 | 0 | 0 |
| hub75-tube-clamp | 3.93 | 4 | 5 | 10 | 5 |
| mft-support-rail-1000 | 3.48 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 3.41 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-corner-left-tube-receiver | 3.38 | 3 | 0 | 0 | 0 |
| vent-plate | 3.22 | 16 | 0 | 0 | 33 |
| hub75-frame-coupler-corner-right-tube | 3.20 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 3.19 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 3.17 | 3 | 0 | 0 | 0 |
| mft-rail-corner-insert | 3.10 | 8 | 0 | 0 | 17 |
| mounting-rail-m8-short-length-driven-qualification | 3.05 | 2 | 0 | 0 | 5 |
| mft-wood-guide-stop-front | 2.87 | 0 | 1 | 6 | 1 |
| guide-rail-makita | 2.71 | 3 | 0 | 0 | 3 |
| hub75-frame-coupler-corner-left-tube | 2.65 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 2.21 | 4 | 5 | 10 | 5 |
| mft-cross-rail-259-5 | 2.09 | 0 | 0 | 0 | 0 |
| bracket | 2.02 | 9 | 10 | 40 | 10 |
| plate | 1.98 | 10 | 11 | 88 | 11 |
| csg-cube | 1.88 | 2 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.56 | 4 | 11 | 46 | 6 |
| mft-wood-guide-stop-rear | 1.48 | 0 | 1 | 6 | 1 |
| guide-rail | 1.47 | 3 | 0 | 0 | 3 |
| hinge | 1.39 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 1.34 | 0 | 0 | 0 | 0 |
| busprint-mount | 1.27 | 0 | 2 | 24 | 2 |
| latch-hook | 0.93 | 0 | 0 | 0 | 1 |
| mft-fence-stop-assembly | 0.78 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.74 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.58 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.56 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.51 | 3 | 4 | 8 | 4 |
| mft-fence-stop-screw | 0.49 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.40 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.23 | 0 | 0 | 0 | 0 |
| simple-box | 0.22 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.17 | 0 | 0 | 0 | 1 |

</details>

<details>
<summary>Run 50514838307 — actual pipeline, worker and model timings</summary>

[Original run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50514838307)

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 8.66 |
| docker_pull | 7.50 |
| forge_wheel | 8.66 |
| docker_inspect | 0.03 |
| docker_run | 121.37 |
| finalize_plan | 0.01 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 103.88 | passed |
| 2 | 31 | 132.54 | 115.62 | passed |
| 3 | 26 | 132.20 | 102.88 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 29.66 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 22.50 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 20.78 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 14.12 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 13.87 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 12.06 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 11.72 | 0 | 1 | 1 | 1 |
| wood-leddisplay-v1-detailed | 10.58 | 0 | 0 | 0 | 8 |
| wood-leddisplay-v2-detailed | 10.18 | 0 | 0 | 0 | 11 |
| guide-rail-square | 8.99 | 0 | 0 | 0 | 0 |
| hub75-screen | 8.54 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 7.97 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 7.89 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 7.08 | 0 | 0 | 0 | 0 |
| latch | 6.89 | 0 | 0 | 0 | 0 |
| hub75-panel | 6.49 | 0 | 1 | 6 | 1 |
| simple-mft | 5.71 | 0 | 1 | 92 | 1 |
| mft-work-surface-assembly | 5.19 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 4.75 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 4.73 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 4.31 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 3.94 | 0 | 0 | 0 | 8 |
| hub75-frame-coupler-edge-tube | 3.82 | 0 | 0 | 0 | 0 |
| wall-hook | 3.81 | 0 | 1 | 4 | 1 |
| mft-worktop-805 | 3.55 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 3.44 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 2.98 | 0 | 1 | 12 | 1 |
| busprint-mount-assembly | 2.91 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 2.84 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 2.59 | 0 | 0 | 0 | 0 |
| star-knob | 2.41 | 0 | 1 | 1 | 1 |
| hub75-frame-coupler-edge | 2.40 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 2.39 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 2.30 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 2.15 | 0 | 1 | 10 | 1 |
| hub75-tube-clamp | 2.14 | 0 | 1 | 2 | 1 |
| wood-leddisplay-v2 | 2.12 | 0 | 0 | 0 | 11 |
| corner-bracket | 2.00 | 0 | 1 | 8 | 1 |
| busprint-drill-template-left | 2.00 | 0 | 1 | 12 | 1 |
| hub75-frame-coupler-corner-right-tube | 1.98 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 1.86 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 1.69 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 1.69 | 0 | 1 | 8 | 1 |
| benchdog-clamp | 1.65 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 1.64 | 0 | 1 | 8 | 1 |
| flex-bench-dog | 1.58 | 0 | 0 | 0 | 0 |
| busprint-mount | 1.56 | 0 | 1 | 12 | 1 |
| busprint-mount-right-clamp | 1.56 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-right | 1.55 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.52 | 0 | 1 | 2 | 1 |
| mft-wood-guide-stop-front | 1.51 | 0 | 1 | 6 | 1 |
| mounting-rail-m8-short-length-driven-qualification | 1.50 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 1.47 | 0 | 1 | 24 | 1 |
| hub75-frame-coupler-corner-left-tube | 1.41 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 1.41 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.40 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 1.39 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 1.38 | 0 | 0 | 0 | 0 |
| hinge | 1.29 | 0 | 0 | 0 | 0 |
| bracket | 1.29 | 0 | 1 | 4 | 1 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.27 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.16 | 0 | 1 | 6 | 1 |
| bolted-flange | 1.14 | 0 | 1 | 14 | 1 |
| mft-bench-dog-installed | 1.09 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.00 | 0 | 1 | 6 | 1 |
| csg-cube | 0.93 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 0.88 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.87 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 0.71 | 0 | 0 | 0 | 1 |
| latch-hook | 0.68 | 0 | 0 | 0 | 1 |
| plastic-enclosure | 0.68 | 0 | 0 | 0 | 1 |
| guide-rail | 0.66 | 0 | 0 | 0 | 0 |
| sample-plate | 0.62 | 0 | 1 | 6 | 1 |
| vent-plate | 0.53 | 0 | 0 | 0 | 1 |
| mft-wood-front-strip | 0.43 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.43 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.42 | 0 | 1 | 2 | 1 |
| simple-box | 0.41 | 0 | 0 | 0 | 0 |
| plate | 0.40 | 0 | 1 | 8 | 1 |
| hub75-panel-basic | 0.40 | 0 | 0 | 0 | 1 |
| mft-fence-stop-assembly | 0.39 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.38 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.30 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.26 | 0 | 0 | 0 | 0 |

</details>

<details>
<summary>Run 50515271625 — actual pipeline, worker and model timings</summary>

[Original run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515271625)

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.42 |
| docker_pull | 8.21 |
| forge_wheel | 9.42 |
| docker_inspect | 0.05 |
| docker_run | 188.45 |
| finalize_plan | 0.01 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 168.72 | passed |
| 2 | 31 | 132.54 | 185.29 | passed |
| 3 | 26 | 132.20 | 166.63 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 47.86 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 36.83 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 32.90 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 23.41 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 23.12 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube-dovetail | 22.44 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 19.28 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1-detailed | 16.25 | 0 | 0 | 0 | 8 |
| wood-leddisplay-v2-detailed | 15.00 | 0 | 0 | 0 | 11 |
| guide-rail-square | 14.16 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 14.05 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 13.17 | 0 | 0 | 0 | 0 |
| hub75-screen | 12.01 | 0 | 0 | 0 | 0 |
| latch | 11.18 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 10.78 | 0 | 0 | 0 | 0 |
| hub75-panel | 9.60 | 0 | 1 | 6 | 1 |
| mft-work-surface-assembly | 9.15 | 0 | 0 | 0 | 0 |
| simple-mft | 9.02 | 0 | 1 | 92 | 1 |
| mft-guide-rail-800 | 8.62 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 8.07 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 7.38 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 6.63 | 0 | 0 | 0 | 8 |
| mft-worktop-805 | 5.51 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 5.23 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 5.16 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 5.03 | 0 | 0 | 0 | 0 |
| wall-hook | 4.89 | 0 | 1 | 4 | 1 |
| busprint-mount-assembly | 4.51 | 0 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 4.50 | 0 | 1 | 6 | 1 |
| guide-rail-makita | 4.15 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 4.10 | 0 | 0 | 0 | 0 |
| star-knob | 4.03 | 0 | 1 | 1 | 1 |
| mft-rail-corner-assembly | 3.85 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 3.75 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 3.69 | 0 | 1 | 10 | 1 |
| busprint-mount | 3.62 | 0 | 1 | 12 | 1 |
| busprint-drill-template-left | 3.51 | 0 | 1 | 12 | 1 |
| busprint-drill-template-right | 3.41 | 0 | 1 | 12 | 1 |
| corner-bracket-chamfer | 3.40 | 0 | 1 | 8 | 1 |
| busprint-drill-template | 3.25 | 0 | 1 | 24 | 1 |
| wood-leddisplay-v2 | 3.06 | 0 | 0 | 0 | 11 |
| hub75-frame-coupler-center | 2.87 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube | 2.80 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.78 | 0 | 1 | 8 | 1 |
| hub75-tube-clamp | 2.68 | 0 | 1 | 2 | 1 |
| mft-wood-guide-stop-front | 2.66 | 0 | 1 | 6 | 1 |
| plastic-enclosure-pi | 2.65 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 2.64 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 2.52 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 2.52 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.41 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 2.33 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 2.31 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 2.28 | 0 | 1 | 8 | 1 |
| busprint-mount-left-clamp | 2.19 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-left-tube-receiver | 2.19 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 2.17 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 2.17 | 0 | 1 | 2 | 1 |
| bolted-flange | 2.07 | 0 | 1 | 14 | 1 |
| mft-rail-support-bracket | 1.95 | 0 | 0 | 0 | 0 |
| bracket | 1.88 | 0 | 1 | 4 | 1 |
| mft-bench-dog-installed | 1.87 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 1.71 | 0 | 0 | 0 | 0 |
| hinge | 1.69 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.47 | 0 | 1 | 6 | 1 |
| sheet-metal-bracket | 1.37 | 0 | 0 | 0 | 0 |
| csg-cube | 1.36 | 0 | 0 | 0 | 0 |
| guide-rail | 1.34 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 1.25 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 1.08 | 0 | 0 | 0 | 1 |
| mft-rail-corner-insert | 1.03 | 0 | 0 | 0 | 1 |
| sample-plate | 0.96 | 0 | 1 | 6 | 1 |
| latch-hook | 0.90 | 0 | 0 | 0 | 1 |
| plate | 0.82 | 0 | 1 | 8 | 1 |
| mft-fence-stop | 0.79 | 0 | 0 | 0 | 0 |
| vent-plate | 0.74 | 0 | 0 | 0 | 1 |
| mft-rail-straight-coupler | 0.69 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.62 | 0 | 0 | 0 | 0 |
| simple-box | 0.58 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.57 | 0 | 1 | 2 | 1 |
| mft-fence-stop-assembly | 0.49 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.46 | 0 | 0 | 0 | 1 |
| mft-fence-stop-screw | 0.43 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.42 | 0 | 0 | 0 | 0 |

</details>

<details>
<summary>Run 50515525464 — actual pipeline, worker and model timings</summary>

[Original run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515525464)

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.31 |
| docker_pull | 9.28 |
| forge_wheel | 8.56 |
| docker_inspect | 0.02 |
| docker_run | 131.07 |
| finalize_plan | 0.01 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 112.78 | passed |
| 2 | 31 | 132.54 | 127.07 | passed |
| 3 | 26 | 132.20 | 115.27 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 31.68 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 25.80 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 23.12 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 15.73 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 15.64 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube | 15.20 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 12.84 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 10.61 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 10.06 | 0 | 0 | 0 | 8 |
| guide-rail-square | 9.68 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 8.85 | 0 | 0 | 0 | 0 |
| hub75-screen | 8.05 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 8.00 | 0 | 0 | 0 | 0 |
| latch | 7.78 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 7.41 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 7.10 | 0 | 0 | 0 | 0 |
| hub75-panel | 7.05 | 0 | 1 | 6 | 1 |
| mft-work-surface-assembly | 5.87 | 0 | 0 | 0 | 0 |
| wall-hook | 5.63 | 0 | 1 | 4 | 1 |
| simple-mft | 5.47 | 0 | 1 | 92 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 5.45 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 5.44 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 4.21 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 3.66 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 3.64 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 3.58 | 0 | 0 | 0 | 8 |
| busprint-drill-template-right | 3.39 | 0 | 1 | 12 | 1 |
| star-knob | 3.34 | 0 | 1 | 1 | 1 |
| mft-rail-corner-assembly | 3.33 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 3.23 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 3.20 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 2.56 | 0 | 1 | 10 | 1 |
| mft-cross-rail-259-5 | 2.43 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 2.33 | 0 | 0 | 0 | 11 |
| busprint-mount | 2.30 | 0 | 1 | 12 | 1 |
| hub75-frame-coupler-corner-right-tube | 2.25 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 2.20 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 2.11 | 0 | 1 | 12 | 1 |
| busprint-drill-template | 2.08 | 0 | 1 | 24 | 1 |
| hub75-frame-coupler-center | 2.06 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 2.00 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 1.90 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 1.90 | 0 | 1 | 8 | 1 |
| mounting-rail-m8 | 1.83 | 0 | 0 | 0 | 0 |
| corner-bracket | 1.82 | 0 | 1 | 8 | 1 |
| hub75-tube-clamp | 1.82 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.74 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.72 | 0 | 1 | 6 | 1 |
| busprint-mount-right-clamp | 1.67 | 0 | 1 | 6 | 1 |
| mounting-rail-m8-short-length-driven-qualification | 1.64 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 1.64 | 0 | 0 | 0 | 0 |
| bolted-flange | 1.55 | 0 | 1 | 14 | 1 |
| mft-rail-support-bracket | 1.54 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 1.54 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 1.50 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 1.50 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.43 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 1.39 | 0 | 1 | 8 | 1 |
| hub75-tube-clamp-male | 1.32 | 0 | 1 | 2 | 1 |
| hinge | 1.28 | 0 | 0 | 0 | 0 |
| guide-rail | 1.19 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.19 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-left | 1.18 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.14 | 0 | 1 | 6 | 1 |
| mft-bench-dog-installed | 1.06 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.06 | 0 | 0 | 0 | 0 |
| bracket | 1.06 | 0 | 1 | 4 | 1 |
| csg-cube | 0.99 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 0.85 | 0 | 0 | 0 | 1 |
| mft-rail-straight-coupler | 0.82 | 0 | 0 | 0 | 0 |
| sample-plate | 0.74 | 0 | 1 | 6 | 1 |
| plastic-enclosure | 0.70 | 0 | 0 | 0 | 1 |
| latch-hook | 0.70 | 0 | 0 | 0 | 1 |
| vent-plate | 0.64 | 0 | 0 | 0 | 1 |
| mft-wood-rear-strip | 0.59 | 0 | 0 | 0 | 0 |
| plate | 0.58 | 0 | 1 | 8 | 1 |
| mft-fence-stop | 0.57 | 0 | 0 | 0 | 0 |
| simple-box | 0.51 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.49 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.48 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.46 | 0 | 1 | 2 | 1 |
| mft-fence-stop-screw | 0.34 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.28 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.25 | 0 | 0 | 0 | 0 |

</details>

<details>
<summary>Run 50515545310 — actual pipeline, worker and model timings</summary>

[Original run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50515545310)

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.40 |
| docker_pull | 8.35 |
| forge_wheel | 9.40 |
| docker_inspect | 0.04 |
| docker_run | 356.13 |
| finalize_plan | 0.01 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.32 | 271.69 | passed |
| 2 | 28 | 432.60 | 304.76 | passed |
| 3 | 30 | 432.34 | 349.33 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 80.78 | 5 | 3 | 195 | 39 |
| wood-leddisplay-v1-detailed | 67.49 | 24 | 0 | 0 | 80 |
| guide-rail-square | 44.39 | 5 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 38.96 | 3 | 0 | 0 | 13 |
| wood-leddisplay-v2-detailed | 37.69 | 28 | 0 | 0 | 211 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 30.67 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 30.58 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 28.59 | 28 | 0 | 0 | 248 |
| hub75-display-frame-2panel-tube | 24.85 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 23.66 | 28 | 0 | 0 | 34 |
| wood-leddisplay-v1 | 23.56 | 24 | 0 | 0 | 111 |
| star-knob-luxury | 21.18 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube-dovetail | 20.92 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 19.52 | 7 | 0 | 0 | 0 |
| wall-hook | 18.91 | 11 | 11 | 44 | 13 |
| corner-bracket | 18.53 | 14 | 20 | 140 | 16 |
| guide-rail-square-base | 18.32 | 3 | 0 | 0 | 0 |
| mft-fence-assembly | 17.33 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 14.13 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 12.97 | 0 | 0 | 0 | 0 |
| star-knob | 12.85 | 12 | 13 | 13 | 25 |
| latch | 12.48 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 12.48 | 9 | 0 | 0 | 19 |
| corner-bracket-chamfer | 12.18 | 14 | 20 | 140 | 16 |
| mft-rail-corner-bracket | 11.71 | 9 | 10 | 100 | 19 |
| hub75-screen-2panel | 11.16 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 10.89 | 13 | 18 | 129 | 15 |
| simple-mft | 10.58 | 0 | 2 | 184 | 5 |
| sheet-metal-bracket | 10.48 | 20 | 0 | 0 | 1 |
| benchdog-clamp | 10.47 | 8 | 0 | 0 | 2 |
| hub75-panel | 10.43 | 0 | 2 | 12 | 2 |
| hub75-frame-coupler-edge-tube-receiver | 10.04 | 3 | 0 | 0 | 0 |
| hub75-screen | 9.67 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 9.47 | 15 | 12 | 116 | 0 |
| mft-rail-support-bracket | 9.20 | 14 | 0 | 0 | 0 |
| guide-rail-square-jaw | 8.71 | 2 | 0 | 0 | 0 |
| busprint-mount-assembly | 8.16 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 8.00 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 7.94 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 7.81 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 7.38 | 3 | 0 | 0 | 0 |
| sample-plate | 7.30 | 5 | 6 | 36 | 6 |
| bolted-flange | 6.76 | 16 | 17 | 266 | 17 |
| mft-work-surface-assembly | 6.12 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 5.66 | 3 | 0 | 0 | 0 |
| busprint-drill-template-right | 5.15 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-center | 5.04 | 3 | 0 | 0 | 0 |
| busprint-drill-template | 4.96 | 2 | 7 | 144 | 4 |
| busprint-mount-right-clamp | 4.78 | 4 | 11 | 46 | 6 |
| mft-support-rail-1000 | 4.22 | 0 | 0 | 0 | 0 |
| vent-plate | 4.02 | 16 | 0 | 0 | 33 |
| hub75-frame-coupler-corner-left-tube-receiver | 3.95 | 3 | 0 | 0 | 0 |
| hub75-tube-clamp | 3.94 | 4 | 5 | 10 | 5 |
| hub75-frame-coupler-corner-right-tube | 3.80 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 3.78 | 3 | 0 | 0 | 0 |
| busprint-drill-template-left | 3.75 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-corner-left-tube | 3.40 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 3.33 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-left | 3.18 | 3 | 0 | 0 | 0 |
| mft-rail-corner-insert | 3.10 | 8 | 0 | 0 | 17 |
| mounting-rail-m8-short-length-driven-qualification | 3.01 | 2 | 0 | 0 | 5 |
| mft-cross-rail-259-5 | 2.88 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 2.64 | 3 | 0 | 0 | 3 |
| csg-cube | 2.36 | 2 | 0 | 0 | 0 |
| plate | 2.27 | 10 | 11 | 88 | 11 |
| bracket | 2.22 | 9 | 10 | 40 | 10 |
| hub75-tube-clamp-male | 2.07 | 4 | 5 | 10 | 5 |
| mft-bench-dog-installed | 1.87 | 0 | 0 | 0 | 0 |
| guide-rail | 1.86 | 3 | 0 | 0 | 3 |
| busprint-mount-left-clamp | 1.66 | 4 | 11 | 46 | 6 |
| mft-wood-guide-stop-rear | 1.46 | 0 | 1 | 6 | 1 |
| busprint-mount | 1.26 | 0 | 2 | 24 | 2 |
| hinge | 1.17 | 0 | 0 | 0 | 0 |
| latch-hook | 1.03 | 0 | 0 | 0 | 1 |
| mft-fence-stop-assembly | 0.93 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.88 | 3 | 4 | 8 | 4 |
| mft-fence-stop-screw | 0.67 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.64 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.61 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.60 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.51 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.43 | 0 | 0 | 0 | 0 |
| simple-box | 0.29 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.17 | 0 | 0 | 0 | 1 |

</details>

<details>
<summary>Run 50516467385 — actual pipeline, worker and model timings</summary>

[Original run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50516467385)

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 10.87 |
| docker_pull | 8.81 |
| forge_wheel | 10.87 |
| docker_inspect | 0.06 |
| docker_run | 211.60 |
| finalize_plan | 0.01 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 184.36 | passed |
| 2 | 31 | 132.54 | 208.53 | passed |
| 3 | 26 | 132.20 | 188.33 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 51.71 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 43.26 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 38.91 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 26.08 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 25.45 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 25.34 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel | 22.26 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 18.88 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 16.62 | 0 | 0 | 0 | 8 |
| guide-rail-square | 16.58 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 14.86 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 13.91 | 0 | 0 | 0 | 0 |
| hub75-screen | 13.59 | 0 | 0 | 0 | 0 |
| latch | 12.97 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 12.65 | 0 | 0 | 0 | 0 |
| hub75-panel | 11.40 | 0 | 1 | 6 | 1 |
| mft-guide-rail-800 | 10.59 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 10.35 | 0 | 0 | 0 | 0 |
| simple-mft | 9.64 | 0 | 1 | 92 | 1 |
| guide-rail-square-base | 9.02 | 0 | 0 | 0 | 0 |
| wall-hook | 8.39 | 0 | 1 | 4 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 8.17 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 6.66 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 6.61 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 6.21 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 5.75 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 5.53 | 0 | 1 | 12 | 1 |
| busprint-mount-assembly | 5.35 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 5.05 | 0 | 0 | 0 | 8 |
| star-knob | 4.68 | 0 | 1 | 1 | 1 |
| mft-rail-corner-assembly | 4.45 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 3.94 | 0 | 1 | 10 | 1 |
| busprint-mount-right-clamp | 3.91 | 0 | 1 | 6 | 1 |
| busprint-mount | 3.68 | 0 | 1 | 12 | 1 |
| corner-bracket-chamfer | 3.56 | 0 | 1 | 8 | 1 |
| wood-leddisplay-v2 | 3.55 | 0 | 0 | 0 | 11 |
| hub75-frame-coupler-edge | 3.50 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 3.43 | 0 | 1 | 24 | 1 |
| mft-cross-rail-259-5 | 3.39 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 3.37 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube | 3.36 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 3.09 | 0 | 1 | 12 | 1 |
| guide-rail-makita | 3.06 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 3.00 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 2.87 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 2.84 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.73 | 0 | 1 | 8 | 1 |
| hub75-tube-clamp | 2.69 | 0 | 1 | 2 | 1 |
| mounting-rail-m8-short-length-driven-qualification | 2.67 | 0 | 0 | 0 | 0 |
| bolted-flange | 2.57 | 0 | 1 | 14 | 1 |
| hub75-frame-coupler-corner-left-tube | 2.44 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 2.36 | 0 | 1 | 6 | 1 |
| benchdog-clamp | 2.30 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 2.29 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 2.28 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-corner-left-tube-receiver | 2.14 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 2.10 | 0 | 0 | 0 | 0 |
| bracket | 2.10 | 0 | 1 | 4 | 1 |
| hub75-frame-coupler-corner-right | 2.07 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 2.07 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 2.03 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left | 1.93 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.82 | 0 | 1 | 6 | 1 |
| hinge | 1.64 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.53 | 0 | 1 | 6 | 1 |
| guide-rail | 1.44 | 0 | 0 | 0 | 0 |
| csg-cube | 1.43 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.43 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 1.19 | 0 | 0 | 0 | 1 |
| plastic-enclosure | 1.12 | 0 | 0 | 0 | 1 |
| mft-fence-stop | 1.07 | 0 | 0 | 0 | 0 |
| latch-hook | 1.05 | 0 | 0 | 0 | 1 |
| sample-plate | 1.01 | 0 | 1 | 6 | 1 |
| vent-plate | 0.98 | 0 | 0 | 0 | 1 |
| plate | 0.95 | 0 | 1 | 8 | 1 |
| simple-box | 0.89 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.85 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.83 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.72 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.64 | 0 | 1 | 2 | 1 |
| mft-fence-stop-assembly | 0.60 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.54 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.47 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.42 | 0 | 0 | 0 | 0 |

</details>

<details>
<summary>Run 50517147228 — permanent MAIN pipeline, worker and model timings</summary>

Total build pipeline time: **198.52 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 11.64 |
| docker_pull | 10.14 |
| forge_wheel | 11.64 |
| docker_inspect | 0.05 |
| docker_run | 186.87 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **184.42 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `1aa19f04a4dc91f467ee91661abfe588ce02e55c`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 169.22 | passed |
| 2 | 31 | 132.54 | 184.01 | passed |
| 3 | 26 | 132.20 | 168.41 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 50.78 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 35.93 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 32.80 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 24.69 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube-dovetail | 23.01 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 22.17 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 19.64 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 15.56 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 15.37 | 0 | 0 | 0 | 8 |
| guide-rail-square | 14.20 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 13.40 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 12.98 | 0 | 0 | 0 | 0 |
| hub75-screen | 11.68 | 0 | 0 | 0 | 0 |
| latch | 11.17 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 10.50 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 10.31 | 0 | 0 | 0 | 0 |
| hub75-panel | 9.79 | 0 | 1 | 6 | 1 |
| mft-work-surface-assembly | 9.11 | 0 | 0 | 0 | 0 |
| wall-hook | 8.82 | 0 | 1 | 4 | 1 |
| simple-mft | 8.46 | 0 | 1 | 92 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 7.87 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 7.58 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 6.50 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 5.55 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 5.28 | 0 | 1 | 12 | 1 |
| guide-rail-square-jaw | 5.18 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 5.15 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 5.04 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.75 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 4.19 | 0 | 0 | 0 | 8 |
| star-knob | 4.00 | 0 | 1 | 1 | 1 |
| corner-bracket-chamfer | 4.00 | 0 | 1 | 8 | 1 |
| mft-rail-corner-bracket | 3.83 | 0 | 1 | 10 | 1 |
| hub75-frame-coupler-corner-right-tube | 3.21 | 0 | 0 | 0 | 0 |
| busprint-mount | 3.12 | 0 | 1 | 12 | 1 |
| wood-leddisplay-v2 | 3.10 | 0 | 0 | 0 | 11 |
| hub75-frame-coupler-edge | 3.04 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 3.02 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 3.00 | 0 | 1 | 24 | 1 |
| busprint-mount-right-clamp | 2.83 | 0 | 1 | 6 | 1 |
| hub75-tube-clamp | 2.70 | 0 | 1 | 2 | 1 |
| plastic-enclosure-pi | 2.69 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.65 | 0 | 1 | 8 | 1 |
| mounting-rail-m8 | 2.65 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 2.51 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 2.50 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 2.46 | 0 | 1 | 8 | 1 |
| mft-wood-guide-stop-front | 2.42 | 0 | 1 | 6 | 1 |
| mft-cross-rail-259-5 | 2.38 | 0 | 0 | 0 | 0 |
| bolted-flange | 2.32 | 0 | 1 | 14 | 1 |
| hub75-frame-coupler-corner-left-tube | 2.25 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 2.21 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 2.14 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 2.12 | 0 | 1 | 12 | 1 |
| benchdog-clamp | 2.12 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 2.09 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 2.08 | 0 | 0 | 0 | 0 |
| bracket | 2.02 | 0 | 1 | 4 | 1 |
| mft-rail-support-bracket | 1.96 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.90 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left | 1.68 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.60 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-rear | 1.49 | 0 | 1 | 6 | 1 |
| mft-bench-dog-installed | 1.48 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 1.48 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.45 | 0 | 0 | 0 | 0 |
| guide-rail | 1.40 | 0 | 0 | 0 | 0 |
| hinge | 1.33 | 0 | 0 | 0 | 0 |
| csg-cube | 1.31 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 1.04 | 0 | 0 | 0 | 1 |
| plastic-enclosure | 1.02 | 0 | 0 | 0 | 1 |
| vent-plate | 1.00 | 0 | 0 | 0 | 1 |
| sample-plate | 0.99 | 0 | 1 | 6 | 1 |
| latch-hook | 0.97 | 0 | 0 | 0 | 1 |
| plate | 0.89 | 0 | 1 | 8 | 1 |
| mft-fence-stop-assembly | 0.79 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.78 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.74 | 0 | 0 | 0 | 0 |
| simple-box | 0.70 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.62 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.57 | 0 | 1 | 2 | 1 |
| hub75-panel-basic | 0.51 | 0 | 0 | 0 | 1 |
| mft-fence-stop-screw | 0.38 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.33 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 299.15 |
| snapshot | 202 | 0 | 71.92 |
| measure_save | 84 | 0 | 51.98 |
| export_stl | 36 | 0 | 24.65 |
| drawing_artifacts | 4 | 0 | 12.85 |
| baseline_parameter_verification | 81 | 0 | 8.48 |
| load_model | 84 | 0 | 7.75 |
| build_document_reset | 84 | 0 | 1.88 |
| export_step | 84 | 0 | 0.92 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 32.98 |
| file.export | 120 | 25.56 |
| model.faces | 67 | 8.53 |
| file.new | 84 | 1.26 |
| view.pick | 24 | 0.67 |
| appearance.list | 375 | 0.52 |
| parameters.list | 246 | 0.42 |
| document.revision | 168 | 0.29 |
| component.list | 108 | 0.14 |
| assembly.mass_properties | 45 | 0.12 |
| document.inspect | 84 | 0.08 |
| config.activate | 4 | 0.04 |
| explode.show | 24 | 0.02 |
| material.inspect | 22 | 0.02 |
| explode.list | 12 | 0.01 |
| sheet.flat_pattern | 4 | 0.01 |
| config.table | 2 | 0.00 |
| joint.inspect | 1 | 0.00 |

CPU: AMD EPYC 7763 64-Core Processor; affinity: 4; CPU limit: max 100000.


# CAD build verification report

Recorded: 2026-12-19T17:30:52+00:00
Source: `main` / `1aa19f04a4dc91f467ee91661abfe588ce02e55c`
CBPF: `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f` (step0159)
SolidCraft: 0.61.0
Build result: **passed**
Total build pipeline: 198.52 s
CAD build and verification: 184.42 s

GitHub Actions run 50517147228, attempt 1.

This report covers only the selected variants in this attempt. A previous run or an unselected model is not current qualification. Phase and RPC durations are inclusive and can overlap.


</details>
