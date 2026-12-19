# Step0032 — Frame tube primitive review

## Objective

Evaluate whether the public Tube primitive is a better construction for the purchased 10 mm frame tube.

## Previous situation and problem

The existing two-circle sketch and extrusion were simple and verified. Tube offered a shorter source expression but used cylinder and shell operations.

## Implemented changes

Built a Tube candidate with the same 10 mm diameter, 1 mm wall and symbolic length, then retained the original annular extrusion after comparing results.

## Verification method

Ran three independent length edits and the existing annular geometry checks on the historical, candidate and final retained construction.

## Verification results

Historical annular: 1.19 s CAD / 15.11 s pipeline, parameter changes 0.04 s. Tube: 2.56 / 14.80 s, changes 0.71 s. Final annular: 1.25 / 14.87 s, changes 0.04 s. All passed.

## Deviations and limitations

Runner CPU models differed. The observed edit-time difference is a reason for caution, not a controlled slowdown factor. No failed geometry test or new physical reference. Active labor was not separately measured.

## Conclusion and acceptance

Accepted the decision to retain the annular extrusion on DEV on 9 December 2026. The Tube candidate was not adopted.

## Remaining work

Track more efficient Tube lowering or shell implementation in CBPF #793. Do not change a clear model solely to reduce source line count.

## Evidence

Accepted retention decision on DEV, 2026-12-09; #299, Change 0059, PR #300.

| Gate | Exact revision / run | CAD seconds | Pipeline seconds | Three parameter edits seconds |
| --- | --- | ---: | ---: | ---: |
| Historical annular | 4db87f56 / 48278998894 | 1.19 | 15.11 | 0.04 |
| Tube candidate | 8687efab / 48329162206 | 2.56 | 14.80 | 0.71 |
| Final annular | f38636be / [48329617996](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48329617996) | 1.25 | 14.87 | 0.04 |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0032-frame-tube-primitive.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
