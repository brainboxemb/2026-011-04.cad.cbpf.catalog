# Change 0079 — Male clamp dovetail profile

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Express the male dovetail and flank corrections in their physical local section.

## Previous situation and problem

Vertex transformations and duplicate correction geometry made the 12 mm head, 10.8 mm neck and groove sections difficult to follow.

## Implemented changes

Used dimension-driven 14-vertex Path2D, one symbolic move and one four-vertex flank profile reflected across local X for the second cut. Preserved 2.05 mm depth, 0.4 mm groove bottoms, 0.2 mm straight tip bevels and original lower/upper cut order.

## Verification method

Compared all nominal and four edited section states independently; ran both Free clamps and five frame cases with eight saved edits and two independent clamp STEP comparisons.

## Verification results

Vertex agreement within 1.78e-15 mm. Seven cases passed in 95.36 s CAD / 107.63 s pipeline. Permanent gates passed.

## Deviations and limitations

Independent reflection is not an associative pattern. No new physical fit or controlled speed comparison. Curved ring and female entry chamfer gaps remain.

## Conclusion and acceptance

Accepted via [#341](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/341) at `2885882c9605f4ec753921edc9f26417d1adae10`. Geometry and existing checks unchanged.

## Remaining work

Keep straight bevels distinct from fillets; address #791 and #752 separately.

## Evidence

Historical runs: [48392631113](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48392631113), [48393166791](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48393166791), [48393185067](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48393185067), [48393171464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48393171464).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0079-male-clamp-dovetail-path.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source review #133 A11; follow-up to step0033 and Changes 0074/0078.

### Mechanical design

The male clamp has a 12 mm head, 10.8 mm neck, 2.05 mm depth, two 0.4 mm flat groove bottoms and 0.2 mm straight tip bevels. A complete XZ section joins the ring web. Two separate 45-degree flank cuts reproduce the retained source correction. Define the section at the dovetail datum, with local X=0 at the ring datum and negative X toward the head; place the complete profile once. Define the upper flank correction once and reflect its lower counterpart about local Axis.X. Do not transform individual vertices or replace the straight tip bevels by radius fillets.

### API and implementation

Read the mandatory Forge skill, pinned S128 model-authoring guide, Path2D, move2d, contour mirror/copy and extrude contracts, path_elements.py and contour_copy_mirror example. A contour mirror in the active sketch is a public independent reflection, not an associative native pattern. Keep two distinct cuts and their original lower/upper order. Keep the symbolic web overlap and datum; do not introduce new exposed dimensions.

### Acceptance

- Compare the 14 theoretical section vertices and both four-vertex correction contours with the retained original at nominal and all existing edited states, preserving the straight bevels and groove geometry.
- Full qualification of both Free clamps and all five declared frame cases, including eight saved-model parameter edits and original independent STEP comparisons. No changes to geometry, verification expectations, references, materials, variant IDs, pin, process flags or publication.
- Review actual source and full exact-head results before governed merge; record permanent DEV results. Keep curved ring #791 and female chamfer #752 upstream gaps separate.
