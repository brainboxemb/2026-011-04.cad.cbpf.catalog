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
diameter, split width and front hole diameter and depth independently. These calculations are for
the incomplete stage only; they exclude all unspecified finishing.

## Front and rear hole pattern

The four front centers are X ±50 and Z 20,120: a centered 100 × 100 mm
pattern. Each Ø12 hole is 3 mm deep. Mirror the applied cut across XZ
so the rear face has the same four holes. The expected axial intervals
are Y=-50..-47 and Y=47..50. The centered layout is the existing assumption.
Verify both end faces and the saved diameter and depth changes. The
actual front cap frame and feature mirror remain to be verified.

## Local geometry checks

Check the three half-cylinder walls at their individual stations and all
eight cylindrical recess walls. Rays from the front and rear must hit
their respective blind floors, not pass through the block. The saved
pitch edits move the walls to independently calculated centers without
changing the volume; diameter and depth edits also check every affected
wall and floor. These checks do not infer geometry from the CAD result.
