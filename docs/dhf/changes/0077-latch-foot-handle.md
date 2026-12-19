# Change 0077 — Latch mounting foot and handle

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Describe mounting foot and handle blanks by actual physical datums.

## Previous situation and problem

Repeated absolute stations and unclear fold directions obscured the relationship between mounting, pivot and spring features.

## Implemented changes

Named 43 × 16.5 mm foot dimensions, hinge stations, mounting-hole offset/pitch and handle cutouts. Used four explicit foot and two handle folds, source diagrams and Axis.Z underside drill. Retained measured front taper and original combined flat cut.

## Verification method

Checked original operation sequence and independent LA-01–LA-05, eight-body STEP, four developments and saved reopen.

## Verification results

Full passed in 13.26 s CAD / 27.86 s pipeline. Permanent DEV checks passed. Original independent geometry, material and references unchanged.

## Deviations and limitations

Face-relative flat sheet hole placement and mixed-sketch pattern were not demonstrated at S128; retained qualified methods. The front taper is a measured source station, not an independently specified formed dimension.

## Conclusion and acceptance

Accepted via [#337](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/337) at `eacbe4c357d34ca9d947b2f12824b41650da5777`. Readability improvement without changed geometry.

## Remaining work

Do not split existing physical cuts solely to introduce a pattern; track missing public capabilities separately.

## Evidence

Historical runs: [48389530137](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48389530137), [48389975479](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48389975479), [48389997676](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48389997676), [48389980045](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48389980045).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0077-latch-foot-handle.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #329, source review #133; follow-up to step0023.

### Design intent

The fixed purchased latch has a 43 x 16.5 mm mounting foot with front and rear hinge tabs and two Ø4.2 mm mounting holes at 14 mm pitch. The handle is a 16.5 mm folded channel with two side cheeks, six pivot holes and one spring opening. Use the actual physical datums and named dimensions for the closed blank profiles and their fold lines; explain the fixed web and bend directions with small source diagrams. The retained production source defines foot start 15.5 mm, length 43 mm, width 16.5 mm, first hole offset 23 mm, pitch 14 mm and diameter 4.2 mm. Keep the exact front taper station as a documented measured source value because the independent formed taper dimension is not established.

### API review and scope

Read the Forge model-authoring skill, pinned S128 model-authoring guide, path and fold contracts/examples, counterbore-hole, hole-on, hole-at and sketch linear-pattern records. Use Axis.Z for the underside drill; the positive principal axis is already supported. Face-relative placement on a flat sheet body has not been demonstrated by the pinned hole-on contract; retain the qualified fixed entry rather than invent a face workaround. Keep the combined flat cut with several distinct holes: the S128 linear sketch pattern contract rejects mixed sketches, and fixed symmetric holes do not justify splitting the cut merely to introduce a pattern.

Keep a single closed blank profile for each sheet, fixed web witness and existing fold sequence. No private API, arbitrary point transformations, new dimensions exposed, or altered geometry.

### Acceptance

Full existing LA-01–LA-05, independent original STEP, three rigid groups/eight bodies, four developments, no editable inputs. All references, expectations, tolerances, material, pin and process flags unchanged. Source review confirms each repeated station is expressed from a physical datum or retained measured value and every fold remains the original operation.
