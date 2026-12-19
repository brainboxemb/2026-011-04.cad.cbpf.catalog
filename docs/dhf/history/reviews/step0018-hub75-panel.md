# Step0018 — HUB75 Panel verification specification

## Objective

Make the Basic and Detailed panel verification traceable to independent geometry without altering the panel design.

## Previous situation and problem

Repeated expected body entries and an unclear historical reference made the verification hard to maintain. The original corrected SC container was not retained locally.

## Implemented changes

Documented the two representations, eleven Detailed inputs, eight closed Detailed bodies, six blind mounting bores and ten edit/restore states. Used seven YAML anchors for 33 identical body entries and retained the original independent corrected reference JSON.

## Verification method

Ran both panel variants, all ten edits and four edited reopens against the existing independent contract.

## Verification results

The full candidate passed in 39.37 s CAD / 54.11 s pipeline (77 s job). Earlier separate grouping experiments measured differing costs; a broader nine-variant crossover (107.89 vs 113.74 s) did not establish a speedup.

## Deviations and limitations

Six inputs have only nominal evidence. The retained JSON does not constitute a complete independent STEP comparison. The construction experiments used differing scopes and did not justify adoption. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for verification documentation and consolidation. No new construction or catalog-wide performance gain was accepted.

## Remaining work

Review the actual panel construction separately under #254. Establish independent input-range and installed/electrical fit requirements before changing the product.

## Evidence

Accepted on DEV on 2026-12-09. Issue #251, Change 0044, PR #252.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Initial selection | cd952bd0 / [48280726906](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280726906) | Failed before CAD: variant incorrectly selected as owner | — | — | — |
| Full | db97053c / [48280875977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280875977) | Passed, both variants, 10 edits, 4 reopens | 39.37 s | 54.11 s | 77 s |
| Merge policy | [48281217238](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281217238) | Passed | — | — | — |
| DEV build | [48281247526](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281247526) | Passed | — | — | — |
| DEV qualification | [48281266078](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281266078) | Passed | — | — | — |
| Branch cleanup | [48281253782](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281253782) | Passed | — | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0018-hub75-panel.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
