# Change 0067 — Coupler model imports and Corner contour

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Clarify coupler and frame imports and correct invalid parametric corner tangent geometry.

## Previous situation and problem

Historical Small/Large contours inherited negative tangent lengths from the original OpenSCAD/SolidCraft design. Public rounded paths exposed invalid domains. Short imports and physical contour names were also needed.

## Implemented changes

Accepted short imports separately. Following the maintainer's design decision, bounded inner radii by actual arm spans and neighboring outer radii with a provisional 0.25 mm straight tangent margin; retained outer radii. Applied public Path2D radii to Center, Edge and both Corner hands. Edge uses a complete symmetric path rather than a half-profile mirror seam. Independently replayed the corrected original design before updating affected edit expectations. Removed temporary test hooks; retained standalone replay utility.

## Verification method

Ran four plain and four historical patterned size members with independent original-source replays for all 24 edit states. Medium nominal references unchanged. Then ran exact full coupler/frame inventory and reconciled frame imports.

## Verification results

Plain and patterned replay states passed after correcting the Center replay's constrained rectangle coordinates. Import PR #319: 15 cases/21 edits, 102.75 s CAD / 117.95 s pipeline. Radius PR #320: 15/21, 101.18 / 118.40 s. Frame import PR #321: 8/11, 88.33 / 105.55 s. Permanent gates passed.

## Deviations and limitations

Initial radius experiment failed Small on both Corner hands; initial Edge mirrored path failed Small, and a Center independent replay used stale corner coordinates. Those failures were resolved in the accepted discrete states. Continuous ranges and manufacturing fit are unproved. The 0.25 mm margin is an implementation choice recorded in #12, not a public input. Different scopes/runners do not establish a performance trend.

## Conclusion and acceptance

Accepted through [#319](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/319), [#320](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/320), [#321](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/321); final frame import revision `562b0c9bb5ae7b56e29ef4762b31f0d064f31eeb`. The approved radius correction changes affected Small/Large design expectations; it is not merely a geometry-preserving refactor.

## Remaining work

Keep original independent references and corrected replay inputs separate from candidate measurements; settle numeric rail-entry selections independently.

## Evidence

Historical runs: [48347709402](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48347709402), [48347987724](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48347987724), [48352264623](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48352264623), [48352627995](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48352627995), [48353256852](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48353256852), [48353980793](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48353980793), [48354452407](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48354452407), [48362932854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48362932854), [48363714192](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48363714192), [48363736577](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48363736577). See the [accepted delivery review](../history/reviews/step0040-coupler-model-source.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0067-step0040-coupler-model-source.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0040; #318, #133; related #11 and #12. Base DEV ab3d2577, CBPF S128.

Use the existing execution.import_paths (models/**/cbpf), unique reusable
module names, module-qualified dimensions and the public CBPF wildcard
import in authoring sources. Preserve independent geometry, public variant
IDs, parameters, materials and tolerances. Rename vague contour functions
by their physical role, document the actual contour and separate build
stages. Compare against Center's existing named construction.

First qualify the import and naming changes on the ten coupler and five
frame cases. Separately evaluate public Path2D radius syntax with the
existing radii. #12 documents negative tangent lengths in Small/Large:
a radius correction would change the design and needs independent approval.
Do not merge a failing radius experiment or replace independent references.
No new generic CAD API, runtime path configuration, activation or publication.
