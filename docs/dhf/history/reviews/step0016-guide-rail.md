# Step0016 — Guide Rail verification specification

## Objective

Make the Festool and Makita rail profiles and editable length verification independently understandable.

## Previous situation and problem

The existing source polygons and length checks needed a clear independent section-area and dimensional contract.

## Implemented changes

Documented the two profile sources and reused nominal YAML dimensions, volumes, bounds and presentation requirements in the length tests. Preserved the original polygons and symmetric extrusion.

## Verification method

Calculated section area from the source coordinates independently. Checked 400, 1000 and 600 mm lengths for both profiles using the existing volume and envelope checks.

## Verification results

Festool: 59 points, 446.7737 mm², 184.2 × 10.5 mm. Makita: 99 points, 461.2817955 mm², 182.5 × 10.28 mm. At 600 mm both calculated volumes match YAML. Regression and full passed six edits: 2.01/2.21 s CAD and 19.35/17.05 s pipeline.

## Deviations and limitations

No manufacturer certification or physical fit was established. Bounds and volume do not prove every vertex at edited lengths; edited save/reopen is not asserted. Different runners do not establish a speedup. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026. No geometry change or reactivation of the parked owner.

## Remaining work

Keep the original section data and independent area calculation. Require physical rail measurements for fit claims, and saved edited-state evidence before claiming persistence.

## Evidence

Accepted on DEV on 2026-12-09. Issue #245, Change 0042, PR #246.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Regression | c55f5c23 / [48277671257](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277671257) | Passed, 2 tests, 6 edits | 2.01 s | 19.35 s | 36 s |
| Full | faf94291 / [48277868370](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277868370) | Passed, same checks | 2.21 s | 17.05 s | 29 s |
| Merge policy | [48278047183](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278047183) | Passed | — | — | — |
| DEV build | [48278076949](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278076949) | Passed | — | — | — |
| DEV qualification | [48278097157](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278097157) | Passed | — | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0016-guide-rail.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
