# Step0033 — Free tube clamp source quality

## Objective

Make the male and female Free clamp source follow the actual physical construction steps.

## Previous situation and problem

The ring, receiving slot, entry chamfer and dovetail corrections were difficult to follow. Some public API limitations still prevented a simpler equivalent construction.

## Implemented changes

Separated the female ring, slide back, stopped receiving slot and entry chamfer; separated the male dovetail and flank corrections. Preserved feature order and the two public inputs. Later follow-ups used physical part names, local slot construction and a dimension-driven male Path2D.

## Verification method

Ran both clamp variants with four saved edits each and original STEP comparisons, plus the affected frame cases. Checked each follow-up against the independent geometry rather than changing the reference.

## Verification results

The follow-up local female slot candidate passed both Free clamps and five frame cases in run 48390860969 (101.14 s CAD / 113.90 s pipeline). The later male contour change passed in run 48392631113.

## Deviations and limitations

Ring replacement and numeric entry-edge picks remained unresolved upstream. Separate full candidates repeated affected frame work; their scopes do not establish a controlled performance gain. No new physical fit proof. Active labor was not separately measured.

## Conclusion and acceptance

Accepted the source improvements on DEV on 9 December 2026. Retained geometry and independent references, not a blanket claim that all source deficiencies were resolved.

## Remaining work

Keep CBPF #791 and #752 separate. Before further source edits, check the available public construction and edge selection APIs; qualify affected frame consumers only for the accepted final source.

## Evidence

Accepted on DEV on 2026-12-09; #302, #133 A03/A11, Change 0060, PR #308.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | 6eb72b7593bcf1777b399d14a24c5b916648be51 / [48337787988](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48337787988) | Seven cases, eight clamp edits passed |
| DEV primary | 85590db2fe0513e90e39fed978037a814a7e980e / 48338389841 | Passed; no model owners selected |
| DEV impacted qualification | 48338418189 | Passed; no model owners selected |
| Branch cleanup | 48338394273 | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0033-clamp-source-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
