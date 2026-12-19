# Change 0139 — Revolved coupler mounting seats (diagnostic)

| Field | Value |
| --- | --- |
| Status | Research completed; closed unmerged |

## Objective

Evaluate one stepped revolved cut instead of three coaxial mounting holes per station.

## Previous situation and problem

Front tube recess, screw passage and rear relief form one stepped radial profile. Rear reference holes were already proved separately.

## Implemented changes

Used one positioned XY subtractive revolve about Y at each actual station. Kept 0.9 mm deep R4.7 recess, screw radius and 0.2 mm rear relief adding 0.4 mm radial. Replaced 6 holes with 2 revolves for Center/Edge and 3 with 1 for each Corner; locators unchanged.

## Verification method

Same full 25-case diagnostic inventory as 0136 with original 19 STEP comparisons, 42 edits and all independent limits.

## Verification results

309 build tests, 25 cases, 19 references and 42 edits passed. CAD 115.46 s / pipeline 130.51 s versus previous 122.43 / 138.24 s.

## Deviations and limitations

Separate runners both EPYC 9V74 are not controlled same-host comparison. No adopted production change or locator conclusion.

## Conclusion and acceptance

Research [#422](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/422) closed unmerged. Geometry proof supports normal adoption under 0140.

## Remaining work

Transfer only exact proven source and command changes; investigate locators independently.

## Evidence

Historical runs: [48848776650](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48848776650), [48889550867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889550867).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0139-coupler-revolved-mounting-seats-diagnostic.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Status: diagnostic, #415; never merge this branch. Based on Stage B accepted DEV `1cb22786ff24250295e1e7c599400460f6d554d6`. CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. No geometry, parameter, independent reference, tolerance, publication or pin changes.

### Design and source review
A panel screw passes through the base from Y=0 to Y=-base_depth_mm. At the panel datum the screw tube recess radius is 4.7 mm for 0.9 mm depth. The middle screw passage uses screw_d_mm/2; the rear relief radius adds 0.4 mm and is 0.2 mm deep. The Small/Medium/Large base thicknesses 2/3/4 mm keep these sections disjoint. Replace the three existing coaxial holes with one closed dimension-driven XY radial section at each actual XZ station and one direct subtractive revolve around Axis.Y. Retain the mounting station datums, order relative to locators, and all locator and reference features. Read the pinned authoring guide and Hole, Hole composition, revolve, Plane.move and positioned revolve example. No transformed cutter, hidden backend command or new CAD API.

### Checkpoints
1. Reuse the same 25-case scope as diagnostic #417, restoring its temporary internal case declarations only on this branch. Keep ten public variants and five consumer cases unchanged.
2. Compare the candidate to exact Stage B diagnostic `c3b1a3b705f9615bb0e4f0bee0cba10dd69a3d58` (run 48848776650). All full independent geometry, STEP and size/fit edits must pass without any relaxation. Preserve all unrelated command witnesses. Expected mounting operation change: 6 holes -> 2 revolves on Center/Edge; 3 -> 1 on each Corner. Reference-hole revolve counts remain additive to these counts.
3. Record per-case timing and CPU, no causal speedup claim across different runners. Investigate actual failures, do not relax requirements. Separate locator experiment only after assessing this result. No MAIN/DEV integration or new public products from this diagnostic.
