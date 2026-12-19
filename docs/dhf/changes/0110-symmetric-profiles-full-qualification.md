# Change 0110 — Symmetric profiles and full catalog qualification

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Use public symmetry for exact side trim and logo and establish full catalog compatibility before resuming model work.

## Previous situation and problem

Avoidable manual coordinate reflections obscured symmetric geometry. Only a reduced owner inventory was active on DEV, so complete candidate evidence was needed.

## Implemented changes

Expressed right trim by physical stations and mirrored left across local Y, retaining separate cuts/order. Mirrored lower-left logo face across local X and retained genuine artwork points. Explicitly selected all 33 owners without activating them.

## Verification method

Ran all 52 full CAD cases including internal qualifications against unchanged independent requirements at the existing pin. Checked exact merged source and permanent gates.

## Verification results

52/52 full cases passed in 249.16 s CAD / 263.85 s pipeline. Permanent ordinary and independent checks passed at merged SHA; maintainer approved resuming model creation and separately restoring publication.

## Deviations and limitations

Initial cleanup failed with transient API 503; retry requested in original record. Full trial still exceeded historical 240 s CAD target and is not a controlled optimization. No activation or new live publication in this delivery.

## Conclusion and acceptance

Accepted via [#377](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/377) at `061c9772bd917adeaae3c3182da97092beecaace`. Complete candidate compatibility demonstrated; restoration follows 0111.

## Remaining work

Keep remaining specific source findings separate from new model authoring. Do not equate complete trial with activation or stable promotion.

## Evidence

Historical runs: [48532442568](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48532442568), [48533885362](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48533885362), [48533917972](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48533917972).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0110-symmetric-profiles-full-qualification.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #372, parent #133. Use the supported public reflection operation for the HUB75 panel side trim and Flex Bench Dog logo, preserving exact profiles and feature order. Keep genuine point-defined artwork and independently defined rail reference geometry. Explicitly qualify the complete 33-owner catalog on the current pin; do not activate models, change reference tolerances, publish or promote. Record any failing checks as actual blockers. The independent physical design requests and upstream limitations are not implicit blockers to new model authoring.
