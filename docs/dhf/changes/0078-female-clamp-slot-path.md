# Change 0078 — Female clamp receiving-slot profile

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Construct the receiving slot in its own local sketch frame.

## Previous situation and problem

Shifting every vertex in a list obscured the 5.8 mm mouth, lands, flanks, depth and rear datum.

## Implemented changes

Used connected eight-vertex Path2D with eight R0.15 corners and one symbolic sketch move. Retained 0.75 mm flank run, 0.7 mm land including extension, 1.75 mm depth, 1 mm end stop and original cut/chamfer order.

## Verification method

Compared theoretical vertices and placement, then ran two Free clamps and five frame cases including eight saved edits and original independent references.

## Verification results

Seven cases and eight edits passed in 101.14 s CAD / 113.90 s pipeline. Exact candidate and permanent gates passed.

## Deviations and limitations

Numeric entry chamfer picks and common ring retained due to #752 and #791. No physical fit or controlled speed gain. Permanent gates do not constitute new full CAD builds of parked owners.

## Conclusion and acceptance

Accepted via [#339](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/339) at `5d20c88c3b7136f04d0c1d8e6057ad82f89643ce`. Local construction expresses identical geometry.

## Remaining work

Keep independent fit requirements and unresolved public API issues separate.

## Evidence

Historical runs: [48390860969](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48390860969), [48391388909](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48391388909), [48391418877](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48391418877), [48391392253](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48391392253).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0078-female-clamp-slot-path.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source review #133; follow-up to step0033 and Change 0074.

### Mechanical design

The receiving slot has a 5.8 mm mouth, two 0.5 mm lands, opposed 45-degree flanks and a 1.75 mm depth. The section includes the 0.2 mm entry extension and eight R0.15 corners. The slot is positioned from the rear dovetail datum and cut along the tube direction, leaving the 1 mm end stop. Construct this section in its own local frame and move the completed sketch entity to the datum. Do not shift every vertex in a list comprehension.

### Public API and scope

Read the mandatory Forge model-authoring skill and the pinned S128 Path2D, Polygon2D and move2d records, path_elements.py, parameter_path_radius example and contour transformation tests. Path2D supports relative lines, corner radii at theoretical vertices and closed contours; Shape2D.move inside an active sketch retains symbolic offsets. Use the existing relative segments and move once, no new API or helper. Use named physical dimensions and a short cross-section diagram. Keep the existing entry chamfer picks pending CBPF #752 and the common ring pending CBPF #791.

### Acceptance

The eight local theoretical vertices, all corner radii, plane, translation, extrusion, stop and feature order must remain identical. Keep both Free variants and all five two-panel frame cases in full qualification. Preserve all independent references, eight saved parameter edits, expected native geometry and assembly identities. No new parameter, design, pin, process or publication change. If the public move/rounded path combination cannot preserve these checks, retain the accepted original and document the limitation rather than weakening verification.
