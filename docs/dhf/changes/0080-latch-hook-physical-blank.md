# Change 0080 — Latch hook blank

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Derive the keeper blank from mounting, tangent and bend dimensions.

## Previous situation and problem

Absolute profile coordinates obscured the 24 mm width, mounting lobes and formed tip geometry.

## Implemented changes

Constructed six-vertex local Path2D with two R5 radii, mounting dimensions, separate blank, hole and fold operations. Derived fold and developed tip positions from physical geometry; retained 15.3 mm neck start and original 138.7667505744678-degree bend angle.

## Verification method

Independent tangent and bend arithmetic against hook.json; full LH-01–LH-05, original STEP, native history, hole centers, material and nominal reopen.

## Verification results

Tangent agrees within 4e-15 mm; outer radius 4.1 mm, fold X=15.9 mm, neutral allowance 7.217371335658224 mm, developed end 28.14928735268115 mm. Full passed in 1.28 s CAD / 15.62 s pipeline; permanent gates passed.

## Deviations and limitations

Retained source angle and neck station are not newly specified requirements. No manufacturing or physical strength proof. Parked owner not automatically rerun.

## Conclusion and acceptance

Accepted via [#342](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/342) at `cc53e52c237cb4b0dfeb311a3cebb26cdd0f978f`. Original reference and tolerances retained.

## Remaining work

Retain separate independent design/reference evidence when future dimensions change.

## Evidence

Historical runs: [48393399446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48393399446), [48393610889](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48393610889), [48393631631](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48393631631), [48393614878](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48393614878).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0080-latch-hook-physical-blank.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source review #133 A12; step0022 follow-up. No new milestone.

### Design intent

The fixed keeper has a 24 mm mounting width, two R5 lobes concentric with mounting holes (14 mm pitch, 5 mm from the front), and a 15 mm wide neck. The straight transition from the lobes to the neck is tangent. The single fold has a 20 mm outer projection, 10.5 mm height, 2 mm thickness, inside R2.1, K=0.44 and the original measured 138.7667505744678-degree fold angle. Use these physical dimensions to derive the flat blank. Preserve the actual 15.3 mm neck start and original fold angle; do not infer a new design requirement.

### Construction

Read the mandatory Forge skill, pinned S128 model-authoring guide, Path2D and native corner radius, fold and extrude contracts/examples, actual source and independent hook.json, README and STEP verification. The desired sketch consists of a six-corner profile with two R5 tangent fillets. Derive the theoretical sharp corners from the known circle and tangent to the neck start. Use the same dimensions for mounting hole placement. Derive fold X from the formed outer projection and outer bend radius. Derive developed tip X from the formed height, straight tip length and neutral-axis bend allowance. Keep original one base, one pre-fold physical cut and one fold. Use plain English source comments and a small plan/side view.

### Acceptance

- Analytic tangent, bend and tip reconstruction matches the retained source coordinates and original outer/inner tip geometry within 1e-10 mm. No substituted approximate arcs or extra features.
- Full independent LH-01–LH-05, original STEP, native history, hole centers, material and nominal reopen. No change to references, acceptance, parameters, pin, process flags or publication.
- If the native corner radius is not equivalent, retain exact source and document the cause rather than alter the design.
