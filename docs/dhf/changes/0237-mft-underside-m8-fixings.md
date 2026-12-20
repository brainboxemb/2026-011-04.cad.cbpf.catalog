# Change 0237 — Correct measured MFT fixing locations and corner cuts

| Field | Value |
| --- | --- |
| Status | Revised measured geometry and fit gauge implemented; full candidate verification pending |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Model four metal M8 insert interfaces, use 10 mm depth for now, and correct all four corner cuts to 30 × 30 mm |
| Controlling issue | [#535](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/535) — Simple MFT prototype |
| DEV base | `dfd817046b4b63489b244a64320944d56295e304` |
| Dependencies | Shared SimpleMFT component; CBPF step0159 at 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f |

## Summary

The actual MFT worktop has four metal M8 threaded inserts in its underside. The CAD model omits these interfaces. Add their measured positions and a provisional 10 mm blind thread depth to the shared worktop component. Correct the four corner chamfers from the photo-derived 20 mm to the measured 30 mm along each adjoining edge. Represent the threaded interface without inventing the external insert geometry.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| No underside fixing locations. | Four M8 fixing interfaces, opening from the underside (Z=0). |
| Four 20 × 20 mm corner cuts were estimated from photos. | Four measured 30 × 30 mm corner cuts at 45 degrees. |
| Worktop and its assembly use the same component. | Retain that shared definition; no duplicate board or assembly-specific cuts. |
| Insert outside dimensions and construction have not been measured. | Cosmetic M8 thread with a nominal 6.8 mm cylindrical core; no separate metal body, recess or helix until measured. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Place one blind M8 threaded hole in each corner region, 52 mm from the left/right edge and 136 mm from the front/rear edge. |
| R2 | Use a provisional 10 mm depth from Z=0 towards +Z. On the 18 mm stock this leaves 8 mm closed above each hole. |
| R3 | Use one applied hole and a 2 × 2 rectangular feature pattern. Keep dimensions derived from the worktop size. |
| R4 | Retain all dog holes, slots, top opening bevels, nominal board envelope, MDF presentation, assembly positions and existing fixed parameter exposure. |
| R5 | Keep original STEP reference bytes and adjust the independent current-boundary oracle for the deliberate new holes and larger corner cuts. |
| R6 | Do not model unmeasured outside insert diameter, flange, installation pocket, material volume or strength. |
| R7 | Each of the four external corners must have a 30 mm equal-leg chamfer through the full 18 mm stock; retain the 805 × 555 mm envelope. |

| R8 | Provide a separate 3D printable 2 mm fit gauge with perpendicular locating lips, clearance hole at the measured station and a 10 mm witness pattern. Two mirrored configurations cover all four corners. |

## Verification

| Check | Covers | Method and expected result |
| --- | --- | --- |
| Geometry and access | R1, R2 | Four axes at X=±350.5, Y=±141.5 mm; core radius 3.4 mm, Z=0..10 mm. Existing cylindrical wall and bottom-entry ray checks must find the blind floors. Position and depth tolerance 0.01 mm; existing sampled axial-centroid allowance 0.02 mm. |
| Source and native commands | R3 | One public ThreadedHole, one rectangular pattern, no extra bodies or independent coordinates in the model. Expect one native hole and one additional rectangular pattern. |
| Independent volume and topology | R4, R5 | Remove 4π(3.4 mm)²(10 mm) and 2(30² − 20²) × 18 mm³ from the accepted volume; retain 0.05 mm³ limit, complete old boundary checks and all original opening counts. Add four cylindrical walls, four flat floors, eight circle edges and four seams to the independent expected current boundary. |
| Consumer verification | R4 | Under Change 0238, build the standalone worktop first. Then build exactly the six reviewed targets: `simple-mft`, `mft-fixing-gauge`, `mft-fixing-gauge-right`, `mft-worktop-805`, `mft-work-surface-assembly` and `simple-mft-assembly`, all at full profile. Preserve fixed model parameters and assembly edit/save/reopen, contact and reference checks. |
| Corner cuts | R7 | Independent eight-edge stock outline, chamfer endpoints at 30 mm from the adjacent uncut edges, full-height face areas and complete boundary match. |
| Fit gauge | R8 | Two single-body STL targets; independently verify the 2 mm base, locating planes, 30 mm relief, Ø8.5 mm hole, 10 mm witness grid and volume. Physical print and fit remain open. |
| Review | R6 | Document provisional depth and unmeasured insert exterior. Do not claim physical manufacture, fastener fit or load verification. |

## Out of scope

Separate metal inserts, flange/recess geometry, screw length, mounting brackets, new holes in the right extension, actual loaded strength, model parameter policy, toolchain updates, NRK and unrelated CI changes.

## Rollout

1. Reserve this change and confirm the pinned ThreadedHole, at and rectangular_pattern contracts.
2. Update the shared worktop and independent verification contracts. Add an underside review view.
3. Build the standalone worktop first, then the reviewed six-target request; inspect the actual native output. Preserve the historical reference.
4. Integrate with /merge after exact candidate passes; verify ordinary and independent DEV. Do not include this change in the preceding infrastructure promotion.

## Risks and rollback

The thread is an interface representation, not a manufacturing specification of the metal insert. Check that the selected hole implementation has a flat 10 mm floor and native feature history; do not silently substitute guessed geometry. Revert the bounded change through the usual PR policy if the complete worktop or assembly contract fails.

## Open questions

- [ ] Maintainer to confirm actual usable thread depth (10 mm assumed).
- [ ] Measure insert outside diameter, flange/recess, material and installed length if a separate physical metal body is needed.
- [ ] Actual candidate and permanent acceptance.
- [ ] Print the two gauge configurations and check the actual underside inserts. The initial Ø8.5 clearance and 8 mm lip height are design choices, not measured hardware dimensions.

## Source review

The pinned public contracts for ThreadedHole, Hole.at and Shape.rectangular_pattern were read along with the pinned hole and pattern examples and native tests. The shared board derives the fixing centers from the width and depth and uses one M8 seed. The existing dog holes, slots and their top lead-ins remain unchanged. The independent geometry checks require four new blind cores and their complete boundary, including the 1452.672443020 mm³ reduction from the bores and 18000 mm³ from the larger corner cuts. The original STEP is not changed. The new underside views are for review, not additional physical evidence.
