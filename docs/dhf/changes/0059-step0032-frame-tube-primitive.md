# Change 0059 — Frame tube public primitive review

Step0032, #299, #133 A07. Reserved on DEV e2e22238bfedd619803c812f200556a0eb9c2cc4; S128.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Evaluate public Tube construction for the purchased round frame tube.

## Previous situation and problem

Existing two circles and one extrusion were clear; Tube offered shorter authoring but introduced cylinder and shell.

## Implemented changes

Built standalone Tube candidate with same 10 mm diameter, 1 mm wall, centered X-axis and one symbolic length. Changed only intentional command witness; restored original source and YAML byte-for-byte after review.

## Verification method

Ran original annular, Tube and restored annular with same three length edits and independent bore, volume, bounds and material checks.

## Verification results

All passed. Historical annular 1.19 s CAD / 15.11 s pipeline, edit time 0.04 s; Tube 2.56 / 14.80 s, edits 0.71 s; restored annular 1.25 / 14.87 s, edits 0.04 s.

## Deviations and limitations

Different runner CPU models prevent controlled slowdown factor. Observed edit cost and already simple source justify caution, not a causal benchmark. No consumer expansion because no production geometry change.

## Conclusion and acceptance

Retention decision accepted through [PR #300](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/300). Tube candidate was not adopted; existing extrusion remains.

## Remaining work

Track efficient Tube lowering or shell optimization under CBPF #793; adopt only with equivalent evidence.

## Evidence

Historical runs: [48278998894](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278998894), [48329162206](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48329162206), [48329617996](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48329617996). See the [accepted delivery review](../history/reviews/step0032-frame-tube-primitive.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/b2437a0fca83d9dcddab47ef646480becc3dd70a/docs/dhf/changes/0059-step0032-frame-tube-primitive.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Assess the public Tube helper for the purchased round HUB75 frame tube.
The existing two concentric circles extruded once are clear and efficient;
the alternative explicitly expresses a hollow round section, but uses
a native cylinder and shell.

### Acceptance

- Preserve nominal 360 mm length, centered X-axis, outer R5, inner R4,
  open bore, aluminium and exactly one editable length. Retain all
  independent geometry assertions, three native edits 300/500/360 and
  tolerances. Change command contract only for the intentional construction.
- First qualify actual standalone component and review operation cost.
  Adopt only if correct, maintainable and no material performance penalty.
  Different CI hosts are observational, not a controlled speed benchmark.
- If adopted, qualify the actual five display frame variants (including
  both internal patterned cases); retain assembly reference and edit
  contracts. If rejected, retain existing one-extrusion source and
  document the rationale. No pin, process flag or publication change.

### Checkpoints

Reserve; standalone candidate; review geometry and performance;
actual consumer qualification if accepted; integration and retrospective.
