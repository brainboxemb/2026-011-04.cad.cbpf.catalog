# Step0028 — MFT corner subassembly quality

## Objective

Make the MFT rail corner subassembly use explicit installation datums and verify linked components after edits.

## Previous situation and problem

The four-body corner's placement calculations and shared rail dimensions needed clearer ownership. The original comparison remained necessary for independent geometry evidence.

## Implemented changes

Kept a compact assembly build with shared rail width and named bracket, insert and rail datums. Added checks of every frame, envelope and complete interference at each edit.

## Verification method

Ran three root edits, selected edited reopen, linked-definition checks and independent reference comparisons with unchanged tolerances.

## Verification results

The full candidate passed in 13.62 s CAD / 27.06 s pipeline. Two sampled comparisons took 5.47 s, parameter changes 1.54 s, six interference observations 0.83 s and STEP import 0.58 s.

## Deviations and limitations

Comparison costs dominate the recorded direct calls. The localized proof did not yet justify removing the sampled comparison. No controlled performance gain or physical corner fit was established. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for the original four-body contract. No activation or new reference.

## Remaining work

Establish equivalent independent localized difference evidence before removing expensive comparisons. Measure per-operation cost under comparable conditions.

## Evidence

Accepted on DEV on 2026-12-09; #288, Change 0055, PR #289.

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Full | 8feef49b / [48317793778](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48317793778) | Three edits and selected edited reopen passed | 13.62 | 27.06 |
| DEV primary | 48318089024 | Passed | — | — |
| DEV qualification | 48318104716 | Passed | — | — |
| Cleanup | 48318093575 | Passed | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0028-mft-corner-assembly-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
