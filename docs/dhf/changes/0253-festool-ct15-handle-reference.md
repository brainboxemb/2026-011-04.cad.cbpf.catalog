# Change 0253 — Establish the Festool CT 15 handle mounting reference

| Field | Value |
| --- | --- |
| Status | First CBPF candidate committed; native build and physical fit pending |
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
| R2 | Represent the 405 × 300 × 34 mm frame, 332 × 236 mm lid, offset 142 × 91 mm handle opening and 124 × 16 × 9 mm grip. Retain the separate green latch and closed lid location. |
| R3 | Keep the reference components separate from the future clamp, mounting plate and hose garage. |
| R4 | Keep the new owner out of permanent CAD builds until reviewed and accepted. |

## Out of scope

No hose garage, clamp mechanism, SYS locking interface, load rating or production-ready printable accessory yet. No upstream dependency change.

## Verification

| Check | Covers | Expected result |
| --- | --- | --- |
| Reference provenance | R1 | ZIP SHA-256 matches `6ffa27489b63010a4c4c93727670fb31b37ca8b519c03b9b2b893fc22f67bee9`; document source limitations. |
| Nominal CAD and assembly inspection | R2, R3 | Separate frame, lid and latch; source dimensions and positions match the independent model specification. Review any simplified cosmetic geometry explicitly. |
| Selection inspection | R4 | New owner has process: false; candidate build selects only the new owner and required Pages checks. |
| Physical interface inspection | R2 | Compare grip section, opening, accessible underside clearance and contact surfaces with actual CT 15 measurements before selecting mounting geometry. No physical fit claim until measured. |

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
- Native qualification and TEST publication remain pending. No accessory has been designed.
