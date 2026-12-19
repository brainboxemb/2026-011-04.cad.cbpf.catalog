# BusPrint mount — verification

The base mounts a 64 × 25 mm PCB above a wooden support. The base and both clamps are independent printable targets. The installed assembly and drill templates have separate verification contracts.

| Check | Independently expected result | Method and limit |
|---|---|---|
| Bounds | X −41..41, Y −12.5..12.5, Z 0..4 mm | Solid bounds, ±0.0001 mm |
| Fixing holes | Six Ø3.4 mm through bores; X ±28 at Y −0.5, X ±35.5 at Y ±6 | Cylindrical walls and clear axes, ±0.0001 mm |
| Material volume | 3003.0371434285585 mm³ | CAD solid volume, ±0.01 mm³ |
| Connectivity | One closed solid | Body count and closed status |
| Saved base | No editable CAD inputs; all six fixing stations retain their nominal positions | Reopen the saved document and repeat independent geometry checks |

The nominal analytic volume is the plate (82 × 25 × 2), less two 18 × 14 through openings and the 20 × 14 notch, plus the 180 mm³ overlap correction (the notch overlaps each connector opening by 5 × 9 × 2 mm), plus the six spacer extensions of 2 mm, less the six Ø3.4 through bores of height 4 mm. The independent retained OpenSCAD mesh is faceted and is not the exact analytic volume target.

The original OpenSCAD source is retained unchanged in the reference directory. See [clamp-reference.md](clamp-reference.md) for the independent mechanical and engraving volume references. The clamps expose only label size and engraving depth. Verify each clamp's three bore axes, bounds, closure, and volume, then change label size 5→4→5 mm and engraving depth 0.6→0.8→0.6 mm with edited-state reopen and floor measurements. The candidate uses provisional DejaVu Sans Bold; exact source font matching remains open under runtime issue #54.
