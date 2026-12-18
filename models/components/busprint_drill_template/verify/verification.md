# BusPrint Drill Template — verification

The tool locates mounting screws and has alignment marks along the long
edges. The reference is the original OpenSCAD file retained by the
[BusPrint Mount](../../busprint_mount/reference/BusPrint_mout_v0p9.scad).
The owner approved symmetrical end crops at X=±18 mm.

| Property | Full | Left | Right |
|---|---:|---:|---:|
| X interval (mm) | −41..41 | −41..−18 | 18..41 |
| Y interval (mm) | −12.5..12.5 | same | same |
| Z interval (mm) | 0..10 | same | same |
| PCB guide bore Ø3.4 | 2 | 1 | 1 |
| Wood guide bore Ø2.3 | 4 | 2 | 2 |
| Volume (mm³) | 4835.884303 | 1881.942151 | 1881.942151 |

Measure one closed solid per target. Bounds, bore centers and axial
intervals must agree within 0.0001 mm; volume within 0.01 mm³.
Guide centers are X=±28, Y=−0.5 (PCB) and X=±35.5, Y=±6 (wood).
PCB guide top is Z=6.65 and wood guide top is Z=10. All through bores
have 0.5 mm deep underside recesses: Ø5 and Ø3.8 respectively.

## Independent volume

The full plate starts at 82×25×2 mm less two 18×14 mm openings.
Each end crop starts at 23×25×2 mm less one 5×14 mm opening.
Each end contains one Ø8 guide from Z=2 to 6.65, and two from
Z=2 to 10. Subtract the three bores and their enlarged underside
recesses from the corresponding heights.

The edge diamonds are half squares (side 1.5 mm; side 2.5 mm at
Z=0..0.4). Their total removed volume per end is 6.1 mm³.
Each round mark removes a half cylinder of radius 0.75 mm over
Z=0..2. The spherical relief is a half-disc with radius
sqrt(1−(z+0.1)²); subtract only the area outside that existing
half cylinder until z=sqrt(1−0.75²)−0.1. The two round marks
remove 4.003968319 mm³ per end.

The analytic volumes are independent of SolidCraft. The original
50-segment OpenSCAD mesh volumes differ from exact circular geometry.
The only saved input is wood drill diameter. Verify 2.3→2.5→2.3 mm, save/reopen the 2.5 mm state, and check the fixed bore stations, 3.8→4.0→3.8 mm underside counterbores, volumes and alignment marks. From below, ray-pick the through marks and the independently calculated diamond and spherical relief depths. Visual review remains required.
