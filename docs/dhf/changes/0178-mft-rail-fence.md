# Change 0178 — Add a removable rail fence to the Simple MFT

| Field | Value |
| --- | --- |
| Status | Accepted catalog concept on DEV and MAIN; physical qualification open |

## Objective

Extend the MFT to one metre and add removable rear fence, low guide-side section and sliding stop.

## Previous situation and problem

Earlier worktop/fence arrangement needed guide clearance, rail support and a usable longitudinal stop. Several provisional fence and keeper designs were reviewed.

## Implemented changes

Final historical design: 1000 mm rear rail with 800/200 mm height split, last 200 mm steel height 6 mm, 250 mm taped PETG cap to 8 mm with 50 mm tongue, 5 mm nominal right setback. Three existing rear hooks and square-nut stop; both optional end keepers removed at owner request. Curated public story/gallery and detailed prototype notes separate.

## Verification method

Full seven affected variants, independent actual STEP and installed poses, four root edits, exploded restoration and all pair interferences; retain historical comparisons and independent cap/stop/contact witnesses.

## Verification results

Predecessor 78cdbb5a passed 49598906591; equivalent developed-blank construction retained formed geometry when formed-bend trim unsupported. Final 930a867c passed 49602894438: seven variants, 23 closed assembly solids, four root edits, 123.53 s CAD / 135.04 s pipeline. Permanent DEV ordinary and independent passed; MAIN #500 was subsequently merged.

## Deviations and limitations

End keepers removed by explicit decision, so prior axial end-play limit no longer applies. Hooks provide crosswise capture, not proven longitudinal retention. Guide-edge setback is not blade clearance. No manufacturing or safe cutting claim. Physical load, fasteners, print fit and slip remain open.

## Conclusion and acceptance

Accepted via #489 at 3e43c0573e2b9be88b9b6fe4e191aa1f2244d0ca; subsequent external support and family hierarchy are separate changes.

## Remaining work

Check actual longitudinal fence retention, blade envelope, workpiece support and physical prototype before use. Preserve rejected alternatives as history.

## Evidence

Historical runs: [49598906591](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49598906591), [49602894438](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49602894438), [49603842675](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49603842675), [49603867283](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49603867283), [49603947809](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49603947809).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0178-mft-rail-fence.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
|---|---|
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #488 |
| Base | DEV `953410c87d84f4149cab4e26a4ed48eadb77fa9d` |
| Dependencies | CBPF S159; existing MountingRailM8 and SimpleMFTAssembly |

### Summary

Add a steel fence and sliding stop at the rear edge of the worktop. Three side-mounted saddles attach to the existing support rail and locate the fence from behind and clamp its outer upper lip while it rests directly on the MDF. This keeps the dog-hole row available.

### Behaviour and requirements

| Current | Proposed |
|---|---|
| No fence | Removable 700 mm steel fence with upward C-opening |
| Dog holes available | Remain available; no new worktop holes |
| No stop | Sliding stop concept using the fence channel |

| ID | Requirement and check |
|---|---|
| F1 | Fence outer face aligns with rear worktop edge Y=277.5; working face Y=250.5; rail at Z=worktop thickness, X=-402.5..297.5. Verify frame, bounds and independent rail volume. |
| F2 | Three 40 mm-wide linked saddles at X=-290,-40,210; each has a 6 mm outside plate, a 5 mm thick hook overlapping the outer upper rail lip by 5 mm, and an 8.5 mm wide vertical adjustment slot with 6 mm centre travel. Check slot geometry, volumes, linked placements and clearance from the stop's full longitudinal travel. |
| F3 | Stop extends 20 mm over the worktop; channel fixing at Y=264.0. Check independent volume, bounds and bore. |
| F4 | Preserve all existing 13 bodies and historical reference checks, four saved parameter edits, complete interference and exploded view. Fence ends 24.4 mm before guide envelope. |
| F5 | Review actual assembled TEST view and underside mount detail. Keep DEV unchanged until accepted. |

### Out of scope

Final fastener, channel nut and adjustment design, mechanical loads, fence accuracy, printing orientation and physical qualification.

### Rollout

1. Author the concept using the existing rail and simple extruded profiles.
2. Check independent analytical geometry and actual SolidCraft assembly.
3. Publish TEST for maintainer review before choosing the permanent mounting location.

### Risks and rollback

A stamped C-profile is not a precision-machined fence. Check straightness, contact and perpendicularity on actual stock. The top rail is supported by MDF, not by a cantilevered plastic shelf. The side clamp must resist horizontal loads and longitudinal slip; its strength and friction are unverified. Short underside bolts into the top rail would require a tabletop opening or overhang, so replace those with an outside hook concept. Actual bolts and nuts are not modeled. The rear edge and rail length are provisional. Reject or revise the candidate without changing DEV.
