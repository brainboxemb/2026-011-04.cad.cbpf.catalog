# Change 0143 — Paired coupler locator timing (diagnostic)

| Field | Value |
| --- | --- |
| Status | Research completed; closed unmerged |

## Objective

Determine whether the locator construction has a material performance penalty under equivalent same-host conditions.

## Previous situation and problem

Separate-host results 115.46 versus 143.51 s also affected unrelated phases and could not isolate locator cost.

## Implemented changes

Ran exact two-cylinder A and revolved B source trees in A/B/B/A order on one Ubuntu host with same warmed image, three workers and full independent verification.

## Verification method

Required 25 full cases, 19 STEP comparisons and 42 edits in each trial and checked exact source, image, inventory and host identity.

## Verification results

| Trial | CAD (s) | Pipeline (s) |
| --- | ---: | ---: |
| A1 | 140.58 | 153.34 |
| B2 | 136.52 | 143.35 |
| B3 | 133.48 | 140.21 |
| A4 | 136.08 | 142.83 |
| A mean | 138.33 | 148.08 |
| B mean | 135.00 | 141.78 |

All four trials passed. Worker-sum creation 156.26→151.17 s, edits 32.59→29.12 s, snapshots 26.60→27.10 s.

## Deviations and limitations

Worker sums overlap. The 2.4% CAD reduction is modest relative to trial spread, not guaranteed speedup. Earlier cross-host slowdown did not repeat.

## Conclusion and acceptance

Research [#427](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/427) closed unmerged. Evidence supports no demonstrated material regression; simpler source adopted separately in 0144.

## Remaining work

Retain paired raw evidence and do not merge temporary workflow.

## Evidence

Historical runs: [48891541800](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48891541800).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0143-coupler-locator-paired-diagnostic.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Refs #415 and 0139/0141. Never merge. A is exact C1 `1caaad5881e5144b4efd624364a9a91fc9bfdd66` (two-cylinder locators); B is exact C2 `f69a94dde2a9c514afbc59cf4aac2e678507a4ed` (revolved locators). Both already passed full 25-case proof. Separate EPYC 9V74 hosts measured 115.46 versus 143.51 s CAD batch; unrelated phases also increased, so attribution is uncertain.

Reuse the historical paired diagnostic approach on one Ubuntu Actions host: warm the same pinned runtime image, run A/B/B/A with the exact source trees and ordinary full CAD checks for the same two owners, 25 cases, 19 references, 42 edits and three workers. Check all source identities, successful evidence, equal inventories, runtime image and host environment before comparison. Preserve raw performance/host/plan receipts and per-trial results. Compare mean CAD wall time, model creation, parameter edits and snapshots; per-model/phase sums overlap across workers. No change to source geometry, existing checks, tolerance, pin, production workflow or published inventory. If inconclusive, retain the two-cylinder locator construction.
