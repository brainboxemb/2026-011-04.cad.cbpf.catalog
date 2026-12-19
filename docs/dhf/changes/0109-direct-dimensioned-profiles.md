# Change 0109 — Direct dimensioned profiles

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Replace avoidable dimension-driven coordinate polygons with direct public CAD operations.

## Previous situation and problem

Existing rectangular blank, Wall Hook outline/window and V2 mitred glazing used point lists even though physical dimensions could express them directly.

## Implemented changes

Used moved Rectangle2D at fixed corner, directional rounded Path2D for Wall Hook and local mitred Path2D for V2 strip. Preserved extrusion frames, feature order, radius positions and references. No new helper lists.

## Verification method

Independent ordered-vertex comparison of four profiles (4, 9, 3 and 4 vertices). Ran sheet bracket, Wall Hook and V2 full checks including reference, drawing, bend/allowance and edited states.

## Verification results

Three full cases, 59 edits and seven V2 edited reopens passed in 61.30 s CAD / 73.46 s pipeline. Exact PR merged.

## Deviations and limitations

Symbolic arithmetic alone is not CAD proof. The original record does not list exact permanent gate IDs; the available run list labels qualification with a preceding source SHA, so exact permanent acceptance is not independently asserted here. No performance gain demonstrated.

## Conclusion and acceptance

Accepted source integration through [#376](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/376) at `9e98719794ba19261527ee5715f1df7e28237a6a`. Subsequent full-catalog Change 0110 provides broader exact candidate evidence.

## Remaining work

Use direct dimensioned primitives where appropriate; retain true point-defined geometry and verify exact permanent evidence when needed.

## Evidence

Historical runs: [48531440257](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48531440257).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0109-direct-dimensioned-profiles.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #372, parent #133. Replace avoidable dimension-driven coordinate polygons in Sheet Metal Bracket, Wall Hook and the Wood LED Display V2 glazing strip with direct public CBPF operations. Preserve nominal geometry, parameter values, associations, drawing/assembly checks, references and existing tolerances. No physical design change, activation, publication, MAIN, pin or performance-policy changes.

### Design and dependencies

- Sheet blank is a rectangle with fixed lower-left XY datum. A centered Rectangle2D moved by half the width/depth expresses the same rectangle and keeps the existing flange/hem cardinal skin selections.
- Wall Hook outer profile consists of the wall rib, one diagonal reinforcement, short tip, crossbar and upright. Use a single directional Path2D and a rounded triangular window Path2D; leave extrusion direction, fillet, holes, appearance and drawing unchanged.
- Wood Display V2 glazing strip is a trapezoid with two 45-degree mitres. Use a single local Path2D (base length, diagonal rise/inset, upper length, closure) and retain original XZ frame and signed extrusion.
- Read actual owner sources and verification specifications, pinned CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17 authoring guide and Rectangle2D, move2d, Path2D, Start, directional/LineBy/LineTo/Close, sheet_metal, flange, hem and Sketch/extrude contracts. Public wildcard import convention for changed modeling sources. Local symbolic algebra checked ordered vertices for all four profiles (4, 9, 3, 4), including the triangular corner radii; all match the old expressions exactly. This is not SolidCraft geometry proof.

### Checkpoints

1. Change only the three model source files; no helper element lists or new model roots.
2. Explicit full qualification of sheet-metal-bracket, wall-hook, wood-leddisplay-v2. Preserve 20 sheet edits/restore including thickness reopen and flat bend checks; 11 Wall Hook edits and drawing; 28 V2 edits and seven edited reopens with all assembly and retained reference evidence. Stop and investigate any regression, never relax criteria.
3. Record the previous two Flex Bench Dog changes' exact acceptance results, and update the existing audit/live plan, distinguishing true release blockers from deferred design/performance work. Permanent DEV remains restricted to Bolted Flange.
4. Integrate with /merge only on exact successful evidence and check permanent DEV qualification and cleanup.
