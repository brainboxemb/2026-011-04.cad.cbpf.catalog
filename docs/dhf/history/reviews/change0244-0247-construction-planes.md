# Changes 0244–0247 — Construction-plane simplification

Date: 2026-12-21. Status: accepted on DEV; MAIN promotion pending.

## Objective and outcome
Remove construction planes used only to position a sketch. Preserve all independent geometry, parameters and existing functional references. No new milestone, CBPF pin, runtime or CI policy changes.

| Change | PR | Accepted DEV revision | Candidate run | Permanent DEV build | Independent verification |
| --- | --- | --- | --- | --- | --- |
| 0244 MFT | #651 | fcc631b3 | 50769524491 | 50770099035 | 50770182161 |
| 0245 Square sketch frames | #653 | 86cf472f | 50770268651 | 50770825084 | 50770910668 |
| 0247 Square diagonal ribs | #657 | cde07aba | 50783561745 | 50784449842 | 50784482727 |
| 0246 HUB75 | #655 | 7a45e733 | 50784560443 | 50785144047 (attempt 2) | 50785167978 |

All listed acceptance runs passed. Earlier MFT focused run 50769014244 passed. Earlier HUB75 candidate 50771014839 passed before synchronization with accepted Square changes; exact final candidate reran all 15 targets.

## Geometry and command evidence
MFT worktop 1→0 construction planes; four full affected targets passed. Square assembly 17→4→0, base 8→2→0, jaw 9→2→0. All three Square targets and two rail dependencies passed; ten saved-edit calls across Square targets. All 13 published HUB75 product replays have zero construction-plane commands; two additional qualification-only variants passed. HUB75 couplers previously used 2–4 planes each and display frame variants used 12 each. Twenty-one saved-edit calls passed in the full HUB75 run.

The Square retains its exact rounded/beveled rib section. A standard YZ sketch, symmetric extrusion and associative solid rotation/placement replace the rotated plane. Candidate command counts for assembly/base/jaw changed from 251/122/100 to 252/124/102; counts can vary with replay context. No reduction in total commands or execution time is claimed. Functional mirror and draft references elsewhere remain.

## Measured build evidence
Times are actual reported pipeline/CAD seconds, not labor or queue duration.

| Candidate | Pipeline | CAD | Targets |
| --- | ---: | ---: | ---: |
| 50769524491 MFT | 63.92 | 46.08 | 4 |
| 50770268651 Square frames | 66.36 | 48.22 | 5 |
| 50783561745 Square ribs | 69.37 | 56.07 | 5 |
| 50784560443 HUB75 | 89.84 | 71.01 | 15 |
| 50785144047 attempt 2 DEV | 58.15 | 41.96 | 15 |
| 50785167978 independent DEV | 102.09 | 87.67 | 15 |

The first ordinary HUB75 DEV run passed CAD but failed dispatching Pages with GitHub HTTP 500. One failed-job retry recovered. Pages 50785868551, trusted publication 50786013927 and deployment 50786102821 succeeded. No expectation or tolerance changes. Physical print/fit remains untested.

## Upstream decision
CBPF #1154 accepted authoring guidance, permanent DEV 50771562367. Research #1155 / 50776417216 passed five focused tests, confirming SolidCraft 0.61.0 rejects symbolic sketch direction vectors. Research closed without merging. No product API change required; issue #1153 closed.

## Closure
Catalog issues #650, #652, #654 and #656 closed. Stable promotion must use the existing complete verification and publication gates. No unrelated MFT support or NRK draft work is included.
