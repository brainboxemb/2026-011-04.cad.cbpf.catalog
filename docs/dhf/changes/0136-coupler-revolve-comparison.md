# Change 0136 — Coupler revolved-profile comparison

| Field | Value |
| --- | --- |
| Status | Research completed; closed unmerged |

## Objective

Compare equivalent rear tapered-hole constructions at actual coupler scale.

## Previous situation and problem

Stacked cylindrical and conical cuts may be more expensive than one dimension-driven radial cut; earlier S139 observations were not an equivalent baseline.

## Implemented changes

Stage A selected ten ordinary and ten temporary patterned standalone cases plus five display frames. Stage B replaced only rear reference-hole sources with positioned XY revolved cuts about Y, retaining exact patterns, plain controls and all independent geometry.

## Verification method

Ran identical full 25-case inventory, original reference/edit checks and intentional command witness changes with the same toolchain; measured actual per-case durations and host identity.

## Verification results

Both stages passed 309 build tests and 25 cases. CAD 165.50→122.43 s; pipeline 177.01→138.24 s. Patterned Center 38.23→24.15 s; Edge 24.90→17.15 s; Corner L 11.95→7.53 s, R 16.09→10.75 s; patterned frame rail 52.79→39.73 s, receiver 30.21→27.38 s.

## Deviations and limitations

Baseline EPYC 7763 and candidate EPYC 9V74 differ. No controlled causal speedup. Initial B commit conflicted with unrelated MFT integration; identical candidate scope recreated on current DEV.

## Conclusion and acceptance

Research [#416](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/416) / [#417](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/417) closed unmerged. Maintainer approved source adoption; normal production transfer in 0137.

## Remaining work

Keep temporary patterned diagnostic cases out of permanent inventory. Mounting seats/locators separate.

## Evidence

Historical runs: [48847777823](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48847777823), [48848776650](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48848776650).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0136-coupler-revolve-comparison.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Issue #415. Independent diagnostic on S139 DEV `a4ba8459b17ab1061321df5b056b274dc8884da1`, CBPF `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Maintainer requested evaluating whether the stacked coaxial coupler features and patterned tapered bores can be faster as revolved profiles. Geometry-equivalent comparison only, not a physical redesign. Keep actual published models and references intact; do not merge this diagnostic.

### Ordered checkpoints

1. Baseline: select the existing ten plain models and the ten retained patterned standalone sources/contracts as internal qualifications (no additional public variants), plus the existing five display-frame cases. Full identical proof. Use the existing scheduling/verification configuration. Record the runner and per-case timings. The full S139 pin candidate 48840328234 is an earlier observation: Center plain 9.15 s, Edge plain 9.91 s, two patterned display assemblies 44.67 / 41.57 s, not a controlled baseline for this reduced scope.
2. Change only the rear reference bores: one positioned XY radial profile, one subtractive revolve about Y per seed, preserve straight and tapered blind section, rear depth and the existing four Center / three Edge / two Corner rectangular patterns, their count, pitch, lanes, reversal and handedness. Source contracts: S139 features.revolve, features.shape-rectangular-pattern and primitives2d.path; the positioned revolve test proves saved placement edits. Compare the same 25-case full scope and preserve original references and edit tolerances. Adjust only explicit expected command counts for replaced operations. Require one closed body per standalone part and exact geometry/reference equivalence. Retain the plain cases as unchanged negative controls.
3. Separately assess the three coaxial mounting Hole operations (front tube seat, screw passage, rear relief) and two stacked locator cylinders. Use exact stepped radial profiles, preserve different locator overlap for Center versus Edge/Corner. Do not mix with the tapered-hole experiment when comparing timing. Retain other cylinders, markings, lofts and placement.
4. Record measured per-case and phase durations, command counts, actual runner identity, complete reference/parameter verification and any errors. Claim a speedup only with sufficient comparable evidence. If further acceptance is justified, transfer only the winning construction to a fresh DEV-based change and independently qualify actual consumers. No new public API or framework.
