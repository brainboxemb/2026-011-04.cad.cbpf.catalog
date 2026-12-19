# CBPF catalog authoring audit — 2026-12-07

Tracking: [#133](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/133).
Source baseline: [dev commit 2deb608](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/2deb60855225703dca203db7eda3b973be138e21).
Accepted CBPF pin: S121, [84e9533](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/84e953381052c73319491a52aea43ddcc3c7234a); SolidCraft 0.57.0.

## Scope and method

All 33 directories containing model.yml and all 106 Python files under model-owned cbpf/ paths were inventoried. All 106 files were fetched at the immutable revision and screened for direct backend calls, private imports, historical SCPF dependencies, numeric resolution and literal edge picks. Main geometry sources were additionally reviewed for primitive, pattern, symmetry, feature and assembly intent. This is a static source audit, not a native execution, complete semantic proof or fresh geometry qualification. A clean screen is not a guarantee of ideal authoring. No runtime tests were run. Findings below are prioritized for investigation; do not treat proposed replacements as proven equivalent.

The governing rule in AGENTS.md is that cbpf/ contains active public-API modeling sources, verify/ contains verification, reference/ contains retained independent assets, and historical scpf/ is not an active geometry dependency. Existing geometry acceptance is distinct from authoring quality.

## Summary

- 106 Python files, 251,938 bytes, under cbpf/; seven reference replay scripts (58,410 bytes in total, approximately 23% of Python bytes) are misplaced verification tooling. An eighth reference-named Python file, edge/reference_features.py, is genuine product geometry and should stay.
- Three JSON assets sit in cbpf/ (see A01).
- No direct private cbpf.frontend/backend/ir/shared/forge import was found by the line-oriented screen. Direct SolidCraft command calls are present in replay scripts, not demonstrated in reviewed normal model geometry.
- Four solid-model families have explicit coordinate-based finishing picks: Tube Clamp, Flex Bench Dog, Wall Hook and HUB75 tube interfaces. Sheet-metal bracket and rail fold selection need separate association review.
- Do not use line counts as a quality target: source-specific profiles may legitimately require explicit geometry.

## Findings

| ID | Priority | Source (relative to models/) | Evidence and action |
| --- | --- | --- | --- |
| A01 | P1 | HUB75 Frame Coupler, Panel, Tube Clamp; Plastic Enclosure Pi | Misplaced native replay scripts and JSON (inventory below). Relocate with provenance and dependency checks; preserve bytes and regeneration instructions. |
| A02 | P1 | components/hub75_tube_clamp/cbpf/common.py:25–43 | Four explicit arcs implement a 270-degree annular slot with semicircular caps. Evaluate SlotArcCenter2D using centerline radius (tube_d_mm - clamp_interference_mm + wall_mm)/2, width wall_mm, sweep 270°, orientation +45° relative to positive X. S121 translator restricts symbolic start to positive X; verify supported transform and saved edits, or file upstream gap. |
| A03 | P1 | components/hub75_tube_clamp/cbpf/female_component.py:39–49 | num() and three coordinate picks select entry chamfer. Name cut/profile and evaluate Edges.from_operation, Edges.from_profile or Edges.between; match exactly intended boundaries and tangent propagation. |
| A04 | P1 | components/flex_bench_dog/cbpf/FlexBenchDog.py:109–120; basic/wall_hook/cbpf/model.py:84–87 | Coordinate-based fillets and numeric parameter resolution. Replace with named profile/operation selectors if exact. Preserve Free/Installed contracts and wall hook window geometry. |
| A05 | P1 | components/hub75_frame_coupler/cbpf/edge/tube_interfaces.py:178–185 | Asymmetric rail entry chamfer builds a list of picks per station. Evaluate operation-scoped semantic selection; qualify both distances and all consumers. |
| A06 | P1 | basic/sheet_metal_bracket/cbpf/model.py:30–42; components/mounting_rail_m8/cbpf/MountingRailM8.py:73 and MountingRailLengthDriven.py:76 | Fixed flange/hem coordinates and numeric fold lines. Check S121 public sheet-metal selectors and saved width/depth edits. Do not assume solid Edges selectors also work for fold lines. Track unsupported association upstream. |
| A07 | P2 | components/hub75_frame_tube/cbpf/component.py:12–17 | Two concentric circles plus extrusion can be expressed using public Tube(d=10, wall=1, h=self.length_mm, axis=Axis.X). Verify shell-based representation is equivalent and editable; retain if worse. |
| A08 | P2 | assemblies/wood_leddisplay_V2/cbpf/model.py:42–50 | num() around handle slot constants. Review direct SlotCenterToCenter2D/SlotOverall2D expressions; distinguish literal constants from actual public parameters before claiming loss of association. |
| A09 | P2 | components/guide_rail/cbpf/component.py:6 | Active geometry imports festool/makita POINTS from historical scpf/profiles. Move or extract neutral source-owned fixed profile data with provenance, without altering historical geometry or duplicating modeling logic. |
| A10 | P2 | components/hub75_frame_coupler/cbpf/center/center_coupler.py:350–563; corner/corner_geometry.py:115–156; edge/edge_geometry.py:172–236; edge/tube_interfaces.py:49–120 | Manual tangent geometry, custom path assembly and symmetric paths. Existing sketch mirrors and patterns already used in Center/Edge. Evaluate ArcBy/Path2D named segments, rounded profiles, sketch mirrors and standard primitives where equivalent. Do not replace exact source-specific tangent calculations merely to reduce lines; coordinate #11/#12 and existing Middle investigation. |
| A11 | P2 | components/hub75_tube_clamp/cbpf/male_component.py:24–40; female_component.py:32–38 | Explicit dovetail profiles and paired flank corrections. Evaluate simpler symmetric profile/pattern or local reusable dovetail helper; promote to library only if generic use and native proof justify it. |
| A12 | P2 | components/hub75_panel/cbpf/HubPanel.py:64–167; components/latch/cbpf/Latch.py:75–364; components/latch_hook/cbpf/LatchHook.py:12–40 | Repeated holes, bosses, mirrored contours and explicit source arcs. Review patterns/face-bound holes and named tangent geometry; avoid changing independent detailed geometry. Existing native sheet-metal features and component instances are positive. |
| A13 | P2 | basic/plastic_enclosure/cbpf/model.py:15–22 | Lip/SnapFit/Boss/Rest positions are literal; known association limitation tracked by existing plastic enclosure issue. Qualify required dimension edits before refactor; do not bypass the public API. |
| A14 | P2 | basic/hinge/cbpf/model.py:15–19; subassemblies/hub75_display_frame_2panel/cbpf/mechanical_frame.py:15–84; assemblies and MFT assemblies | Hinge anchor uses literal y/z matching defaults despite editable knuckle dimensions; assemblies use explicit occurrence positions/rotations. Review actual design dependencies and use named anchors/attach where appropriate; fixed source datums and intentional instance loops are valid. No claim that explicit placement is automatically defective. |
| A15 | P3 | basic/bracket/cbpf/model.py:45–46; basic/sample_plate/cbpf/model.py:26–30; basic/vent_plate/cbpf/model.py:27–32; components/mft_rail_corner_insert/cbpf/mft_rail_corner_insert.py:88–114 | Review face-bound hole, through_all and explicit cut seed selection where equivalent; MFT insert already uses copies/mirrors. These are review candidates, not proven defects. |
| A16 | P3 | components/simple_mft/cbpf/SimpleMFT.py:19–20,84–87; components/latch/cbpf/Latch.py:29 | Review material/appearance ownership and legacy geometry-class presentation handling. Keep consumer-specified material out of reusable geometry where supported; do not assume materials for printable parts. |

### A01 exact misplaced-file inventory

Relative to models/:

| File | Bytes | Proposed role |
| --- | ---: | --- |
| components/hub75_frame_coupler/cbpf/center/reference-replay.py | 5496 | verify/center |
| components/hub75_frame_coupler/cbpf/corner/reference-replay.py | 11760 | verify/corner |
| components/hub75_frame_coupler/cbpf/edge/reference-pattern-replay.py | 7147 | verify/edge |
| components/hub75_frame_coupler/cbpf/edge/reference-replay.py | 15602 | verify/edge |
| components/hub75_panel/detailed/cbpf/detail-reference-replay.py | 4951 | owner verify/detailed |
| components/hub75_panel/detailed/cbpf/reference-replay.py | 6643 | owner verify/detailed |
| components/hub75_tube_clamp/cbpf/reference-replay.py | 6811 | verify/ |
| basic/plastic_enclosure_pi/cbpf/production-replay.json | 8552 | reference/ or verify/ according to provenance |
| basic/plastic_enclosure_pi/cbpf/restored-replay.json | 8366 | reference/ or verify/ according to provenance |
| components/hub75_frame_coupler/cbpf/center/reference-source.json | 38266 | reference/center |

The replay scripts import cad_model_build.snapshot_batch and call native query operations (sketch.create, solid.extrude, file.export_step, etc.). Several dynamically import an oracle from another owner, notably the Edge numeric source evaluator. Extract a shared verification capability only where genuinely generic; preserve independent oracle versus candidate separation. Update ci.yml watch paths, README links and historical regeneration recipes. Tube Clamp reference/README.md also points to ../cbpf/verification.md although the report now resides in verify/. No replay or immutable evidence should be deleted merely because it is misplaced. The Edge reference_features.py implements rear markings/holes with public CBPF and is explicitly excluded from the move.

## Owner-by-owner disposition

A = actionable finding, R = review candidate, G = good public API usage observed (retain unless evidence warrants change). All entries have been source-screened; G is not a new native qualification.

| Owner | Disposition | Observation |
| --- | --- | --- |
| assemblies/simple_mft_assembly | R A14 | Linked rail instances and consumer material; review design-driven attachments. |
| assemblies/wood_leddisplay_V1 | R A14 | Independent definitions, explicit panel/frame instances and material factories. |
| assemblies/wood_leddisplay_V2 | A A08, R A14 | Handle slot numerical conversion, independent definitions and explicit instances. |
| basic/bolted_flange | G | Cylinder, face-bound Hole and circular pattern. |
| basic/bracket | R A15 | Named Path2D and Edges.between; review two hole placements. |
| basic/csg_cube | G | Direct primitive CSG. |
| basic/hinge | R A14 | Native revolute attach; literal anchor datum versus dimensions. |
| basic/plastic_enclosure | A A13 | Public plastic primitives, fixed positions documented. |
| basic/plastic_enclosure_pi | A A01 | Semantic finishing and native patterns; misplaced replay JSON. |
| basic/plate | G | Box, semantic edge finishing, face-bound Hole, rectangular pattern. |
| basic/sample_plate | R A15 | Native pattern and drawing; review bore construction only. |
| basic/sheet_metal_bracket | A A06 | Native sheet metal with fixed flange/hem picks. |
| basic/vent_plate | R A15 | Native pattern; inspect seed ownership, retain if qualified. |
| basic/wall_hook | A A04 | Numeric window-edge picks; other semantic selectors already used. |
| components/corner_bracket | G | Named contour, Edges.at_start/end and operation selectors. |
| components/flex_bench_dog | A A04 | Numeric fillet picks; mixed semantic and coordinate selections. |
| components/guide_rail | A A09 | Public Polygon2D is reasonable for exact extrusion profile; historical Python dependency is not. |
| components/hub75_frame_coupler | A A01/A05/A10 | High-complexity Center, Edge and Corner; existing patterns/mirrors; misplaced oracle scripts. |
| components/hub75_frame_tube | A A07 | Direct Tube candidate. |
| components/hub75_panel | A A01, R A12 | Public geometry and render detail; misplaced oracle tooling. |
| components/hub75_tube_clamp | A A01/A02/A03/A11 | Curved slot, named chamfer, dovetail, replay separation. |
| components/latch | R A12/A16 | Native fold and component instances; exact source profiles; #117 handles verification separately. |
| components/latch_hook | R A12 | Native fold, literal exact tangency points; review simplification without geometry change. |
| components/mft_rail_corner_bracket | G | Named paths, semantic FRONT+LEFT and native patterns. |
| components/mft_rail_corner_insert | R A15 | Reused mirrored lip/lug geometry; review edge intent. |
| components/mounting_rail_m8 | A A06 | Explicit and length-driven definitions; native sketch patterns, numeric fold lines. |
| components/simple_mft | R A16 | Strong native pattern, exclusion mask, slot/mirror implementation; presentation ownership review. |
| simple-box | G | Direct Box. |
| subassemblies/benchdog_clamp | R A14 | Multiple reusable components, semantic vertex selections and linked instances; review placement only if design-driven. |
| subassemblies/hub75_display_frame_2panel | R A14 | Linked shared definitions and fixed Medium datum; assembly fit is separate. |
| subassemblies/hub75_screen | G | Intentional instance loop and alternating orientation. |
| subassemblies/hub75_screen_2panel | G | Two explicit linked instances; intentional orientation. |
| subassemblies/mft_rail_corner_assembly | R A14 | Shared length-driven rail definition and deliberate orthogonal placement. |

## Remediation and acceptance

1. Correct source/verification ownership first, without changing geometry. Add a lightweight repository-owned boundary check to the existing appropriate module test suite if needed; no extra CI service or parallel test architecture.
2. Refactor one owner at a time using documented S121 or a subsequently accepted immutable CBPF pin. Verify exact geometry and relevant saved edits/reopen, not only Python rebuild. For curved slot verify orientation, bore, cap radius and both user dimensions. For named selections verify the selected boundaries, not just a successful chamfer.
3. For each candidate mark changed / retained with rationale / upstream gap with linked evidence. Avoid forced conversions or new primitives where ordinary public geometry is clearer.
4. Preserve independent reference bytes, historical evidence, product IDs, parameter exposure, tolerances and Free/Installed separation. Use existing focused/full qualification and normal downstream regression; no blanket STEP replay or publication for audit work.
5. Update this report with accepted evidence. Existing #10, #15, #72, #117 and design-specific issues remain separate. No geometry change or new native qualification is claimed by this report.

## Execution log — A01 source ownership, 2026-12-07

PR #134 was reconciled with DEV at `22a226bb1f76b91a94f839728e7ba12038a3b4da` after concurrent verification cleanup changed build.yml. The original audit baseline remains S121 at 2deb608.

Implemented in the same PR:
- Seven replay helpers moved into the existing owner-local verify/ directories. Center reads its fixture under reference/center; pattern and cross-owner evaluator imports use verify/ paths. Two unchanged scripts retain their exact blobs; five only change the paths necessary after relocation.
- Three immutable JSON fixtures moved into reference/ using their existing Git blobs (see A01 inventory); preserved historical replay provenance. No STEP file changed.
- Updated the Tube Clamp watch and added the equivalent explicit Panel evaluator watch. Updated current replay and verification documentation. No new diagnostic roots or runner hooks.
- Compared recursive Git trees against 22a226b: all ten former misplaced paths are absent; all three relocated JSON hashes equal the original hashes; no surviving cbpf/ file or STEP blob changed. The actual model geometry, public IDs, expectation files and toolchain are unchanged.
- Work-branch selection: CI module tests and baseline builds of the four affected owners (normal baseline dependency expansion applies). Fresh historical replay/native equivalence is not claimed; current baseline CI remains required. Keep #72 historical reproducibility separate.

A01: implementation complete on work branch, pending CI/integration. A02–A16 remain open as above; A06 must coordinate with #5/S122 and import work with #119.

Baseline CI [47921527091](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47921527091) succeeded on 37496fd (21:19:15–21:21:15 UTC; run interval, not active labor). DEV advanced to 9ff0433 (#135, verification performance summary/documentation). Reconciled the branch preserving those changes; exact-head CI and merge are required again.

## Current DEV reconciliation — 2026-12-09

Step0030, Change 0057, #133 A01. Old draft #134 was based on S121
and predates the new verification specifications. Reconciled on DEV
9363a7a80b1df3be1aca7e7d30bb7850caf5fa82 (S128). All seven original script blobs and three
JSON blobs still matched the old draft's source inventory. Reused the
seven reviewed destination script blobs (five single-line path changes,
two identical scripts) and three identical JSON blobs. No surviving
active cbpf/ file, expected YAML, STEP or process flag changed. Updated
current links and two evaluator watch paths; retained the newer
verification documents rather than copying the old draft versions.
Exact final baseline/module run 48323117926 passed all 15 cases and
122 CI tests; PR #294 merged with permanent gates green. No fresh native
historical replay claimed. The initial broad file-scan call exceeded the connector
call limit; targeted checks cover the actual changed paths and known
cross-owner evaluator users, not a new whole-catalog audit.

### Disposition updates from accepted steps

| Finding | Current disposition |
| --- | --- |
| A01 | Accepted via step0030 / #294, final run 48323117926 and permanent gates green. |
| A06 (M8 rail) | Step0025: fixed-direction native fold datum retained; all actual bend lengths independently follow stock length at tested 50–2000 mm. |
| A09 (Guide Rail) | Step0029 #292: active profile ownership corrected, pinned historical independent inputs and complete edited boundaries; run 48320904882 passed. |
| A12 (Latch) | Step0023: owning component methods, one signed rivet profile and derived bend stations; retain exact complex contours where equivalent seam-free mirror not proved. |
| A14 (MFT) | Steps0027–0028: shared rail dimensions and explicit placement datums, complete edited pose/clearance checks; no design-driven attachment change required for fixed interfaces. |
| A15 (MFT insert) | Step0024 #276: qualified diagonal reflection, one native plane, two fewer move operations. |
| A16 (MFT worktop / Latch) | Step0026: worktop presentation moved to consumer. Step0023: Latch material helper is last, existing three rigid group selection retained. |

Remaining findings and original design limitations remain open under
#133 or the referenced consumer/upstream issue. Flex Bench Dog #260 is
an intentional design change and not part of this ownership cleanup.

A02 — Step0031 / #297: rejected on S128 after both rotation forms fail identical first native edit. Diagnostic 48327075153 proves wall width shrinks from 2 to 1.9 mm, outer radius held at 6.8; CBPF #791 owns correction. Original source restored, enhanced lip/bore checks pass both Free variants (48327586701). No geometry or pin change.

A07 — Step0032 / #300: direct Tube geometry and edits pass; observed edit cost 0.71 s versus 0.04 s for annular extrusion on different CPUs. Retain simpler native history; CBPF #793 tracks controlled optimization. Source and expectations unchanged.

A03/A11 — Step0033 / #308: female slide-back, stopped slot and entry
chamfer and male dovetail/flank corrections are now separate owner methods.
Full 48337787988 passed both Free variants (eight edits) and all five Display
Frame cases. No reference or verification changes. Retain the three numeric
entry picks until CBPF #752 is qualified; no new generic dovetail primitive
or alternative geometry claimed.

A05/A10 — Step0036 / #311: renamed four complete tube-interface couplers,
moved shared rail/receiver sections out of the Edge family, and separated
Edge and Corner construction. Actual model source contains ASCII sections,
station and frame views; MechanicalFrame separates couplers from tube/clamp
placement. Exact full 48341120482 passed 15 cases and 21 edits. Four assembly
expectation files changed only native definition names. Existing coordinate
picks and tangent profiles remain pending focused source/API review. Source
readability criteria now live in AGENTS.md as well as #133.

### Accepted source follow-ups — steps0037–0042

| Finding | Disposition and evidence |
| --- | --- |
| A05/A10 | Shared mounting/reference geometry accepted (#314). Physical contour naming, short imports and bounded native rounded profiles accepted (#319–#321). Supported discrete tangent states independently qualified; continuous/installed fit and numeric rail-entry picks remain separate. |
| A06 | Sheet Metal Bracket semantic picks qualified (#315); M8 initial-valid pattern rule and fixed fold rationale documented. |
| A08/A14/A16 (Wood V2) | Physical parts/assemblies/materials separated; redundant numeric conversion of fixed slot constants removed (#317). Explicit fixed assembly datums retained. |
| A12 (Panel) | Named physical housing/bay/tube/boss/pin/bore/trim construction, source diagrams, connector and mark ownership; actual downstream screens, frames and wood assemblies qualified (#322). Exact profiles retained. |
| A04 (Wall Hook) | Public rounded Polygon2D window replaces numeric solid-edge picks (#323); independent STEP and 11 edits pass. Flex Bench Dog remains separate. |

Full and permanent evidence, rejected candidates, limitations and measured timings are recorded in [accepted reviews](../dhf/history/reviews/README.md). Original audit baseline is unchanged. No claim that all source-review findings are resolved.

A14 (Hinge) — step0043 / #325: fixed construction-time anchor uses the existing knuckle fields instead of duplicated literals. Full six joint drives and existing save/reopen passed; no new parameter exposure or editable-anchor claim. Exact full run 48367275071 and permanent gates green. See the [review](../dhf/history/reviews/step0043-hinge-axis-source.md).

### Mechanical authoring follow-ups — 2026-12-09

The mandatory Forge authoring skill (Change 0073 / #333) now requires
mechanical design and actual pinned API review before source edits.
Geometry qualification remains a separate acceptance gate.

| Finding | Disposition and evidence |
| --- | --- |
| A03/A11 (clamps) | Physical part names accepted (#334, Change 0074); local rounded female slot Path2D and a single symbolic sketch move (#339, Change 0078). Full run 48390860969 passed seven cases and eight saved edits. Male local Path2D, symbolic placement and independent mirrored flank contour accepted (#341, Change 0079; 48392631113). Ring and entry-edge gaps remain #791/#752 upstream. |
| A12/A16 (Latch) | Local physical rivet profiles and reusable placement, dimension-driven bail and explicit foot/handle folds accepted (#335–#337); original STEP and existing LA-01–LA-05 passed on all three. Locking spring is blocked by CBPF #138. |
| Corner Bracket | #331 documents the positioned-sketch revolve/direct pattern gap; CBPF #840 owns the public API review. Existing qualified source retained. |
| A04 (Flex Bench Dog) | #260 / draft #328 passes focused diagnostics; proposed 0.5 mm root fillet changes geometry. Park pending design approval and full qualification; no claim of original STEP parity. |

See the change records and step0023/0033 reviews for exact revisions,
qualification results and limits. No change to the original audit baseline,
reference bytes, process flags, toolchain or publication policy.


### Further owner dispositions — 2026-12-09

| Owner | Disposition | Exact full evidence |
| --- | --- | --- |
| Latch Hook | Changed: physical blank tangent and bend development; fixed original angle and neck datum. | #342 / 0080 / 48393399446 |
| Benchdog Clamp | Changed: public primitive anchors, shared physical datums and named rail vertices. Retain the WIP fit configuration, not a functional joint claim. | #343 / 0081 / 48394102031 |
| Sample Plate | Changed: separate mounting offset and boss diameter. Retain the finite bore pending equivalent compound-union face support. | #344 / 0082 / 48394683576 |
| Vent Plate | Changed: explicit cut-pattern source. | #344 / 0082 / 48394683576 |
| Pi enclosure | Changed: feature construction sequence, fixed physical dimensions and factory-level PETG selection. | #345 / 0083 / 48395339114 |
| Bracket | Retain qualified hole placement; exact XZ-extrusion side-face placement remains an upstream gap (#302). | Existing qualification unchanged |
| MFT corner insert | Retain public mirror, named contour and semantic fillets; no equivalent simplification required. | Existing qualification unchanged |
| Plastic Enclosure | Retain original fixed XY design positions; broader associative placement #210 explicitly deferred. | Existing qualification unchanged |

All five source PRs passed their full candidate runs and permanent DEV gates. See Changes 0079–0083 for exact revisions, timings and limits. Restricted permanent-lane selection remains unchanged; no catalog-wide rebuild or closure of #133 is claimed.

Module naming follow-up (#351, Change 0088): the recorded Latch and Latch Hook source locations refer to their original filenames. Current source paths after the proposed rename are `components/latch/cbpf/latch.py` and `components/latch_hook/cbpf/latch_hook.py`. The original audit line locations remain historical.

### Dimension-driven sketch and Stepdown follow-up — 2026-12-10

Issue #372, immutable screen baseline DEV 52c24755d434f4cda344d34ffb70b1d8664f9c66, S128. All 98 maintained CBPF Python files across 33 owners were fetched and screened. Fourteen direct Polygon2D sites across eight files were identified; see the line-specific inventory in #372. Distinguish point-defined reference/artwork from mechanical dimension-driven profiles. A short build() should show cohesive construction steps, including meaningful single-use methods; never extract a one-use element list to hide geometry.

| Owner | Disposition | Evidence |
| --- | --- | --- |
| Flex Bench Dog | Changed: head, stem, rounded cross, engraving in owning methods, direction-based Path2D. Added two functional height inputs separately and removed fixed top-edge pick via a direct head chamfer. Root thickness remains 4 mm; physical root rounding still unapproved (#260). | Change 0107 / #374 / 48529153858; Change 0108 / #375 / 48530537592. Both exact full and permanent gates green. #373 closed. |
| Sheet Metal Bracket | Accepted: fixed corner datum with a moved Rectangle2D, unchanged native forming sequence. | Change 0109 / #376 / 48531440257 (exact full passed; merged) |
| Wall Hook | Accepted: nine-vertex directional outline and rounded triangular window Path2D. | Change 0109 / #376 / 48531440257 (exact full passed; merged) |
| Wood LED Display V2 | Accepted: dimension-driven mitred glazing strip path. | Change 0109 / #376 / 48531440257 (exact full passed; merged) |
| Guide Rail | Retain fixed point-defined manufacturer sections, accepted provenance #292. | No source change |
| Corner Bracket | Retain exact common section until local-frame revolve and cut-pattern support is qualified (CBPF #840). | #331 |
| HUB75 Panel | Retain fixed point-defined orientation marks; accepted direct dimensioned side trim with public reflection, same cut sequence. Existing housing/bay/tube/boss/pin construction methods and shared rear bay profile are cohesive. | Change 0110 / #377 / 48532442568 (52/52 full; merged) |
| Benchdog Clamp | Retain the independently defined named reference rail section: width/opening and length are editable, and the explicit named vertices support the existing three stable edge treatments. It represents the mating context rather than a new mechanical profile. See #343; no unproved rewrite of the qualified reference. | #372 |

No full catalog qualification or activation is implied. Maintainer approved ending the general cleanup phase after full qualification; Change 0111 restores the model inventory and DEV build publication under #178. The 98-file screen is not complete owner-by-owner engineering review. Finish the bounded findings; do not make optional future design requests, isolated upstream improvements or performance targets implicit release blockers.

Change 0110 also replaces the manual sign-reflection of the Flex Bench Dog logo with the public contour copy/mirror operations. The exact point-defined artwork remains appropriate. The full catalog was explicitly selected without changing process flags. Run 48532442568 passed 52/52 cases and permanent checks matched accepted merge 061c9772. Separate maintainer approval and Change 0111 govern inventory and publication restoration. Remaining specific owner-level review findings are deferred as independent work, not represented as a completed 33-owner engineering audit.
