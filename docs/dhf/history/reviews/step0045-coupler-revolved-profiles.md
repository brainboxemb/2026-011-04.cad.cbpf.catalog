# Step0045 — HUB75 coupler revolved profiles

## Objective

Simplify the construction of coaxial reference holes, mounting screw seats and stepped locators without altering the physical coupler interfaces or their independent verification.

## Previous situation and problem

Center, Edge and Corner used multiple coaxial cuts or joined cylinders for manufactured sections that can be described by a single radial profile. Fewer operations might simplify authoring and the resulting feature history, but did not by themselves establish faster execution.

## Implemented changes

Accepted three separate deliveries. The rear blind reference holes use one revolved cut per seed; the mounting seats use one stepped revolved cut per station; the locator uses one additive revolve. Shared profile code retains the original depths, radii, stations, handedness and overlaps (zero for Center and 0.05 mm for Edge/Corner locators). Non-axisymmetric details and bushing clearances were outside scope.

Transferred only the demonstrated source and operation-count expectations. The temporary patterned standalone diagnostic cases were not added to the normal catalog inventory. Independent geometry and reference files were preserved.

## Verification method

Used the ten plain and ten historical patterned standalone contracts plus five frame cases for the research. Compared geometry, reference files and edited states. For locators, ran four same-host trials in ABBA order. Accepted each change through the normal 15-case coupler and frame inventory and the permanent DEV gates.

## Verification results

| Delivery | Demonstrated result |
| --- | --- |
| Rear reference holes, [Change 0137](../../changes/0137-coupler-revolved-reference-holes.md) | Full 25-case diagnostic passed. Normal acceptance and both permanent DEV checks passed. |
| Mounting seats, [Change 0140](../../changes/0140-coupler-revolved-mounting-seats.md) | Full 25-case diagnostic passed 309 software tests, 19 references and 42 edits; CAD 115.46 s. Normal acceptance and permanent checks passed. |
| Locators, [Change 0144](../../changes/0144-coupler-revolved-locators.md) | Same-host trials passed 100 cases, 76 STEP comparisons and 168 edits in total. Mean CAD time 138.33 s before and 135.00 s after. Normal acceptance and permanent checks passed. |

The locator mean decreased by approximately 2.4%, within the trial spread. This supports adoption for simpler construction without a demonstrated material slowdown, not a guaranteed speedup. Isolated final acceptance CAD and pipeline durations were not recovered from the original reports.

## Deviations and limitations

The rear-hole and seat comparisons used different hosts; they are not controlled speed comparisons. The research inventory intentionally exceeded the normal acceptance inventory. No change in mechanical fit, manufacturing tolerance or independent reference was approved. MAIN promotion was outside this Step's original acceptance.

## Conclusion and acceptance

Accepted on DEV in three stages: [#419](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/419) at `1cb22786ff24250295e1e7c599400460f6d554d6`, [#424](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/424) at `bd09582acd50ee90d4a5ede5194a1379d1d2ea55`, and final [#428](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/428) at `34f7b4791132992a2feb7782b49adf2a3cf2f977`. The tracked investigation [#415](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/415) is closed. Source simplification and equivalent tested geometry were demonstrated; a catalog-wide performance improvement was not.

## Remaining work

Preserve the independent reference and consumer checks. Do not retain duplicate diagnostic model targets or generalize the local timing samples to the full catalog. Treat subsequent physical design and API changes separately.

## Evidence

| Gate | Run |
| --- | --- |
| Rear-hole diagnostic / acceptance | [48848776650](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48848776650) / [48887411379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48887411379) |
| Rear-hole permanent ordinary / independent | [48889203586](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889203586) / [48889219558](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889219558) |
| Seat diagnostic / acceptance | [48889550867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889550867) / [48890309902](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890309902) |
| Seat permanent ordinary / independent | [48890705928](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890705928) / [48890730749](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890730749) |
| Locator paired research | [48891541800](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48891541800) |
| Locator final candidate | [48950288043](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48950288043) |
| Locator permanent ordinary / independent | [48950745450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48950745450) / [48950756133](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48950756133) |

Research and acceptance records: [Change 0136](../../changes/0136-coupler-revolve-comparison.md), [Change 0137](../../changes/0137-coupler-revolved-reference-holes.md), [Change 0139](../../changes/0139-coupler-revolved-mounting-seats-diagnostic.md), [Change 0140](../../changes/0140-coupler-revolved-mounting-seats.md), [Change 0141](../../changes/0141-coupler-revolved-locators-diagnostic.md), [Change 0143](../../changes/0143-coupler-locator-paired-diagnostic.md), [Change 0144](../../changes/0144-coupler-revolved-locators.md).

This review was reconstructed on 2026-12-19 from the accepted Change records and original PRs. Selected run metadata was checked against GitHub; detailed historical measurements are from the retained evidence. Historical tests were not rerun. [Source record snapshot](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/d466185417c1631e5f96ccdd83e5633f067c93d7/docs/dhf/changes).
