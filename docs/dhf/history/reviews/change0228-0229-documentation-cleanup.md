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

Ordinary DEV CAD elapsed decreased by 12.6%; full DEV increased by 14.3% on separate shared runners. Seven scheduling hints remained missing, and worker 3 was the critical full worker in 0229. These observations are not evidence of a causal performance change. No performance optimization was part of this delivery. Both MAIN promotion candidates reused the original independent DEV evidence, not a new independent full run. The permanent checks selected the full inventory because the shared CI module changed.

## Deviations and limitations

- 0228's initial retired-path scan found 34 obsolete links in 22 files. A partial fix still failed; a superseded candidate was cancelled. The final candidate passed.
- 0229's first model link check failed on five links, and a second run caught the remaining Sheet Metal Bracket link. All were corrected before integration.
- One publication request (50515249718) was rejected because MAIN advanced while the trusted writer was running. A subsequent exact publication succeeded. This failed request is retained in the evidence.
- All current model Markdown paths were checked for local file existence. External URLs, heading anchors and every historical prose statement were not independently validated. This is not a physical fit or manufacture approval.
- Active labor time is unknown. Workflow wall times and parallel operations overlap; do not sum them.

## Conclusion and acceptance

Change 0228 is accepted on MAIN and published. Change 0229 is accepted on DEV with ordinary and full independent verification and exact DEV publication. MAIN promotion #620 passed the candidate and merged at `1aa19f04a4dc91f467ee91661abfe588ce02e55c`; permanent MAIN verification and publication remain pending.

## Remaining work

Complete the exact Change 0229 MAIN gate and publication. Continue the existing engineering backlog separately. No additional documentation architecture or cleanup milestone is required.

## Evidence

- [Change 0228](../../changes/0228-documentation-ownership.md), [DEV PR #617](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/617), [MAIN PR #618](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/618).
- [Change 0229](../../changes/0229-model-documentation-cleanup.md), [DEV PR #619](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/619), [MAIN PR #620](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/620).
- Pre-cleanup source: `2ca360f851de7b5ed39226dc66d00d81ae472ac2`; 0228 DEV: `cb81c1e8c97f588560c657d264c3910e989c7af5`; 0228 MAIN: `df2b3f8cb97b5360ea2f45b3a94c0701b07d8849`; 0229 DEV: `941d81bda8695070c358f1f436c1fe7e2b131783`.
- [Verified MAIN receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a1b7eda6eb96d3b33fffff27547ebffe95fdbd34/publication-receipt.json), [verified DEV receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a1b7eda6eb96d3b33fffff27547ebffe95fdbd34/dev/publication-receipt.json), [deployment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50516065149).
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
