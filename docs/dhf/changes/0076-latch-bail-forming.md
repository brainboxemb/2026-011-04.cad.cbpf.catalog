# Change 0076 — Latch bail forming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Derive the pull-bail flat blank and bend stations from physical formed dimensions.

## Previous situation and problem

Absolute developed stations hid the relationship between the 2 mm sheet, opposing 25-degree bends and pivot location.

## Implemented changes

Expressed three folds per side with the original fixed web, order, angles and flip flags. Used R1, K=0.40 and the source-derived 1.3 mm offset. Retained 23.5 mm overall width and 33.5 mm pin station.

## Verification method

Independently derived offset, straight lengths and neutral-axis allowance from retained latch.json; checked all six folds, four sheet developments, eight bodies, original STEP and reopen.

## Verification results

Inner/outer fold stations 34.37743338823081/37.35211495915475 mm and developed pin station 42.16287547531802 mm reproduced within 1.5e-14 mm. Full passed in 13.01 s CAD / 31.89 s pipeline; permanent gates passed.

## Deviations and limitations

The 1.3 mm offset is inferred from retained source, not a separately measured or owner-specified physical dimension. No new physical forming or fatigue proof. No controlled timing comparison.

## Conclusion and acceptance

Accepted via [#336](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/336) at `a916c88d46007edb408fcfdce634d3be9e961d78`. Original geometry and checks retained.

## Remaining work

Keep the locking spring API issue separate; maintain independently verified bend dimensions.

## Evidence

Historical runs: [48388555814](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48388555814), [48388819896](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48388819896), [48388839018](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48388839018), [48388826991](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48388826991).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0076-latch-bail-forming.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #329, source review #133; follow-up to step0023. No new functional step.

### Design intent and source evidence

The 2 mm pull-bail blank has a fixed central web and two symmetric pivot ears. On each ear, two opposite 25-degree bends form a 1.3 mm offset; a 90-degree bend raises the arm. Keep the 23.5 mm overall width, 33.5 mm pin station, R1 inside bends and K=0.40. Reconstruct the design dimensions from the retained latch.json flat blank and Fold7–Fold12 rather than treating absolute stations as inputs. The 1.3 mm offset is inferred from exact retained geometry, not a new measured or approved physical part dimension.

For the opposing 25-degree bends the two radii along the same sheet face sum to 2R+t. Offset = (2R+t)(1-cos(a)) + straight*sin(a), and formed axial length = (2R+t)sin(a) + straight*cos(a). Flat bend allowance = a*(R+Kt), angle in radians. The first 90-degree bend gives outer radius R+t. These relations reproduce the retained inner/outer fold stations 34.37743338823081/37.35211495915475 mm and developed pin station 42.16287547531802 mm within 1.5e-14 mm. The straight length before the two-step offset is 16.5+6.3 mm. Keep the existing fixed point and fold order.

### API and implementation

Read the mandatory Forge authoring skill and the pinned S128 model-authoring guide, fold.yml, contour-flange.yml, path.yml, sheet_fold and path_mixed examples. Fold accepts a fixed line (two points) or an exact standalone Sketch.line. A full fixed blank is retained; no private open-chain transform or unqualified mirror mechanism. Define the three actual fold operations once per physical side; the opposite ear reverses line direction to keep the web and fold-side semantics. No tuple interpreter. Explain the flat blank and formed section in source; keep fixed dimensions uppercase, no new inputs.

### Acceptance

- Independent arithmetic reproduces the retained flat stations, widths and fold directions. Preserve the original six folds and four sheet developments.
- Full existing LA-01–LA-05, eight physical bodies, three rigid groups, material, independent STEP and saved reopen. No tolerance, reference, pin, process or geometry changes.
- Exact-head PR and permanent DEV checks; no changes to the locking spring API gap or other unrelated parts.
