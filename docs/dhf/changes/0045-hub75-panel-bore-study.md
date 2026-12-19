# Change 0045 — HUB75 Panel mounting-bore investigation

| Field | Value |
| --- | --- |
| Status | Diagnostic completed; production approval remains open |

## Objective

Evaluate grouping the final six blind mounting bores into one depth-limited subtraction while preserving panel geometry and consumer verification.

## Previous situation and problem

The original HUB75 panel used 24 individual hole operations. Six final blind bores are potential candidates for one six-circle sketch and one cut. Construction changes may affect recomputation, overlapping features and machining metadata.

## Implemented changes

On diagnostic branches only, substitute the grouped final six bores. Keep all other operation order, source contracts, reference bytes, tolerances and ten edit/four-reopen states unchanged. Compare original and grouped under S128, then verify every direct consumer. Do not merge the diagnostic source.

## Verification method

Run a same-host B/A/A/B crossover with two workers, one immutable image and the same two panel variants. Require identical inspection signature including all bore floors, body inventories and edited states. Run full direct-consumer qualification separately.

## Verification results

| Same-host mean | Original | Grouped | Reduction |
| --- | ---: | ---: | ---: |
| CAD build and verification | 53.35 s | 44.54 s | 16.5% |
| Detailed generation | 6.77 s | 5.74 s | 15.2% |
| Ten parameter changes | 29.51 s | 23.00 s | 22.1% |
| Recomputed operations | 352 | 319 | 9.4% |
| Individual hole operations | 24 | 18 | 6 fewer |

All four runs passed identical observations (ten edits, four edited reopens, 16 observations of six bore floors). Five direct consumer owners, nine variants, 52 edits and 12 reopens passed full checks (183.88 s CAD, 195.83 s pipeline).

## Deviations and limitations

Isolated runs on different CPU models showed 39.37 s original versus 44.70 s grouped and cannot establish causation; the same-host crossover is the useful local evidence. Earlier broad nine-variant crossover did not establish a speedup. Automatic hole annotations, machining metadata, continuous ranges and physical fit are unproved. Adjacent mount/boss centers can be 11 mm apart, less than combined radii 12 mm; broad reordering could change geometry.

## Conclusion and acceptance

Research [#255](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/255) and [#256](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/256) closed without merge. Issue #254 remains open; the evidence supports considering the local construction change, not automatic production adoption or a catalog-wide speedup.

## Remaining work

Require explicit owner approval and a fresh acceptance branch if adopting the grouped cut. Preserve relief and boss construction order and consumer checks.

## Evidence

Original [48280875977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280875977), grouped [48282011791](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48282011791), consumers [48282389981](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48282389981), same-host [48283001026](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48283001026). Source blobs `d1fce26a5c947bc369a7b8c7f539e1035e0fcbeb` / `646fcf54399d992c86e3357b86cf9c3d1f1c01f0`; exact inspection signature `7e815e57d426d3acead508030dcc936a36a31212efa3c95342e86b9d6ac46904`. Issue #254.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0045-hub75-panel-bore-study.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

### Objective

Reduce repeated construction and parameter recomputation of the six final
blind mounting bores. Compare the original 24 hole operations with a
six-circle sketch and one depth-limited subtraction for the final six.
Preserve the exact existing independent geometry and tolerances, all ten
edit/restore states and four edited reopens. Verify every direct consumer.
No change to the original production CAD, pin, process flags, shared
infrastructure or publication until a separate approval.
