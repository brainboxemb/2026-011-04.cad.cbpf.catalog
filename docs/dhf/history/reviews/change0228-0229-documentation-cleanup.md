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
