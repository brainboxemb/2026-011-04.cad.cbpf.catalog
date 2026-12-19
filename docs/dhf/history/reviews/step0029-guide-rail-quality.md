# Step0029 — Guide Rail profile quality

## Objective

Give each guide rail profile a clear source owner and strengthen its independent cross-section checks.

## Previous situation and problem

Active geometry still depended on historical SCPF data. The MFT guide centering should use the rail's own physical width rather than a duplicate.

## Implemented changes

Moved the original point-defined sections to the active CBPF profile module. Retained all 59/99 unique vertices, section areas, material and symmetric extrusion. Used the rail-owned Festool width in the consuming MFT.

## Verification method

Ran both rail variants and the MFT assembly, checking the original length edits, independent geometry, section faces and placement.

## Verification results

Three cases and ten edits passed in 68.41 s CAD / 79.41 s pipeline. Festool took 2.24 s, Makita 3.88 s and the MFT assembly 67.70 s. The batch was dominated by the assembly.

## Deviations and limitations

Boundary checks at edited lengths do not establish all saved reopens or physical rail fit. A requirement cross-reference needed correction in the retrospective; the executed test already used the intended check. No controlled speedup. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for source ownership and independent profile evidence.

## Remaining work

Keep the point-defined profiles under their actual owner. Investigate assembly costs instead of optimizing already short individual rail builds.

## Evidence

Accepted on DEV on 2026-12-09; #291, Change 0056, PR #292.

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Full | 78c68528 / [48320904882](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48320904882) | Three cases, ten edits passed | 68.41 | 79.41 |
| DEV primary | 48321353821 | Passed | — | — |
| DEV qualification | 48321383937 | Passed | — | — |
| Cleanup | 48321358504 | Passed | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0029-guide-rail-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
