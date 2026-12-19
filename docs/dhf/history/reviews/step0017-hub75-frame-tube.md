# Step0017 — HUB75 Frame Tube verification specification

## Objective

Document and independently verify the purchased 10 mm frame tube without changing its construction.

## Previous situation and problem

The retained source description referred to an earlier construction. The current model uses one annular sketch and extrusion.

## Implemented changes

Documented 10 mm outside diameter, 8 mm bore, 360 mm nominal length and area 9π mm². The existing test reads independent YAML dimensions and limits. Both profiles select the same test.

## Verification method

Ran three length edits with independent annular volume and clear-bore checks. Checked the source description against the active model.

## Verification results

Regression CAD/pipeline: 1.51/12.66 s. Full: 1.19/15.11 s. Both passed all three edits; parameter-change calls totalled 0.05/0.04 s.

## Deviations and limitations

No edited reopen, independent STEP or physical material/fit check. The two profiles execute equivalent work; the timing difference is not evidence of a speedup. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for documentation and verification. The existing simple annular construction was retained.

## Remaining work

Do not replace the extrusion solely to shorten the code. Review a proposed Tube operation against independent geometry and measured edit costs, as later evaluated in step0032.

## Evidence

Accepted on DEV on 2026-12-09. Issue #248, Change 0043, PR #249.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Regression | 5072f6e4 / [48278829391](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278829391) | Passed, 1 test, 3 edits | 1.51 s | 12.66 s | 23 s |
| Full | 4db87f56 / [48278998894](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278998894) | Passed, same checks | 1.19 s | 15.11 s | 23 s |
| Merge policy | [48279158866](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279158866) | Passed | — | — | — |
| DEV build | [48279207099](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279207099) | Passed | — | — | — |
| DEV qualification | [48279225211](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279225211) | Passed | — | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0017-hub75-frame-tube.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
