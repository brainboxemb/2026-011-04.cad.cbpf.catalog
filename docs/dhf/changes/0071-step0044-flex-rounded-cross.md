# Change 0071 — Flex Bench Dog rounded cross

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Express the four reentrant cross corners in the sketch without changing the existing slot roof.

## Previous situation and problem

Numeric cut-generated edge picks obscured the cross rounding; a separate head chamfer selection experiment was also proposed.

## Implemented changes

Used four concave sketch radii and retained the 16 mm depth, Z=-4 flat roof, exterior geometry, six parameters, configuration and nominal STEP. Rejected ambiguous TOP head selection and restored accepted head chamfer selection.

## Verification method

Ran actual Flex Bench Dog and its Installed Simple MFT consumer. Checked ten dimension edits, two configuration changes, saved Installed behavior, independent volume/logo and four assembly edits.

## Verification results

Initial full failed because TOP expected one exact top face. Final exact full passed both cases, ten dimension edits, two configuration edits and four assembly edits in 54.98 s CAD / 69.77 s pipeline. Permanent ordinary and independent gates and cleanup passed.

## Deviations and limitations

The initial error concerned head selection, not concave sketch rounding. Rounded upper termination is a different physical design and was not adopted. Historical draft #328 remains rejected/unmerged; no strength or speedup demonstrated.

## Conclusion and acceptance

Accepted via [#327](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/327) at `1ef116cea31957ba16379d4f901fa5469c2bc979`. Current cross rounding at this revision accepted; upper-root redesign not accepted.

## Remaining work

Retain original independent STEP and separate upstream #752/issue #260 physical design investigation from this equivalence change.

## Evidence

Historical runs: [48377301400](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48377301400), [48377737491](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48377737491), [48379538772](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48379538772), [48379559667](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48379559667), [48379544059](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48379544059). See [issue #260](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/260) and [#327](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/327) for acceptance and deferred work.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0071-step0044-flex-rounded-cross.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0044; #260, #133 A04. Base 1a965714b83c9446920ee3a631a6239150ea8ccb, CBPF S128.

### Objective

First qualify the geometry-preserving part of the maintainer's proposed slot redesign: radius on the four reentrant XY polygon corners before extrusion and subtraction, not four numeric solid-edge picks after cutting. Evaluate semantic TOP selection for the head chamfer independently of the new slot roof. Keep the 16 mm slot depth and highest cut point Z=-4, all exterior dimensions, logo, Free/Installed rule, and six parameters. The proposed rounded upper termination changes geometry and remains a separate diagnostic pending independent design evidence and acceptance; do not modify the nominal STEP or numerical expectations in this equivalence step.

### Acceptance

- Public CBPF syntax only, one rounded cross extrusion, same native cut; verify native sketch fillet witness in place of solid fillet.
- Existing independent nominal Free STEP, 10 individual dimension edit/restore states and Installed enable/save/reopen/disable with independent volume and logo checks. Include every actual consumer if present; owner dependencies must be reviewed.
- No relaxation of tolerances or changes to configuration, pin, process or publication. If the reentrant sketch geometry does not pass, retain the accepted model and identify the specific gap rather than hiding numeric picks or changing the design.
- Full exact qualification, permanent gates, separate retrospective. A later rounded root candidate must derive its own independent geometry; no claim that equivalent cross rounding proves rounded root geometry or strength.

Declared downstream consumer: Simple MFT Assembly, whose Installed dog uses this reusable definition. Explicitly include it in full work-branch qualification; no changed assembly expectations.
