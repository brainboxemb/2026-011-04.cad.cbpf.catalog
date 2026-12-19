# Open work plan

The controlling issues own detailed requirements, evidence and decisions.
See the [DHF index](../dhf/README.md) for engineering guidance and accepted
reviews. Do not start a parked design without the maintainer's decision.

## Current delivery

| Work | Next action |
| --- | --- |
| [#535](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/535) — Simple MFT | Change 0225 / PR #612 integrated and verified on DEV (800 mm fence, two 200 mm supports, nominal one-metre cutting range). Complete MAIN acceptance. Physical blade clearance, kerf, hardware and driver fit, plank fastening and screw edge distances, support-free printing, PETG strength/creep and loaded behavior remain open. |
| [#578](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/578) — release individual targets | PR #581 integrated on DEV; finish permanent acceptance and MAIN promotion. Release public parts without changing model ownership. No production release without an explicit request. |
| [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) — CI and CAD cost | Boundary audit #608 records A1–A6; next implement the bounded report-only selection correction (#259) and retire obsolete paths only after equivalent safeguards are proved. Measure comparable workloads; keep verification requirements. |

## Other open engineering work

| Area | Remaining work / restart condition |
| --- | --- |
| #577 Guide Rail Square | CAD active; confirm physical fit and self-clamping behavior. |
| #420 Simple MFT | The generated chamfer now selects four stock edges with no warning; confirm the original desktop reopen symptom is resolved. |
| #467 BusPrint | Verify physical clamp seats, lettering and source-reference collisions; review runtime font limitation. |
| #437 Star Knob | Confirm Luxury saved edits; retain approved geometry differences and upstream requests. |
| #38 / #39 / #37 / #13 HUB75 | Obtain mating hardware, glazing, sealing, cable and clamp interface evidence before new design; keep unsupported installed and Small/Large states parked. |
| #51 / #72 | Deferred plastic enclosure association and historical independent-reference regeneration; retain original bytes. |
| #119 Remote | Maintain project descriptors; qualify actual cross-owner Run/Apply and review legacy imports. |
| #133 / #372 / #351 | Continue owner-specific source and naming review (including physical acronyms and Windows execution), not a catalog-wide freeze. |
| #348 | Complete durable latest-attempt/latest-full evidence and refresh. Do not put history scanning on the PR critical path. |
| #259 | Report-only candidate #621 still ran 791 software tests and 84 CAD cases. Correct candidate selection with #608/#10 without weakening mixed-change gates. |
| #404 | Reproduce header-width issue in current browser before changing presentation. |
| #492 | First production release requires owner choice of model/version and third-party provenance review. |
| #1 / #46 / #15 / #34 / #271 | Reconcile remaining historical migration, reference and verification issues against accepted current evidence; close only verified completion. |

## Parked or approval-dependent work

| Work | Restart condition |
| --- | --- |
| #480 NRK / draft PR #481 | Parked at maintainer request; no synchronization or implementation until explicitly resumed. |
| #559 product inputs | Explicit product requirement; preserve useful cabinet adjustments. |
| #455 Acrylic Letter Clamp | Owner requests restart; confirm round insertion, retention, fit and strength. |
| #254 HUB75 bore, #260 Flex Bench Dog roots, #174 Bolted Flange limits | Approved construction or requirement change, then independent geometry checks. |
| #329 Latch spring, #331 Corner Bracket seat | Relevant public upstream capability and approved design; see CBPF #138/#840. |

Performance targets remain under #10 (baseline <90 s and full <240 s);
they are not permission to relax correctness. Review actual source and
current configuration before using an older issue's proposed approach.
