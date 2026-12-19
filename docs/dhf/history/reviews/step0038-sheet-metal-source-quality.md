# Step0038 — Sheet-metal source quality

## Objective

Replace coordinate-picked sheet-metal edges with public semantic selections while preserving the original folded geometry.

## Previous situation and problem

The Sheet Metal Bracket used fixed flange and hem edge picks. The mounting rail also needed clearer documentation of its fold datum and pattern initialization.

## Implemented changes

Used public TOP+FRONT/BACK, TOP+RIGHT and TOP+LEFT selection. Added rail section diagrams and documented the positive initial pattern count; retained the fixed-direction fold datum and executable rail source.

## Verification method

Ran five cases: 20 bracket edits and 37 rail/assembly edits. Retained independent nominal STEP, thickness reopen, bend and affected assembly checks.

## Verification results

All 57 edits passed in 87.01 s CAD / 98.19 s pipeline. No non-comment rail source lines changed.

## Deviations and limitations

No new library capability or controlled performance measurement. Permanent DEV did not repeat the parked-owner CAD cases. Manufacturing unfold requirements were not expanded. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for semantic selection and source clarity with unchanged physical evidence.

## Remaining work

Use semantic selections where the public contract supports them. Revisit the fixed fold datum only when equivalent independent geometry and edit evidence are available.

## Evidence

Accepted on DEV on 2026-12-09; #133, Change 0065, PR [#315](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/315).

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | 1d2d0635 / [48344272212](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344272212) | 5 cases, 57 edits passed |
| DEV primary | [48344878820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344878820) | Passed |
| DEV impacted | [48344900420](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344900420) | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0038-sheet-metal-source-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
