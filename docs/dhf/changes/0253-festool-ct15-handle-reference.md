# Change 0253 — Establish the Festool CT 15 handle mounting reference

| Field | Value |
| --- | --- |
| Status | Cord interface CAD passed; physical fit open; removable mounting concept in Change 0254 |
| Author | ChatGPT, at maintainer request, 2026-12-27 |
| Decision | Use the supplied structured OpenSCAD mount project as the starting point |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `15f3a83d85a1bfbdfe04af6db384c940d61d660b` |
| Dependency | CBPF step0159, `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f` |

## Summary

Develop a removable hose garage for the Festool CT 15 E. The supplied OpenSCAD mount project already defines a separate frame, lid, carrying handle and latch. Its intended attachment point is the underside of the carrying handle. First establish a reusable CAD reference and confirm the handle dimensions.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Provisional OpenSCAD reference from photographs | Reusable CBPF model with separate reference components |
| Clamp-on mounting plate identified but not designed | A removable handle-mounted base, after physical interface measurements |
| No hose storage geometry | Hose garage designed on the accepted base in a later change |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Preserve the supplied ZIP as the reference; its dimensions are provisional, not verified manufacturer dimensions. |
| R2 | Establish the 405 × 300 × 34 mm provisional frame and a closed-lid reference. Preserve the initial source conversion in Git; refine the plan proportions against the supplied top photograph, documenting each revised estimate. Retain the separate green latch. |
| R3 | Keep the reference components separate from the future clamp, mounting plate and hose garage. |
| R4 | Keep the new owner out of permanent CAD builds until reviewed and accepted. |
| R5 | Represent the original elastic hose-retaining cord interface, with two front guides, central tab and recessed rear anchor openings. Mark unmeasured geometry as provisional. |

## Out of scope

No hose garage, clamp mechanism, SYS locking interface, load rating or production-ready printable accessory yet. No upstream dependency change.

## Verification

| Check | Covers | Expected result |
| --- | --- | --- |
| Reference provenance | R1 | ZIP SHA-256 matches `6ffa27489b63010a4c4c93727670fb31b37ca8b519c03b9b2b893fc22f67bee9`; document source limitations. |
| Nominal CAD and assembly inspection | R2, R3 | Separate frame, lid and latch; source dimensions and positions match the independent model specification. Review any simplified cosmetic geometry explicitly. |
| Selection inspection | R4 | New owner has process: false; candidate build selects only the new owner and required Pages checks. |
| Cord interface geometry | R5 | Independent frame volume and front/rear snapshots show the two guides, tab, pocket and passage envelopes. Record trial dimensions in the verification specification. |
| Physical interface inspection | R2, R5 | Compare grip section, opening, accessible underside clearance and contact surfaces with actual CT 15 measurements before selecting mounting geometry. No physical fit claim until measured. |

## Rollout

1. Preserve the source and build a closed-lid CBPF reference.
2. Review native model geometry and compare with the supplied OpenSCAD design.
3. Confirm physical dimensions and available clamp space.
4. Design the removable mounting base in a subsequent change.

## Risks and rollback

Photograph-derived dimensions may not match the real machine. The source does not establish a safe load capacity, working latch clearance or clearance during lid movement. Do not treat the model as a verified fit. Revert the candidate through the usual PR policy if necessary.

## Open questions

- [ ] Actual carrying handle cross-section and underside clearance.
- [ ] Actual lid, frame and latch clearance.
- [ ] Whether the SYS-compatible plate from the original project is still required for the hose garage.
- [ ] Physical fit and retention requirements for the removable mounting base.

## Implementation checkpoint

- The original archive is retained in `models/components/festool_ct15/reference/`; local and repository Git blob SHA match `138cc512103b99baf338a90b2f261a06ec2ee34a`.
- The first CBPF reference uses three components in a fixed closed-lid assembly. It uses the pinned RoundedRectangle2D, extrude, move, union, cut, component and assembly contracts.
- The independent expected body bounds and volumes come from the supplied dimensions and integrated planar sections, not the candidate output. The cosmetic panel grooves and latch thumb recess are omitted. The source floor, corner overlap, and latch height are retained as provisional; the photographs do not verify the grip cross-section or underside.
- No accessory has been designed.

## Initial conversion evidence and photo review

- [CI run 52125110199](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52125110199), head `947f20697b99d95df8f8b2ddf15ab9bc91ec1493`: one CAD variant passed native bounds, volume and parameter-table checks. CAD build and verification time 2.07 s; total build pipeline time 19.75 s; CI job time 45 s. Pages review and subsequent Pages publication succeeded. No model-specific or physical tests were run. The review image revealed the undersized grip and incorrect latch position.
- [CI run 52125888128](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52125888128), head `aa2cbb55535f1896558bd46a56c892982e9f89c7`: archive retention revision passed. The archive is byte-identical to the upload.
- Photo-based revision: approximate projective correction of the supplied top view, assuming the original 405 × 300 mm frame. Update the lid width to 350 mm, opening to 165 × 115 mm, grip to one 190 × 24 mm capsule, latch to 60 × 40 mm aligned with the handle, and remove the placeholder solid floor. Retain the unverified vertical dimensions; place the grip and latch near the rim heights visible in the photo. The source remains in the previous commit and original ZIP. The owner-local verification specification records the original and revised values, method and limitations. These are not measurements of the physical machine. The model remains parked.

## Cord interface revision

- The previous photo-based reference passed [CI 52126522024](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52126522024), head `6252b33dcd3cec20a258602b34ae1488981ae35e`: CAD build and verification 2.83 s; total build pipeline 16.24 s; CI job 44 s. No physical or assembly-contact checks were performed.
- The maintainer pointed out the missing elastic hose-retaining cord geometry and supplied three additional photographs from a marketplace listing. The prior single centered notch is replaced with two front guide slots and a central tab, plus a recessed hinge-side anchor pocket with two passage envelopes. Position estimates use the previous top-view correction; the depth and bore direction are explicit trial choices. The cord, underside anchoring hardware and final hose garage are not modeled. The verification specification contains the dimensions and independent volume calculation.

- [CI 52128300594](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52128300594) succeeded at head `73207207d9553fd8b7bdc7c918f62d6f02958e7b`. The owner requested a plate with side lips, a cord path and removable handle clamps. See [Change 0254](0254-festool-ct15-removable-mount.md). The reference remains provisional.
