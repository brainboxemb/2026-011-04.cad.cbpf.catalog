# Acrylic Letter Clamp

The frame surrounds the top and sides of a 60 × 10 mm slat. Two independent
hooks extend 4 mm inward under its edges; there is no lower crossbar.
The nominal open gap between hook tips is 52 mm. The frame is 30 mm long
along the slat and the jaws are 18 mm long. The wooden reference is 100 mm long.
The acrylic rests directly on the frame. Each key enters from the central opening and slides outward; the wide inner end resists outward withdrawal. Inward retention remains untested.

| Check | Method and expected result |
|---|---|
| AC-01 | Four closed solids; frame X ±33.2, Y ±15, Z−3.2 to 13; wood Z0–10 |
| AC-02 | Independent rounded volumes: frame 5407.17954 mm³, each jaw 607.42846 mm³ |
| AC-03 | Section: 4 mm nominal underlap per side, 52 mm open gap, hook top Z−0.2, 3 mm hook thickness before rounding; 1 × 1.5 mm insertion ramps |
| AC-04 | 60 mm between pads, 60.4 mm between main leg faces, 1.5 mm pad height |
| AC-05 | Double dovetail wider at foot and towards central opening; top socket width 10 mm at X24, 5.4 mm at X33.2; nominal horizontal clearance 0.2 mm at equal Z |
| AC-06 | Letter interface: 60.4 mm between walls, 3.2 mm slot, frame top Z13 |
| AC-07 | R0.2 rounds on frame blank and jaw arm and opening corners; final guide edges remain open under CBPF #982 |
| AC-08 | No positive-volume intersections; linked jaw definition |

Independent CadQuery 2.8.0 reference executed locally at relative volume
tolerance 1e-7: all four solids valid and all six pairwise intersection
volumes zero. Existing CAD tolerances remain 0.0001 mm and 0.05 mm³.
The installed state does not prove top-down snap fit: each leg would need
approximately 4 mm outward deflection. Endwise installation is another
possibility if the wood end is accessible. Material, flex, actual grip and
inward jaw retention are not tested. No all-edge rounding or production
acceptance is claimed.

## Acrylic character review
The default H is a separate 3 mm solid at Z13–16, centered in X/Y. Its
nominal outline width is tied to wood_width_mm (60 mm), with a longitudinal
character_offset_mm input. The DejaVu Sans Bold H outline has font-unit
bounds X188–1526 and Y0–1493 and polygon area 1,314,898 square font units
(from the installed font, independently read with fontTools). The scaled
volume is 1,314,898 × (60/1338)^2 × 3 = 7932.381507772125 mm³.
The default H has straight stems that reach both jaws. Other glyphs are
source-selectable but their actual contact with both jaws is not established;
longitudinal offset may need adjustment. String selection is a Python source
input, not a CAD-table parameter in the pinned CBPF version. Test the default
H in SolidCraft before accepting this revision. No verification tolerance
changes.
