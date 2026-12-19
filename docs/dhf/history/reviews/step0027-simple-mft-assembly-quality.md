# Step0027 — Simple MFT assembly source quality

## Objective

Make the MFT assembly construction understandable and ensure the verification actually checks the installed parts after a root edit.

## Previous situation and problem

The original specification overstated the edited placement and interference coverage. Assembly installation also needed named physical groups and datums.

## Implemented changes

Grouped installation into five construction methods, retained eleven bodies and linked definitions, and added checks of every frame, envelope and complete interference after each of four root edits. Later changes added and refined a stored exploded presentation.

## Verification method

Checked independent original profiles, volumes, bores, logo and all four edited states. Compared the source-only and final candidates. Tested stored view selection, displayed placement and restoration separately from physical geometry.

## Verification results

The source-only candidate took 64.17 s CAD / 75.97 s pipeline; the final took 51.97 / 65.41 s. STEP import changed from 6.86 to 5.23 s and interference observations increased from two to six (1.88 to 4.02 s). Both candidates passed their stated contracts. Later presentation runs passed, including one complete 52-case catalog run; that run is not an isolated MFT measurement.

## Deviations and limitations

Two full candidates were necessary because the coverage gap was found after starting the first. Different runners prevent attributing the shorter time to source changes. The first exploded composition was visually incomplete. Individual edited states were not reopened. No physical manufacturing claim. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for the then eleven-body assembly; the later presentation work was accepted separately. The step did not establish a performance improvement.

## Remaining work

Review update, 19 December 2026: the current DEV 24-body assembly took 84.31 s in run 50465242820 (previous comparable run 84.00 s). Model creation took 28.42 s; focused checks 41.28 s, including a historical STEP import of 21.48 s; five interference calls totalled 11.65 s. The sole root edit changes guide length 800→820→800 mm, yet the tests repeat fixed worktop, rail, bracket and fence checks. These are current observations, not the original step's timings. The wooden fence remains in draft PR #537, not DEV. Integrate the intended design through normal gates first, then justify each repeated assembly check and the historical STEP import against independent requirements. Profile construction separately. No speedup or retirement of verification is accepted by this review.

## Evidence

Accepted on DEV on 2026-12-09; #284, Change 0054, PR #285.

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Source only | 47fabb3 / [48313864462](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48313864462) | Four edits passed | 64.17 | 75.97 |
| Final | 207d171b / [48314313135](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48314313135) | Four edits, added pose and clearance checks passed | 51.97 | 65.41 |
| DEV primary | 48314675656 | Pages tests passed, no automatic CAD owner | — | — |
| DEV qualification | 48314693016 | Pages tests passed, no automatic CAD owner | — | — |
| Cleanup | 48314679995 | Passed | — | — |

| Operation | Source-only seconds | Final seconds |
| --- | ---: | ---: |
| Four native parameter changes | 24.38 | 19.17 |
| Original STEP import | 6.86 | 5.23 |
| 32 face observations | 2.84 | 2.23 |
| Interference (2 / 6 observations) | 1.88 | 4.02 |

| PR | Exact full run | CAD / pipeline (s) | Permanent full run | CAD / pipeline (s) |
| --- | --- | ---: | --- | ---: |
| #390 | 48573477837 | 46.93 / 58.20 | 48575105929 | 52.94 / 66.53 |
| #391 | 48575867248 | 63.31 / 81.41 | 48576492316 (52 cases) | 431.08 / 442.62 |
| #395 | 48581037223 | 44.59 / 60.27 | 48581491049 | 53.37 / 68.63 |
| #396 | 48582297251 | 48.87 / 60.26 | 48582771403 | 67.38 / 79.70 |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0027-simple-mft-assembly-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
