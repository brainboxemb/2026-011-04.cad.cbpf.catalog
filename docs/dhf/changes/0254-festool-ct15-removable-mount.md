# Change 0254 — Design a removable mounting plate for the CT 15

| Field | Value |
| --- | --- |
| Status | Superseded by Change 0255; screw concept not accepted |
| Author | ChatGPT, at maintainer request, 2026-12-27 |
| Decision | Trial two sliding hooks with hand screws |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `73207207d9553fd8b7bdc7c918f62d6f02958e7b` |
| Dependency | CT 15 reference from Change 0253; CBPF step0159 |

## Summary

The owner wants a removable plate over the CT 15 top. Side lips locate the plate, the original elastic cord passes over it, and two hooks grip the underside of the carrying handle. The first design uses sliding hooks operated by hand screws from above. Its dimensions are trial values until the machine is measured.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Existing upper housing, handle and elastic cord | A separate plate that sits on the outer frame |
| No mounting interface | Side lips locate the plate without drilling |
| No removable clamp | Loosen, slide the hooks outward, and lift the plate |
| Existing cord attachment | Keep both original ends accessible and guide both strands over the plate |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | The trial plate must cover the top, rest on four outer-frame pads and overlap both long side edges. |
| R2 | Two continuous cord channels must follow the nominal original strand positions, X=34 and 70 mm. Leave the end anchors accessible. |
| R3 | Two opposed sliding hooks must engage the underside of the nominal central grip. Both must release by outward travel, without modifying the vacuum. |
| R4 | The user must be able to loosen and move both hooks from above. Model the hand screws, washers and insert envelopes separately from the printed parts. |
| R5 | Show the locked and released positions, plus separate plate and hook targets. Keep the candidate out of permanent builds. |

## Out of scope

Hose storage walls, SYS locks, final printable segmentation, physical load rating, and approval of the unmeasured reference geometry. No changes to the CT 15 reference or the CBPF dependency.

## Verification

| Check | Covers | Expected result |
| --- | --- | --- |
| Plate | R1, R2 | 415 × 250 × 8 mm nominal plate, four pads, four side lips, two full-length channels and two guide openings; independently calculated bounds and volume. |
| Hook travel | R3 | Nominal underside contact in locked pose. After 12 mm outward and 3 mm downward travel, the hook clears the grip by 4 mm in plan. Check both assemblies using independent bounds and volume; physical insertion is still unverified. |
| Hardware | R4 | Each hook has one modeled M6 hand screw, washer and insert envelope; inspect the two poses. Thread and torque behaviour require physical checks. |
| Selection | R5 | Four named targets, process: false, focused TEST review only. |

## Rollout

1. Preserve the reference model and create a separate mounting assembly.
2. Build the locked/released poses and the two part targets.
3. Review top and underside images and independent dimensional checks.
4. Measure the actual machine, then refine the clamps and plate before deciding how to manufacture them.

## Risks and rollback

The grip is curved in reality and its cross-section and underside space have not been measured. The hooks may hit internal tool holders. The plate may not seat on the real frame, and the original elastic may be too short to route over it. Do not lift the vacuum using the plate or rely on it under load. Revert the candidate through the usual PR policy.

## Open questions

- [ ] Actual frame contour, grip section, available underside depth and cord dimensions.
- [ ] Accept the proposed sliding-hook mechanism or choose another release mechanism.
- [ ] Plate material, printed segmentation, cord entry radii, pads and hardware sizes.
- [ ] Required retention force, safe tightening torque and physical test method.

## Implementation and first build

The four source targets are implemented with the pinned public Box, RoundedRectangle2D, Cylinder, Boolean, component, assembly and placement operations. The two independent poses use the same physical part definitions. The first run [52130354830](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52130354830) failed before CAD execution: the project descriptor listed the local import directory before the dependency directory, contrary to the sorted catalog order. The CI job took 8 s. Correct the import order only; do not change the test scope or geometric expectations.

The corrected descriptor build [52130460426](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52130460426) passed, including Pages review. The owner rejected the screw-operated mechanism in favour of automatic snap engagement. See [Change 0255](0255-festool-ct15-snap-latch.md).
