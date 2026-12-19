# Change 0081 — Benchdog Clamp source construction

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make the physical clamp assembly, rail section and hinge datums understandable.

## Previous situation and problem

Private corner-box helper and repeated placement dimensions obscured the five definitions and six occurrences. Rail and slide dimensions represent distinct interfaces.

## Implemented changes

Moved assembly first, used public Box anchors, shared physical hinge/slot datums and named point-defined rail vertices. Preserved 16 mm span, two 4 mm arms, 0.25 mm eye axial clearance, 0.2 mm diametral pin clearance and original placement compensation.

## Verification method

Compared independent arithmetic for primitive bounds, 20 rail vertices and arm stations over nine states; ran BC-01–BC-05, six-body STEP, eight edits, four edited reopens and original profile.

## Verification results

Arithmetic maximum difference zero at double precision. Full passed in 8.15 s CAD / 23.26 s pipeline; permanent gates passed.

## Deviations and limitations

Reference rail/dog are not a working joint mechanism. Two zero-counter exceptions retained; no functional motion or fit claim. Qualified cylinder cuts retained until public Y-normal face-hole placement is established.

## Conclusion and acceptance

Accepted via [#343](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/343) at `d86aae33dbfb284d806cf03850cad94fed9e22df`. Original geometry, definitions and independent checks unchanged.

## Remaining work

Keep the actual rail and slide dimensions separate and introduce joint functionality only under independent requirements.

## Evidence

Historical runs: [48394102031](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394102031), [48394332855](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394332855), [48394351392](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394351392), [48394336819](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394336819).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0081-benchdog-clamp-datums.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source audit #133 A14; follow-up to the accepted Benchdog Clamp WIP geometry. No new functional design step.

### Objective

Make the five physical definitions and six occurrences understandable from the public assembly build. The slide, two linked hinge arms and pin share the actual rail slot center, hinge axis and axial spans. The dummy rail and dog remain reference parts, not a new working mechanism. Replace the private corner-box helper with public Box anchors. Reuse fixed physical section dimensions and explain their reference frame; preserve the independent 12/7 mm slide and 12.55/8.30 mm rail dimensions rather than conflating them. Keep the two 4 mm arms and 16 mm span, 0.25 mm eye axial clearance, 0.2 mm diametral pin clearance and the original source placement compensation. Keep existing component/occurrence labels and parameter inventory.

### Dependencies and non-scope

Read the mandatory Forge skill, S128 model-authoring guide, Box/Anchor/at contracts and anchor_corner/parametric_bottom_box examples, component/assembly placement and named polygon edge contracts. Existing exact rail section is point-defined; retain one Polygon2D and the three semantic vertex fillets. No private API, added joint, change to fit, reference, tolerance, parameter exposure, process activation, publication or pin. Retain the proven cylindrical hinge cuts until the relevant composed Y-normal face-hole placement is established; do not introduce new geometry to use Hole.

### Acceptance

- Source review: assembly first, no custom corner-box helper, clearly named common rail/hinge datums and physical sizes, compact orientation diagrams, explicit public placement. Preserve source-specific measured stations.
- Independent arithmetic matches every original primitive bound and the 20 rail vertices at all existing test states. Keep five definitions and six closed occurrences, original transforms, contacts, volumes and clearances.
- Full BC-01–BC-05 including eight native edits, four edited reopens, nominal reopen, six independent STEP bodies and full rail profile. Do not remove the two existing zero-counter exceptions or claim functional joint behavior.
- Exact-head full CI before governed merge; inspect permanent DEV gates. Record rejected attempts and any limitations.
