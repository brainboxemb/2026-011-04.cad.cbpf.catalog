# Change 0243 — Anchor the MFT seam supports to the existing M8 inserts

| Field | Value |
| --- | --- |
| Status | Initial geometry approved; finishing under verification |
| Date | 2026-12-21 |
| Author | ChatGPT, at maintainer request |
| Decision | Redesign the straight supports first; review the corner brackets separately |
| Issue | [#535 — Simple MFT prototype](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/535) |
| DEV base | `32db5a738c0545c3c7063970d79526ac50013f27` |
| Dependencies | Changes 0237 and 0239; existing 27 × 18 mm steel rails; CBPF step0159 (`4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f`) |

## Summary

The existing seam brackets have two optional wood screw seats but do not reach the actual M8 inserts. Replace them with open, ribbed supports reaching the right-hand pair of measured inserts. Keep the 195 mm extension supported by the same rails and preserve both rail and board datums. Review the first support design before modifying the left corner brackets.

## Current and intended construction

| Current | Initial design for review |
| --- | --- |
| 75 × 35 mm inward tapered block, height 33 mm | 125 mm along rail; 133 mm inward; 33 mm high, open frame with two 6 mm wide webs |
| Rail foot spans stations 750–825 | Foot spans 700–825; 6 mm thick under 18 mm rail depth |
| Rail holes at stations 762.5, 812.5 | Rail holes at 712.5, 812.5, aligned with existing round openings |
| Two Ø5.5 wood screw seats | One Ø8.5 bore through a 5 mm flat seat, Ø18 access from below for head/washer |
| One symmetric bracket copied twice | Two handed configurations of one component; same rail span and mirror-symmetric outline |

The actual insert is at world X=350.5 and Y=±141.5. The rail back webs are at Y=±259.5; the inward reach to the screw axis is 118 mm. The bracket starts at world X=315.5 on the front and X=440.5 on the rear (rotated 180°). Thus the local screw coordinates are (35,118) and (90,118). Both span the original board/extension seam at X=402.5, with 38 mm of rail-foot length on the extension side.

Top view of the front bracket (dimensions in local coordinates; not to scale):

```text
    inward Y
       ^
  133  +---[ 30 mm pad ]---+
  118  |       M8          |
  103  +--+-------------+--+
          |             \
          |     OPEN     \
          |               \
    5  +--+----------------+----+
    0  +---O----------------O---+ -> X
  -18  +------------------------+
       0  12.5             112.5 125
```

The two full-height webs are 6 mm wide measured along X. Each starts between the two rail bolt paths and ends at an edge of the pad. The hole is bored from the print-bed side; the washer bears on the flat underside of the 5 mm top seat. The first square-edged design passed all four CAD targets in run 50753468113. The maintainer approved the main shape and requested corner rounds and chamfers. Finish with R2 at the window, rail shoulders, pad end and outer foot corners, 0.8 mm exposed horizontal rim bevels and 0.4 mm bore-mouth bevels. Preserve rail and washer seats, the rail-wall/foot joint and almost collinear pad-to-web side transitions. No rib-height or material reduction requested. The sketch is a prototype, not a load-rated bracket.

## Requirements and independent verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Both support bores must be coaxial with the right-hand M8 insert cores. | Standalone centers (35,118), (90,118); installed axes (350.5,±141.5); position tolerance 0.01 mm. |
| R2 | Retain rail seat and both round-hole connections and span the seam. | Local foot X=0..125, Y=-18..0, Z=0..6; bores at X=12.5,112.5, Z=19.5, diameter 8.5 through 5 mm wall, with 0.4 mm entry bevels at both ends. Installed rail stations 712.5,812.5. |
| R3 | Use an open connected frame instead of a solid inward block. | One closed body, bounds (0,-18,0)..(125,133,33); independent CadQuery 2.8 finished reference volume 94152.325206 mm³, 0.01 mm³ limit. Verify both handed models and the interior opening. |
| R4 | Provide a flat washer seat and driver access. | Ø18 cylindrical access Z=0.4..28 and Ø8.5 bore Z=28..32.6, with 0.4 mm entry bevels, no material along the axis. Physical washer, socket/driver and bolt length are [TO CONFIRM]. |
| R5 | Keep worktop, left corners, inserts, coupler, rails, fence and guide unchanged. | Exact unchanged source except support configuration, shared assembly placements, affected contracts and descriptions. Test full support frame and complete assembly, including existing interference, edit and reopen checks. |
| R6 | Preserve useful design parameters and provide the two printable configurations. | Independent parameter edits and restore; exact front/rear target entries, STL and TEST views. |
| R7 | Do not claim physical strength or support-free manufacture. | Review print orientation, head-seat bridging and PETG stiffness/creep after CAD; no load rating without physical tests. |

## Out of scope

Redesign of left corner brackets, drilling extra holes in either board, changing the rail geometry, selecting final fastener lengths, load testing, CI changes or promotion to MAIN.

## Rollout

1. Reserve this request and inspect the pinned public Path2D, sketch extrusion, Hole, CounterboreHole and feature pattern APIs.
2. Implement the two handed configurations, verify standalone geometry and publish the exact TEST targets for review.
3. Update installed positions, assembly contracts and independent edit/interference checks. Build only the changed support variants, support frame and complete assembly.
4. Apply the requested R2 rounds and edge/bore bevels. Do not merge until the finished geometry and affected checks pass.
5. Address the two left corner supports in a separate approved change.

## Risks and rollback

The long lever arm changes the load path. A geometrically valid part may still flex or creep. The provisional 10 mm insert depth does not establish a safe bolt length. The 18 mm access pocket is a design choice pending a real washer and tool check. Keep old references in history, and leave the accepted DEV design untouched until the candidate is approved.

## Open questions

- [ ] Physical insert depth, washer and bolt dimensions; actual printer fit.
- [x] Main open-frame shape approved after TEST review.
- [ ] Review finished bevels and rounds.
- [ ] Independent CAD and assembled fit checks.
- [ ] Physical prototype and load evaluation.


## Geometry robustness correction

The nominal vertical rib edge becomes almost collinear after an independent fixing-X edit. For each fixed handed configuration, align the adjacent rib root with the corresponding pad edge and omit the redundant intermediate vertex. This preserves the nominal geometry of both supports and changes the edited geometry intentionally. Recompute independent edit volumes with the same CadQuery reference process. Retain all fastener axes, web width, pad geometry, access checks and original tolerances.
