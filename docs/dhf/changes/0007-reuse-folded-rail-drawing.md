# Reuse the independent folded rail drawing (issue #10)

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Reuse the independently qualified folded rail section and openings in its owning component and both actual corner consumers.

## Previous situation and problem

Standalone and corner rails repeated dense sampling of the same known section; assembly already used direct verification.

## Implemented changes

Moved finished-section/opening oracle to component owner. Reused for 250 mm standalone and 150 mm corner rails, including explicit-repeat baseline and length-driven historical subset/additional stations 112.5 and 137.5 mm. Consolidated corner placement/geometry helper.

## Verification method

Full seven affected cases including Simple MFT, original immutable STEP, all edits/reopens and independent volume deltas; retain bracket/insert sampled comparisons.

## Verification results

First 47892393975 passed seven cases; standalone length-driven 30.95 s, explicit-repeat 25.20 s, explicit corner 13.01 s with two sampled calls 6.76 s. Length-driven corner still had four sampled calls; extended independent coverage and exact #122 47892929439 passed, then permanent DEV passed.

## Deviations and limitations

Initial timings identify remaining work, not a controlled comparison. No exact final phase timings recovered. Explicit-repeat diagnostic cases were later retired separately; no test removal in this delivery.

## Conclusion and acceptance

Accepted #122 at 8affd60e58ff723dc7e4031d7b77028384d87caf.

## Remaining work

Retain independent component drawing and historical subset evidence; separate diagnostic-case retirement.

## Evidence

Historical runs: [47889348500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47889348500), [47892393975](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47892393975), [47892929439](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47892929439), [47893449804](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47893449804), [47893469192](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47893469192).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0007-reuse-folded-rail-drawing.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

Move the finished-section and complete opening-boundary oracle qualified in #121 to its component owner. The Simple MFT assembly retains all three world placements, the historical left seed discrepancy and the real-observation mutation check. Reuse the drawing for the 250 mm standalone rail and the two explicit 150 mm corner rails. The explicit-repeat saved baseline is verified before editing, with the original immutable STEP blob; all existing edit and reopen checks remain. For the length-driven rail, independently prove both full geometries, the exact two added stations and their volume delta. Retain the corner bracket and insert sampled checks, including the approved driver clearance discrepancy. No model geometry, STEP bytes or tolerance changes.

Baseline evidence: DEV c6a52e6f full run 47889348500: standalone length-driven sampled comparison 20.51 s; explicit-repeat 17.47 s; corner four sampled calls 36.67 s. Candidate must remove the two standalone and two corner rail sampled calls, preserve remaining checks, and requalify all affected owners including Simple MFT. Timing is runner dependent.
