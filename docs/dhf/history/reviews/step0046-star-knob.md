# Step0046 — Star Knob Standard and Luxury

## Objective

Deliver the owner-reviewed tutorial-based knob with independently checked geometry, editable construction and separate Standard and Luxury drawings.

## Previous situation and problem

The supplied screenshots and section drawing required interpretation. The initial exterior profile alone did not represent the finished grip. The CAD interface also limited drill-point construction and semantic fillet selection.

## Implemented changes

Created a revolved blank with finished Ø54 grip, six R17 reliefs at a 39 mm centre radius, R2 shoulder blend, 1 mm lower chamfer and Ø10 × 20 mm blind hole. Standard and Luxury share the blank and grip construction; Luxury adds R2 vertical and crown blends. The models use yellow presentation and separate drawings. Original tutorial assets remain retained.

After separate trials, used dimension-derived seed picks and a second circular fillet pattern. Kept the flat drill floor as an explicit limitation rather than claiming the intended 118-degree point. The owner accepted both variants visually and authorized delivery, with a specific Luxury volume allowance.

## Verification method

Derived independent volumes and geometry from the section, reliefs and blended reference construction. Checked Standard saved edits, the two drawings, actual Luxury STEP and the existing model contracts. Retained the independent Luxury volume, rather than redefining it from candidate measurements.

## Verification results

Initial exterior, relief and revised Standard checkpoints passed; the revised Standard exercised twelve edits (6.52 s CAD). Drawing attachment trials failed before the selected actual-vertex/radial method passed.

| Luxury volume evidence | mm³ |
| --- | ---: |
| Independent reference | 41629.367913 |
| Observed earlier candidate | 41629.299111 |
| Difference | 0.068802 |
| Independently imported actual STEP | 41629.299243 |

The independent STEP measurement supports a real small blend difference rather than a measurement-precision-only explanation. The owner expressly accepted a 0.10 mm³ absolute limit for Luxury; Standard remains 0.05 mm³. Final candidate and both permanent DEV checks passed.

## Deviations and limitations

Saved Luxury edits were not demonstrated. The tutorial video could not be independently inspected during the initial review. The flat floor, numeric selections and provisional blends remain limitations. The result is not manufacturing or exact tutorial equivalence. No controlled performance improvement or final isolated CAD timing is established.

## Conclusion and acceptance

Accepted via [#464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/464) at DEV `08d1d91d9508b38bc34dc4fd961512d46225dfb9`, superseding the earlier review-only [#438](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/438). On 12 December 2026 the owner authorized delivery of both illustrative variants and the specific Luxury deviation. This is not a general relaxation of tolerances.

## Remaining work

Retain the upstream drill-point, edge-selection, revolve and blend requests identified in [Change 0148](../../changes/0148-star-knob-revolved-blank.md). Verify Luxury saved edits independently before claiming equivalent parametric coverage. The tutorial and physical design limitations remain under [#437](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/437).

## Evidence

[Change 0148](../../changes/0148-star-knob-revolved-blank.md); final CI [49020566420](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020566420), permanent ordinary [49020756557](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020756557), independent [49020775093](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020775093) and cleanup [49020758564](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020758564). The merged PR records the explicit acceptance decision and the independent reference limit.

This review was reconstructed on 2026-12-19 from the accepted Change records and original PRs. Selected run metadata was checked against GitHub; detailed historical measurements are from the retained evidence. Historical tests were not rerun. [Source record snapshot](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/d466185417c1631e5f96ccdd83e5633f067c93d7/docs/dhf/changes).
