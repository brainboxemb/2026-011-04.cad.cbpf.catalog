# Change 0239 — Open up the MFT fixing gauge

| Field | Value |
| --- | --- |
| Status | Proposed for implementation |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Issue | [#535 — Simple MFT prototype](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/535) |
| Base | `e68ebf447db8d7fe602b6429779d88a8098dd4d7` |

## Objective and behaviour

Replace the eight separate witness holes with a cross through the existing circular opening. The circle must remain recognizable and locate the screw; the slots must allow the user to see the insert and alignment. Reduce printed material and the contact length of the long locating lip.

| Current | New |
| --- | --- |
| Ø8.5 mm hole and eight Ø2 mm witness holes | Ø8.5 mm opening with four 2 mm wide radial viewing slots, 24 mm total span in each axis. Retain the four circular quadrants between the slots. |
| Solid 2 mm plate | 52 × 74 mm central through-window, leaving the edge frame and material around the locating station. |
| Continuous 124 mm side lip | Two 24 mm locating pads with a 76 mm gap. Keep both pads integral with the plate. |
| 40 mm short lip | Unchanged. |

The window is X=10..62, Y=40..114 in the left-hand corner datum; the pads are Y=32..56 and 132..156. The nominal circle center remains X=52, Y=136. Mirror X for the right-hand version. The 74 × 158 mm envelope, 2 mm plate and lip thickness, 8 mm lip height and corner relief remain unchanged.

## Requirements and acceptance

| ID | Requirement and independent check |
| --- | --- |
| R1 | Circle radius 4.25 mm: test four diagonal rays against its remaining arcs. Vertical rays must pass through all four slots; verify 2 mm slot width and 24 mm total span. No witness holes. |
| R2 | The center window is open through the plate. Check its edges and retained frame with rays. Independently calculate the volume from the design, not observed CAD. |
| R3 | Both side pads locate X=0 (mirrored for the right hand); no lip at Y=80. Preserve short lip Y=0, plate Z=2, corner relief and one connected printable body. |
| R4 | Build the left target first at full verification, then both mirrored targets. Keep the existing public IDs and source structure; no unrelated MFT or CI changes. |

The new nominal volume is 15,701.8772 mm³ versus 24,688.2445 mm³ (36.4% less CAD material). This is a geometric estimate, not a sliced filament or print-time measurement.

## Implementation and risks

Use the existing polygon plate and Box lips, a rectangular through-cut and two narrow cuts through the circular hole. The pinned CBPF step0159 supports these operations in its model-authoring guide and public Box, cut, Hole, Hole.at, Polygon2D and Sketch.extrude contracts. Use both existing configurations and independent ray/volume checks. Print flat with the locating pads up; physical stiffness and screw clearance are not yet tested. Revert the bounded change if the independent checks fail. The dimensions of the new slots, window and pads are design choices for review, not measured hardware dimensions.
