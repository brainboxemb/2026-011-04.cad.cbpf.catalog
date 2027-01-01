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
3·π2²·40/2. Before drilling: 1271623.836135052377 mm³. Four Ø12 holes
subtract 4·π6²·100, giving 1226384.901923359372 mm³.

Expected envelope is 142 × 100 × 142 mm with one closed solid.
Tolerances: 0.01 mm and 0.05 mm³. Verify edits to pad height, rib
diameter, split width and front hole diameter independently. These calculations are for
the incomplete stage only; they exclude all unspecified finishing.

## Front hole pattern

The supplied diameter is 12 mm. The draft uses four circles from one
rectangular sketch pattern with centers X ±50 and Z 20,120. The 20 mm
edge inset and full 100 mm cut depth are provisional, not supplied dimensions.
The front sketch uses the original extrusion cap reference, with one cut
into the block. The independent volume assumes four nonintersecting through
holes. The front cap coordinate system and final geometry must be verified.
