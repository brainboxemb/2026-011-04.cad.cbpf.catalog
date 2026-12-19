# Step0042 — Wall Hook rounded window

## Objective

Replace numeric edge selection for the Wall Hook window with a dimensioned rounded sketch.

## Previous situation and problem

The triangular window used three numeric solid-edge picks, obscuring its intended corner geometry.

## Implemented changes

Used public Polygon2D vertex radii before the cut. Retained the outer fillet/chamfer, access bore, countersinks and drawing. Updated the operation witness to one solid fillet and three sketch fillets.

## Verification method

Checked nominal production STEP, nine existing hole edits and radius 2→1.8→2 mm; independently derived upper arc centres, radius, sweep and axial extent.

## Verification results

All 11 edits passed in 19.35 s CAD / 30.12 s pipeline. The nominal reference remained unchanged.

## Deviations and limitations

Permanent DEV did not rebuild the parked owner. This is evidence for the tested radii and nominal shape, not every possible input or a controlled speedup. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026. The public sketch expresses the intended rounded window without numeric picks.

## Remaining work

Retain the independent arc and bore checks. Assess any new radius range or drawing change under its own requirements.

## Evidence

Accepted on DEV on 2026-12-09; #133, Change 0069, PR [#323](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/323).

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | ca5c292d / [48365191014](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365191014) | 1 cases, 11 edits passed |
| DEV primary | [48365896664](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365896664) | Passed |
| DEV impacted | [48365915176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365915176) | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0042-wall-hook-rounded-window.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
