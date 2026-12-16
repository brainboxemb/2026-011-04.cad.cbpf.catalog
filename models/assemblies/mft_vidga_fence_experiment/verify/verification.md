# MFT VIDGA fence experiment — verification

The provisional rail is used directly as the fence. Three linked PETG
brackets support its bottom and rear faces. The rail front overlaps the worktop edge by 3 mm (Y=-3), with its
bottom at worktop height.

| Check | Expected result |
| --- | --- |
| Rail | 1000 × 15 × 22 mm, one closed body |
| Bracket | 40 × 18 × 48 mm at 18 mm worktop thickness, one closed solid |
| Bracket volume | 18454.613984703 mm³ (section, ribs, minus both cuts) |
| Side fixing | 8.5 mm slot, 4 mm vertical travel, centre Z=-13.5 |
| Lower track fixing | 4.5 mm bore through the 6 mm shelf at Y=4.5 |
| Assembly | Rail and three linked brackets at 208.9, 458.9, 708.9 mm; no positive-volume intersections |
| Edit | Worktop 22 mm, then 18 mm; shelf and gussets follow |

CAD acceptance limits: 0.01 mm for bounds and placement, 0.05 mm³ for
analytic volume. The bracket STL is oriented with a flat side on the bed.

Actual rail dimensions, fastener fit and access, print strength, fence
straightness and saw-guide clearance remain open. No cutting use or
permanent integration has been approved.

## Installed review

The installed target reuses the accepted work surface and support frame.
Check all 17 bodies against the independent existing placement contracts
and the translated experimental fence contract, with no positive-volume
intersections. Saw-guide clearance is not claimed; the guide is omitted.
