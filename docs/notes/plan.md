# Open work plan

The controlling issues own detailed requirements, evidence and decisions.
See the [DHF index](../dhf/README.md) for engineering guidance and accepted
reviews. Do not start a parked design without the maintainer's decision.

## Current delivery

| Work | Next action |
| --- | --- |
| [#683](https://github.com/brainboxemb/catalog.cad.cbpf/issues/683) — CBPF dependency | Change 0262: S0189 archive accepted; the two assembly regressions are reproduced and tracked upstream in #1191. Verify the other 91 targets diagnostically, then all active models and modules on the corrected accepted pin. The clevis tutorial #677 has a separate mirror blocker in upstream #475. |
| [#678](https://github.com/brainboxemb/catalog.cad.cbpf/issues/678) — Repository rename | Change 0261: update site defaults, current links and checks; verify permanent Pages delivery and isolated EXP. |
| [#535](https://github.com/brainboxemb/catalog.cad.cbpf/issues/535) — Simple MFT | Change 0225 accepted on MAIN; nominal one-metre cutting range (800 mm fence, two 200 mm supports). Physical blade clearance, kerf, hardware and driver fit, plank fastening and screw edge distances, support-free printing, PETG strength/creep and loaded behavior remain open. |
| [#10](https://github.com/brainboxemb/catalog.cad.cbpf/issues/10) — CI and CAD cost | Report-only selection (#259) and old publication writer retirement are accepted on MAIN after correction 0234. Direct Pages dispatch (0233) is accepted on DEV; consolidated PR rendering (0235) is accepted on DEV. Scheduling-weight refresh (0236) passed the full candidate and is integrated on DEV; permanent checks and MAIN promotion remain open. No measured acceleration has been established. Change 0238 accepted on DEV: explicit target selection and exact accepted DEV reuse demonstrated on six MFT targets; 77 other outputs preserved. See [final review](../dhf/history/reviews/change0238-cad-target-selection.md). Change 0242 accepted on DEV: six documentation checks (9 s CI job) and no redundant DEV Pages dispatch demonstrated. See [final review](../dhf/history/reviews/change0242-report-only-work.md). Global performance targets remain open; keep verification requirements. |
| [#643](https://github.com/brainboxemb/catalog.cad.cbpf/issues/643) — Search indexing | Change 0241: verify MAIN remains indexable; exclude DEV, TEST and separately maintained EXP from Google Search. |

## Other open engineering work

| Area | Remaining work / restart condition |
| --- | --- |
| #674 Slotted Mounting Link | Change 0254: current concept requested for integration; native associative curve offset and nested slot selection remain open upstream (#304); detailed slot boundary and changed-state persistence checks remain open. |
| #670 Bathroom Gap Shelf | Change 0252: adjustable 140 mm CAD prototype accepted for catalog publication; fixed design retired. Physical print fit, pad grip, hardware and 2 kg load testing remain open. |
| #577 Guide Rail Square | CAD active; confirm physical fit and self-clamping behavior. |
| #420 Simple MFT | The generated chamfer now selects four stock edges with no warning; confirm the original desktop reopen symptom is resolved. |
| #467 BusPrint | Verify physical clamp seats, lettering and source-reference collisions; review runtime font limitation. |
| #437 Star Knob | Confirm Luxury saved edits; retain approved geometry differences and upstream requests. |
| #38 / #39 / #37 / #13 HUB75 | Obtain mating hardware, glazing, sealing, cable and clamp interface evidence before new design; keep unsupported installed and Small/Large states parked. |
| #51 / #72 | Deferred plastic enclosure association and historical independent-reference regeneration; retain original bytes. |
| #119 Remote | Maintain project descriptors; qualify actual cross-owner Run/Apply and review legacy imports. |
| #133 / #372 / #351 | Continue owner-specific source and naming review (including physical acronyms and Windows execution), not a catalog-wide freeze. |
| #348 | Complete durable latest-attempt/latest-full evidence and refresh. Do not put history scanning on the PR critical path. |
| #404 | Reproduce header-width issue in current browser before changing presentation. |
| #492 | First production release requires owner choice of model/version and third-party provenance review. Independent target release capability (Change 0219) is accepted on MAIN. |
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
