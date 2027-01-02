# Split Clamp Block — initial verification

The front is the XZ plane, looking along positive Y from negative Y.
Z=0 is the bottom, and the bore center is at X=0, Z=70.
The main body spans X ±70, Y ±50 and Z 0–140. The bottom slit spans
X ±4 and meets the bore. The top pad is centered on XY at Z=140.
The three rib axes lie at X=-70, Z=78,88,98, and span Y ±20.
The side, pitch and centered positions are provisional.

## Independent calculation

The rounded square area is 140² - (4-π)20². Subtract the central
circle π45² and only the portion of the 8 mm slit outside that circle.
For slit half-width a=4 and bore radius r=45 the removed slit area is
2a·70 - a√(r²-a²) - r² asin(a/r). Multiply the remaining area by 100.
The pad adds (32·16 + π8²)·2. Three half cylinders add
3·π2²·40/2. Before drilling: 1271623.836135052377 mm³. Eight Ø12 blind holes
subtract 8·π6²·3, giving 1268909.500082350802 mm³.

Expected envelope is 142 × 100 × 142 mm with one closed solid.
Tolerances: 0.01 mm and 0.05 mm³. Verify edits to pad height, rib
diameter, split width and front hole diameter and depth independently. These calculations describe the stage before the housing seams.
The current target includes the seams calculated below and excludes final fillets.

## Front and rear hole pattern

The four front centers are X ±50 and Z 20,120: a centered 100 × 100 mm
pattern. Each Ø12 hole is 3 mm deep. Mirror the applied cut across XZ
so the rear face has the same four holes. The expected axial intervals
are Y=-50..-47 and Y=47..50. The centered layout is the existing assumption.
Verify both end faces and the saved diameter and depth changes. The
front cap frame and feature mirror were verified in run 53267638782.

## Local geometry checks

Check the three half-cylinder walls at their individual stations and all
eight cylindrical recess walls. Rays from the front and rear must hit
their respective blind floors, not pass through the block. The saved
pitch edits move the walls to independently calculated centers without
changing the volume; diameter and depth edits also check every affected
wall and floor. These checks do not infer geometry from the CAD result.


## Housing seams before final rounding

The left-side U groove has outside width 56 mm, a 1 mm line, outside
lower radius 8 mm and inside radius 7 mm. Its outer bottom is at Z=70.
The two curves are concentric at the lower corners. Cut 3 mm inward.
The upper ends extend beyond the material; the upper closure is not
part of the part geometry.

Continue each vertical leg across the top and down the right side.
The two XZ cutting sections are separated by the 54 mm inner span and
each is 1 mm thick. The floor is 3 mm inward, with two R17 corners
concentric to the original R20 corners. The left leg starts at Z=78
where the U groove becomes straight. The right leg extends beyond the
bottom; the rounded housing determines where it stops cutting material.
The second section is a mirror of the applied first wrap cut.

The nominal removal is 2034.220918648 mm³: the lower U area
(40 + 7.5π) × 3, plus two 1 mm thick sections. Each section removes
126 + 300 + 300 mm² of straight strips, π/2 × (20² − 17²)
of upper corner material, and the right lower circular segment
(400 asin(√111/20) − 17√111)/2. Overlapping cuts at the left
wall are counted only once. The ribs, pad and holes do not intersect
these cutting regions. Nominal volume after seams: 1266875.279163703 mm³.
Use the same envelope and existing tolerances. The saved span and depth
edits check the independently calculated removed volume, in addition
to the seven previous edit checks.

The 8 mm end rounding, 2 mm split and bore rounding, 1.5 mm pad
rounding, 2 mm rib ends (try exact radius), 1 mm hole rims and
1 mm narrow-groove rounding are the next finishing operations.
They are not included in the current volume target.

## Final edge treatments — candidate

The finishing order and radii follow the tutorial: outer ends R8, bottom split R2, bore rims R2, pad rim R1.5, rib ends R2, eight hole rims R1, seam lips R1. Select the corresponding original edges, not every edge of a cap. Tangent chains include the rest of the outer perimeter and seam lips. Point picks are fixed initial locations in the owner frame; their saved parameter behavior must be checked. The independent CadQuery reference, built from the dimensions without reading CBPF output, accepted R1.99 rib ends but refused the exact R2 nominal fillet. The nominal R2 candidate volume is the analytic limit of the separate rib end blends (1251673.7637018461 mm³). This is a proposed target, not a passed result. The remaining straight rib walls are 36 mm long, and each shallow hole has a 2 mm straight wall below its rounded entrance. Retain all nine parameter checks using independent finished-state reference volumes. Do not approve a different radius or a missing edge without recording it.

SolidCraft 0.79.0 refused the exact R2 rib-end fillet (run 53275887255): the rolling ball spans the entire end face. It reports R1.999 as feasible. Use R1.99, the tutorial value and the independently verified CadQuery radius. The finished reference volume is 1251673.9786191923 mm³, with 36.02 mm straight rib walls. The same nine saved edits retain the original independent tolerances.
