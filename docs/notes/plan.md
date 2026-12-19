# Repository plan

This file contains unfinished work only. Historical migration evidence is in
[migration-history.md](../migration-history.md); model-local verification files
and exact CI/PR records remain the source of acceptance evidence.

## Delivery boundary

Infrastructure redesign i004 (#177) is accepted on DEV in #232 ([review](../dhf/history/reviews/i004-ci-build-pages.md), Change 0039).
The temporary reduced inventory (#178, Change 0021) ended with Change 0111.
All 33 owners / 52 cases passed exact full qualification in #377 and #379.
The complete inventory and ordinary DEV build publication are restored.
Promotion #385 and Change 0115 restored the stable renderer, exact-source
dispatcher and automatic DEV Pages dispatch. Permanent ordinary and independent
qualification and generated site provenance are accepted; #178 and #378
closed. The isolated EXP route is also restored (#383, Changes 0116 on EXP and 0117 on DEV); EXP retains one active Bolted Flange at S121 and its historical parent. MAIN/DEV/TEST trees were unchanged by the EXP publication. Independent TEST publication uses the exact DEV review renderer and trusted MAIN writer. Changes 0205/0206 are accepted on DEV, MAIN and EXP; see [i006 review](../dhf/history/reviews/i006-workflow-architecture.md).
The accepted S128 qualification and owner reviews are recorded in the
[accepted reviews](../dhf/history/reviews/README.md) and numbered change records.
Continue the source-first #133 review using the mandatory Forge model-authoring
skill and four distinct aspects: geometry, idiomatic public CBPF construction,
readable source ownership/documentation, and independent efficient verification.

The historical documentation correction is complete for the 206 numbered DEV Change files and the 56 delivery review records inventoried on 19 December 2026. See the [change index](../dhf/changes/README.md) and [review index](../dhf/history/reviews/README.md). Historical diagnostics and draft-only branches are not promoted or newly qualified by this correction.

Current development priorities:

- #559: the fixed worktop, HUB75 panel, installed MFT stock and BusPrint input changes (0212, 0214, 0216, 0217) are accepted on MAIN. The general product parameter audit is parked at maintainer request. Preserve useful user adjustments; do not change another model without a concrete product requirement. BusPrint input selection remains individually reviewable.

- #10: Change 0221 is integrated on DEV and MAIN; the live Star Knob review avoided repeated CAD and software tests (91 s to 41 s CI). The complete overall performance objective remains open. Review functional impact selection and equivalent full-catalog benchmarks. The latest full DEV sample (50465242820) took 399.61 s CAD, 413.00 s pipeline and 492 s workflow elapsed; the same revision's baseline took 171.74 s CAD. See Changes 0211, 0218, 0221 and 0222.

- #577 / Changes 0220, 0222 and 0224: #579 integrated the three-target Guide Rail Square but left it parked. Change 0224 activated the model on DEV; ordinary and independent full checks passed and deployment completed. Final generated images were inspected. Physical fit remains open. See the [delivery review](../dhf/history/reviews/change0224-mft-fence-and-guide-rail-square.md).

- #535 / Changes 0204 and 0224: #537 integrated the wooden fence under a temporary parked owner, leaving the old active MFT unchanged. Change 0224 replaced the fence in the established MFT owner and removed the review owner. The 25-target permanent checks and DEV deployment passed; final generated images were inspected. Physical fit and clearance remain open. See the [delivery review](../dhf/history/reviews/change0224-mft-fence-and-guide-rail-square.md).

- #488 / #501: the MFT concept is published on DEV and MAIN (Changes 0178, 0192–0193). Remaining physical work is fit, fastening, longitudinal fence retention and actual blade clearance. CBPF #413 retains the separate true post-fold trim capability request. No manufacturing approval.

- #492: concise model descriptions and model-local license labels are published on DEV and MAIN (Change 0199). The release mechanism and repository license policy are accepted on MAIN. The first production model and version require an owner decision. Audit its third-party provenance before release.

- #455 / Changes 0170, 0174 and 0177: all three comparison stages are accepted WIP on DEV (#476/#482/#487). The owner is now parked (0179/0180). Do not resume until the owner requests it. Final rounds, continuous rounded insertion, combined-motion retention, longitudinal letter lock, physical fit and strength remain unproved; preserve the verified top-guide and side-guide comparison history.

- #485 / Change 0176: straight right-extension supports accepted on DEV in #486. Confirm the final plank joint, hardware edge distance, printed fit and load behavior before manufacturing.

- #483 / Change 0175: closed corner CAD accepted in #484 with existing interfaces and 45-degree access roofs. Actual slicer/support-free PETG printing, hardware fit and strength remain open.

- #455 / Step0047: the original top-guide WIP delivery and later parking are recorded in the [review](../dhf/history/reviews/step0047-acrylic-letter-clamp.md). No reactivation without an owner decision.

- #467 / Step0048 / Change 0166: seven-target WIP source accepted in #470; permanent title checks recovered in #474 and promotion #472. See [review](../dhf/history/reviews/step0048-busprint-mount.md). Review provisional DejaVu Sans Bold lettering, runtime #54, original reference collisions and 0.1 mm clamp-seat difference. Preserve the approved symmetric crop and original source; product parameter changes are separate (0217).

- #468 / Changes 0164, 0167 and 0169: classification, generation indicators and readable-title repair were integrated in MAIN #472. Do not repeat implementation or promotion as unfinished work. Update provisional design classifications only from actual owner evidence; do not infer realization from successful CAD generation.

- #133 / Change 0163: the approved ten-class Stepdown refactor is accepted in #466 and MAIN #472. Continue only remaining owner-specific source review; preserve meaningful physical construction and independent tests.

- #437 / Step0046 / Change 0148: owner-accepted Standard and Luxury delivered via #464 on DEV; see [review](../dhf/history/reviews/step0046-star-knob.md). The Luxury-only limit reflects the approved small blend difference. Retain the independent volume reference, upstream capability requests and unproved Luxury saved edits.

- #439 / i005 / Changes 0149–0158: accepted on MAIN; see [review](../dhf/history/reviews/i005-test-publication.md). The manual route was superseded by automatic publication. The 60 s goal was missed; additional MAIN build reuse remains deferred. Measure equivalent review delivery overhead under #10.

- #431 / #433: the 46-hole correction (0146) and 1 mm finished-opening chamfers with S146 (0147) were accepted in #432/#435 and promoted in #436. Physical manufacturing evidence remains separate; retain the historical STEP and independently derived differences.

- #420 / Changes 0138 and 0142: corner chamfer first and updated presentation accepted on DEV (#423/#426). Generated trace selects four edges, warning null; published DEV page matches construction. Desktop confirmation remains open.

- Continue physical model development. Native assembly presentation and live snapshots are accepted on DEV (Changes 0119–0125; #45 and #40 closed). Corrected panel orientation, Basic/Detailed cabinet variants, rear views and compact multi-body verification are accepted (0126–0129). Change 0130 adds named Detailed clearance/presentation checks; permanent acceptance complete. Glazing retention #38 and rear integration #39 need actual gasket/fastening and mating plug/cable data before new physical changes; #39 contains the interface measurement checklist. Preserve independent Basic references and panel layout.

- Resume new CAD model authoring as the primary model work. #133 remains a separate owner-specific source review, not a catalog-wide development freeze. Initial screen covered all 98 model Python files; the Center guide, Edge rounded-end and tube interface profiles were corrected in Changes 0103–0104.
- #372: targeted source screen of all 98 maintained CBPF Python files across 33 owners found 14 Polygon2D sites in eight files. Complete per-owner dispositions, including primitive choice, local frames, symmetry, patterns and consistent Stepdown Rule. Flex Bench Dog cross and construction sequence accepted (0107); independently editable heights accepted (0108, #373 closed). Sheet blank, Wall Hook and V2 glazing direct profiles accepted in 0109. Symmetric logo and panel trim accepted in 0110. Retain genuine point-defined contours. Continue remaining owner-specific review separately from new model delivery; distinguish actual geometry/qualification blockers from deferred design improvements.
- #348: per-build report (Change 0086) and read-only cross-run catalog overview (Change 0087) accepted. Direct RPC scope corrected (Change 0096). Latest attempts per profile and exact run provenance accepted (Change 0098). Exact workflow attempts retained and recovered (Change 0099). Authenticated 30-record CLI scan demonstrated (Change 0100, 39.5 s, 58 recovered variant results). Planned/recorded check coverage and source links (Change 0101). Controlled retrieval research (Change 0105) demonstrated 42.38 to 11.33 s mean retrieval time with identical evidence; bounded retrieval adopted (Change 0106). Automatic refresh, durable retention and complete historical coverage remain open; keep the history scan off the normal PR critical path. Keep evidence scoped to exact revisions and verification profiles.
- #351: lowercase reusable module naming rule, Latch and MFT groups accepted (Changes 0088–0089). Wood-display/Corner Bracket accepted (Change 0091). HUB75 frame tube accepted (Change 0092). Clamp/display frame accepted (Change 0093). Coupler accepted (Change 0094). Panel accepted (Change 0095); all 98 maintained CBPF Python filenames now match lowercase snake_case. All three remaining owner directories normalized and current selection test paths updated (Change 0097, full candidate and permanent gates passed). Human-readable catalog display titles normalized (Change 0102); physical acronym policy and Windows execution remain open. Preserve physical names, public IDs and independent verification.
- #10: profile and reduce individual model build and verification cost. Change 0131 refreshed weights for all 54 cases; worker balance improved, but full elapsed time increased on a different runner. Profile the four display variants and other measured bottlenecks before changing worker counts. Retain all independent checks and use controlled comparisons.

Separate follow-up decisions and owner-specific limitations:

- HUB75 Panel mounting-bore investigation (#254): construction approval pending.
- Clamp curved ring and entry-edge selection: CBPF #791/#752.
- Frame tube: CBPF #793 controlled performance review; retain the simpler annular extrusion.
- Latch spring (#329): CBPF #138. Corner Bracket local seat (#331): CBPF #840.
- Flex Bench Dog (#260; historical diagnostic #328 closed): rounded root changes physical geometry. Restart on fresh DEV only after approved design and full qualification. The dog-hole chamfer (#286) was accepted on DEV in #414 using S139 revolve and feature pattern; full consumer acceptance passed. Physical manufacture not claimed.
- Bolted Flange tolerance and boundary redesign (#174): defer pending explicit agreement.
- Remote #119 / Change 0159: the 33 owner-local project descriptors covering 51 then-public targets were accepted structurally (#452/#463). Actual Run/Apply, current inventory maintenance and legacy import migration remain separate acceptance work.

## Now — standalone CBPF catalog (#1)

The exact CBPF/runtime pins and managed font access policy are in root `ci.yml`. PR #73
qualified 43 published variants and made Wood LED Display V1 and V2
independent designs. PR #76 moved retained STEP assets into their model
owners' `reference/` directories without changing their bytes.
See [manual.md](../manual.md) for import paths and reference ownership;
do not duplicate those contracts here.

MAIN and DEV both use CBPF S159 / SolidCraft 0.61.0 (Docker v0.3.14), as checked in their root ci.yml on 19 December 2026. EXP retains S121 / SolidCraft 0.57.0 (Docker v0.3.13) and its isolated one-case inventory. The executable configuration, not this historical note, controls the exact pin. TEST contains independent active PR reviews; navigate via the title-based index.
Three real internal geometry variants remain (short M8 stock and two patterned HUB75 representations).
Latch diagnostic roots and obsolete MFT diagnostic roots have been retired.
See [migration-history.md](../migration-history.md) for exact acceptance evidence. Issue #72 remains open for
historical native reproduction: distinguish byte retrieval, independent
oracle replay and fresh historical SolidCraft geometry regeneration.
Keep the historical SCPF catalog unchanged.

Unmerged historical PRs and issues are linked in #1.

### Current delivery order

1. Consolidate maintainable test infrastructure (#10; #117 closed). Finish reducing
   repetitive product expectations without losing independent geometry or native
   edit/reopen checks. Review remaining workflow complexity against
   [ci.md](../ci.md) and [verification.md](../verification.md); keep one orchestration
   architecture. No new diagnostic model roots for generic library tests.
2. #119: maintain the accepted owner-local Remote project descriptors and qualify
   actual cross-owner execution. Change 0159 is integrated; Remote #203/#218/#222
   track imports and target execution. Legacy local import migration still requires
   audit. Do not confuse structural validation with working Run/Apply.
3. Adopt the accepted S128-or-later APIs in affected consumers when explicitly selected; #5 applies
   semantic sheet-metal selectors and #176 adopts native diagonal mirrors without changing independent references. The previously active owners passed S128 full qualification in step0002; any later changes require normal affected-owner qualification before reactivation.
4. Complete #72: reproduce retained references with their exact historical
   toolchain where feasible. Archived bytes and historical native evidence
   are verified; fresh full native regeneration remains open.
   Never overwrite an independent reference with candidate output.
5. Continue remaining catalog owners by actual source dependency, not by
   adding placeholder geometry.
   Native MFT rail/assembly and Hinge are accepted on S121; their historical
   blockers are no longer delivery tasks. Plastic Enclosure retains its qualified fixed XY feature positions. Broader associative placement (#210) is explicitly deferred, not a migration blocker. Verify a new physical design requirement before requesting upstream work.
6. Remaining HUB75 design decisions: #11/#12 are closed for the supported discrete tangent-domain
   corrections accepted in step0040, with independent replay and original
   reference bytes retained. Continuous ranges and manufacturing/installed fit
   are separate; no new STEP reference or tolerance. Keep
   Installed/elastic preload and Small/Large tube configurations parked.
   Issue #39 tracks mechanically sourced rear/electrical integration (migrated from the original SCPF catalog).
7. Native drawing generation parity for SamplePlate and Wall Hook remains
   a separate capability; retained production drawing references are not
   newly generated drawings.

### Scope and acceptance

- Keep the original model-owner directory structure and canonical public
  variant IDs; no parallel duplicate owners.
- The model owns reusable geometry, creation wrappers choose representation
  and physical material when applicable; ordinary Python enum options do
  not need new Forge APIs. Use documented public instance() for linked occurrences
  and immutable factory presentation variants where appropriate.
- Use independent retained source geometry, native parameter/edit/reopen
  and ownership/fit checks. Justify changes to acceptance criteria by design
  requirements, never CI cost or failures; no private CBPF imports or CAD
  workarounds. Qualification-only cases never appear as published products.
- Work on dev-targeted branches, using the exact accepted CBPF pin. Keep
  the historical SCPF catalog unchanged. Review genuine upstream blockers in
  existing issues before creating new ones. Do not activate unqualified owners.

## Independent Pages publication

- #517 / Changes 0196 and 0226: the original exact-merged cleanup is accepted. Change 0226 adds recoverable retirement of closed PR branches and owner-selected no-PR or advanced heads. Change 0226 is accepted on MAIN: 80 to 10 branches, all 69 archived commits verified. Change 0227 fixes overlapping writers and the skipped DEV integration dispatch. Verify the corrected MAIN sweep before closing #517.

## CI follow-up (#10)

- Define SMART design requirements and distinguish initial qualification from
  recurring requalification. Review the necessary evidence by risk and change
  impact, not historical test count; retain independent reference provenance
  and exact qualification receipts. Improve or replace test infrastructure if
  demonstrably simpler or more effective. No gate or selection change without
  sufficient equivalent evidence; see [verification.md](../verification.md).
- S121 DEV measured 164.04 s baseline and 309.81 s full; MAIN measured
  91.33 s baseline, all with 64/64 cases. Runner variation is significant. Goals remain <90 s baseline
  and <240 s full, not correctness waivers or release blockers.
- Review actual native creation and parameter
  recomputation costs. HUB75 grouping experiment #124/#164 is not accepted: prior controlled timing did not demonstrate a speedup. Any future experiment requires a new numbered change and equivalent independent design proof; do not skip design checks.
- #404 tracks current-browser reproduction of the header-width issue. Historical draft #69 is closed; no CAD qualification task.
- Keep further API adoption and optimization in independent dev-targeted changes.

## Mandatory integration rule

Every source-branch integration uses a PR conversation comment:

```text
/merge
```

Direct merge API calls, auto-merge and UI/manual merge fallback are forbidden.

## Accepted architecture

- work branch selection from matching `build.yml`;
- incremental `dev` CI from the last successful integration baseline;
- independent changed/impacted DEV verification: full for directly changed
  owners, regression for unchanged affected consumers and pure toolchain pin
  updates. Models without separate regression tests keep their existing tests.
  Shared infrastructure, other configuration changes or missing history
  require full verification;
- `dev` -> `main` promotion requires complete full evidence. Prefer an exact
  independent full-model DEV bundle. An earlier complete bundle is eligible
  only under the restricted Git comparison in Change 0153. Keep the original
  source and actual independent module selection in the origin; partial model
  evidence is insufficient. All module tests and the primary build remain
  required; missing proof means full verification.
  MAIN publication uses an exact successful promotion receipt or runs full
  verification. A complete previous MAIN scope may be retained when the
  restricted source comparison, full proof, original completed plan, public
  artifact bytes and actual image identity agree. Run all module tests and
  recheck source and generated tree before Pages; otherwise build CAD.
  A proven changed image requires fresh full verification;
- `process: false` keeps a model owner discoverable and explicitly selectable
  on a matching work branch while excluding it from automatic/full permanent-lane
  model selection and automatic dependent expansion;
- the CBPF source and CAD runtime pins are owned by root ci.yml;
- generated `build` branch with permanent source scopes;
- Basic / Components / Sub Assemblies / Assemblies taxonomy;
- metadata-driven Display / MFT grouping.

