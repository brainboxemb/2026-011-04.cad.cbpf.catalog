# Change 0082 — Basic plate authoring

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Clarify Sample Plate physical dimensions and name the Vent Plate cut pattern source.

## Previous situation and problem

Mounting offset and boss diameter were conflated; the Vent Plate inferred the pattern source from current body.

## Implemented changes

Separated the 12 mm mounting offset and 24 mm boss diameter and retained three demonstration sketches. Passed the original Vent Plate cut explicitly to the rectangular pattern. Reviewed and retained Bracket, MFT insert and Plastic Enclosure construction for documented reasons.

## Verification method

Ran original Sample Plate five edits, STEP and drawing and Vent Plate sixteen edits with nominal reopen. Checked unchanged profile extents and command history.

## Verification results

Two owners and 21 edits passed in 6.55 s CAD / 19.79 s pipeline; permanent checks passed.

## Deviations and limitations

Compound plate/boss exact face selection does not establish a safe through-all replacement. Bracket XZ side-face association remains unqualified; enclosure #210 deferred. No source changes manufactured for already adequate models.

## Conclusion and acceptance

Accepted via [#344](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/344) at `d1130bcf65b8bdfc42d2936fd6a59b576dfe11c2`. Existing geometry and verification retained.

## Remaining work

Use explicit pattern operands and independent physical dimensions; revisit API gaps only with actual design evidence.

## Evidence

Historical runs: [48394683576](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394683576), [48394918627](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394918627), [48394936470](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394936470), [48394924007](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48394924007).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0082-basic-plate-authoring.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source audit #133 A15; follow-up to the accepted Sample Plate and Vent Plate owners. No new milestone.

### Design intent

Sample Plate demonstrates three sketches, rounded corners, two mounting holes, one native cut pattern, a central raised boss and a drawing. The mounting centers are 12 mm from the plate ends; the 24 mm boss diameter is a separate dimension. Name these design dimensions independently and make the three-sketch sequence explicit. Retain the central bore's qualified finite cut from the boss top: the S128 exact face selector requires one planar normal match, while the finished plate and boss have two upward faces. The bounded through-all datum contract does not establish this compound union case. Do not remove the demonstration sketches or replace them with a different native history.

Vent Plate has one rectangular through cut repeated as a grid. Pass the original cut tool explicitly to rectangular_pattern rather than relying on inference from the current body. Preserve count/pitch and the first opening's left/front edge datum.

### API and retained models

Read the mandatory Forge skill, pinned S128 model-authoring guide, shape-rectangular-pattern, extrude-sketch, body.face, sketch and Hole.on contracts and examples. Bracket keeps two exact through-all Hole.at operations: XZ extrusion side-face association remains unqualified (CBPF #302). The MFT corner insert already uses semantic edge selection, one exact diagonal notch contour and public mirrored lips/lugs; retain rather than manufacture a source change. Plastic Enclosure #210 is explicitly deferred by maintainer; fixed XY positions match the independent production contract, while the floor and rim already follow the saved shell edits.

### Acceptance

Full Sample Plate SP-01–SP-07 (three sketches, five edits, original STEP and drawing PDF/PNG) and Vent Plate VP-01–VP-05 (sixteen edits, nominal reopen). No changes to geometry, parameter inventory, reference, acceptance, pin, process or publication. Record source dispositions separately from qualification. Governed integration only after full exact-head checks.
