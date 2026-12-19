# Change 0141 — Revolved stepped locators (diagnostic)

| Field | Value |
| --- | --- |
| Status | Research completed; closed unmerged |

## Objective

Evaluate a single revolved stepped locator instead of two coaxial cylinders and join.

## Previous situation and problem

Locator pad and pin can be expressed in one radial section, but Center and Edge/Corner use different overlaps.

## Implemented changes

Used one positioned XY additive revolve per station with R4.7 pad to Y=2.4 and R1.05 pin to Y=4.4. Preserved Center zero overlap and Edge/Corner 0.05 mm overlap; retained other features and intended operation witnesses.

## Verification method

Ran same 25-case scope as screw-seat diagnostic, retaining 19 STEP comparisons and 42 edits; compared measured CAD batch times.

## Verification results

All 25 full cases and original checks passed. CAD 143.51 s versus 115.46 s for previous construction on a different host.

## Deviations and limitations

All individual model durations increased including unrelated phases, so cause unclear. No speedup or slowdown attribution; no production adoption.

## Conclusion and acceptance

Research [#425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/425) closed unmerged. Geometry equivalent in tested states, timing ambiguous.

## Remaining work

Resolve timing on one host under 0143 before deciding whether to adopt.

## Evidence

Historical runs: [48889550867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889550867), [48890596522](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890596522).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0141-coupler-revolved-locators-diagnostic.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Status: diagnostic, #415; never merge this branch. Current DEV base `e5026b3cab2d4b29d1f8a7240ae6d934fb383267`. Transfer exact C1 source/command witness blobs from `1caaad5881e5144b4efd624364a9a91fc9bfdd66` and compare against that successful 25-case diagnostic. CBPF S139 / SolidCraft 0.61.0 unchanged.

### Design intent
A stepped locator consists of R4.7 pad ending at Y=2.4 mm and an R1.05 pin extending to Y=4.4 mm, at the established XZ bushing datum. Center starts the pad at Y=0; Edge/Corner at Y=-0.05 mm, preserving their overlap. A single dimension-driven XY radial profile and direct additive revolve around Axis.Y per station replace the existing two coaxial cylinders and subsequent tool placement/join. Keep the existing mounting seat, reference pattern, clearance, parameter and mirror order. No independent geometry, reference, tolerance, variant, or upstream pin change.

### Checkpoints
1. Same full 25-case diagnostic inventory as C1, no new public variants; keep the exact C1 screw and rear hole changes.
2. Center/Edge add two revolved locator features; Corner adds one. Center solid.cylinder count decreases from four to two (remaining bushing clearance cylinders); all other existing counts preserved except the intended revolves.
3. All 19 independent STEP comparisons and 42 parameter edits, every variant and consumer must pass unchanged. Check nominal/edited geometry and actual CAD history. Compare CAD timing and per-case timing versus C1, no causal speedup claim without controlled repeated measurements. Do not merge this diagnostic.
