# BusPrint original design reference

The owner supplied `BusPrint_mout_v0p9.scad` on 2026-12-13. Retain the file unchanged, including its original line endings, for both the mounting system and drilling template. It is an independent historical source, not a CBPF build input.

SHA-256: `a44e77fc99f7e15ca39661add1cdd21c104a400cb40a31a8aa5091e8c9e4a1fc`.

## Original mesh comparison

Generate each original printable output with OpenSCAD 2021.01, for example:

```sh
openscad -D 'view_mode="base_only"' -o base_only.stl BusPrint_mout_v0p9.scad
```

| Mode | Closed solids | Tessellated volume (mm³) |
|---|---:|---:|
| base_only | 1 | 3002.2744178927837 |
| clamp_only | 2 | 5283.8803217918 |
| drill_template | 1 | 4831.2789242545905 |
| drill_template_L | 1 | 1857.6394621272955 |
| drill_template_R | 1 | 1879.6394621272957 |

All five meshes were watertight. These are comparison measurements of the original polygonal outputs, not exact solid volumes.

## Deliberate change in the converted drill template

The original left crop starts at X=-42 and has width 23, so its inner boundary is X=-19. The right crop starts at X=18. The owner identified the asymmetry as a likely source error. In the new design reflect the right crop about X=0. Use a single split-distance definition of 18 mm; both pieces are 23 mm long at the default PCB length.

For the corrected independent OpenSCAD comparison only, make a temporary copy and change the left crop width expression from `pcb_l/2 + ext_x - 18` to `pcb_l/2 + ext_x + 1 - 18`. Do not edit the retained source. The regenerated left mesh was watertight, one solid, bounds [-41,-12.5,0] to [-18,12.5,10], volume 1879.6394621272957 mm³. This equals the original right mesh volume. No other design changes were made.

The future drill-template owner must refer to this source instead of duplicating it. See issue #467 and Change 0164.
