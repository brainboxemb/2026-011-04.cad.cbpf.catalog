# Step0036 — HUB75 coupler source quality

## Objective

Make the coupler family use clear physical names and share only genuinely common rail and receiver geometry.

## Previous situation and problem

Common interfaces lived under the Edge owner, physical roles were obscured by class names, and a boolean dispatch and unused fit argument complicated construction.

## Implemented changes

Renamed four coupler classes and twelve rail/receiver entries, moved shared interface geometry into tube_interfaces.py, and retained Edge reinforcement and Corner clearance in their respective owners. Added physical section diagrams.

## Verification method

Checked live imports and the independent expectations and ran the full affected coupler and assembly inventory. Preserved geometry, parameters, tolerances and references.

## Verification results

Full CAD build and verification took 134.00 s; pipeline 145.35 s, with three workers and six SolidCraft process starts. A scan of 61 other active model files found no obsolete imports. Permanent DEV selected no parked CAD owners.

## Deviations and limitations

A connector limit and JavaScript syntax error interrupted preparation. Shared mounting dimensions still depended on Center/Edge modules; tangent geometry and numeric edge picks remained. No demonstrated speedup. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 as a source-ownership improvement, not completion of all coupler source quality work.

## Remaining work

Review the remaining shared dimensions in their own owner. Retain the proven tangent profiles and track public edge selection through CBPF #752.

## Evidence

Accepted on DEV on 2026-12-09; #310, #133, Change 0063, PR #311.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | f3ee0356 / [48341120482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48341120482) | 15 cases, 21 edits passed |
| DEV primary | 48341844824 | Passed; no model owners selected |
| DEV impacted | 48341875733 | Passed; no model owners selected |
| Cleanup | 48341850049 | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0036-coupler-source-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
