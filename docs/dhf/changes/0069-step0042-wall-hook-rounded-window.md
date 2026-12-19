# Change 0069 — Wall Hook rounded window

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Replace numeric edge picks with a dimensioned rounded window sketch.

## Previous situation and problem

The triangular window used three numeric solid-edge selections instead of defining intended corner radii in its profile.

## Implemented changes

Used public Polygon2D vertex radii before the through cut; retained outer fillet/chamfer, countersinks, access bore and drawing. Updated intentional command witness to one solid fillet and three sketch fillets.

## Verification method

Checked nominal independent STEP, original nine screw edits and 2→1.8→2 mm radius edits. Independently derived upper arc centres, radius, sweep and axial extent; lower arc excluded from this specific observation due to possible access-bore intersection.

## Verification results

All eleven edits passed in 19.35 s CAD / 30.12 s pipeline. Original nominal reference retained and permanent gates passed.

## Deviations and limitations

Permanent DEV did not rerun parked model. Evidence covers tested radii, not arbitrary inputs, all drawing dimensions or controlled speedup.

## Conclusion and acceptance

Accepted via [#323](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/323) at `a17f64f38b8014eed0d9ed179b724dcb1e625df8`. No product or tolerance change.

## Remaining work

Retain independent arc/bore checks; qualify new radius domains separately.

## Evidence

Historical runs: [48365191014](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365191014), [48365896664](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365896664), [48365915176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365915176). See the [accepted delivery review](../history/reviews/step0042-wall-hook-rounded-window.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0069-step0042-wall-hook-rounded-window.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0042; #133 A04. Base DEV 562b0c9bb5ae7b56e29ef4762b31f0d064f31eeb; CBPF S128.

### Objective

Evaluate the actual Wall Hook triangular window using public Polygon2D corner radii before the through cut, instead of resolving three solid edge locations with num(). The cut profile is constant along Y, so the intended three rounded vertices are physically the same as the existing axial fillets. Keep the outer profile fillet, front/back chamfer, tool bore, countersinks, component and drawing unchanged. Add source diagrams showing the XZ outline, window and access axis.

### Qualification

1. Confirm S128 public Polygon2D (x, y, radius) syntax from examples/parameter_polygon_radius/model.py and actual Wall Hook geometry.
2. Keep the existing independent nominal STEP, volumes, bounds, cylinder expectations and all nine screw edits. Only the implementation command count may change from two solid fillets to one solid fillet and three sketch fillets.
3. Add a changed-radius and restored-radius check (1.8 and 2 mm). Independently compute upper two window arc centers, Y interval and sweep from the triangle geometry, excluding the lower arc potentially intersected by the access bore. Both edits must regenerate a closed body; restored nominal also matches the existing full geometry and bores.
4. Full Wall Hook qualification including drawing exports. If independent nominal geometry fails or the symbolic window radius fails, retain original accepted design; report the actual blocker rather than adjusting tolerances.
5. Exact-head green CI, merge policy and permanent gates. No changed product design, reference, tolerances, parameter inventory, runtime or activation.
