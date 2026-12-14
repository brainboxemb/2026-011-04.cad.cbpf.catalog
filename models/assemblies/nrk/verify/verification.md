# NRK — preliminary panel verification

All 23 solid occurrences are represented by the candidate CBPF assembly.
This is nominal development verification, not full product acceptance. The original component names and functional datum relationships
are still being recovered.

## Nominal checks

| Part (reference solid) | Section in its local frame | Placement |
| --- | --- | --- |
| Base (18) | 400 × 361 × 12 mm, four R1 corners | Center (0, 180.5, 6), horizontal |
| Rear (17) | 400 × 272 × 12 mm, R1, full-width groove 12.5 × 4 mm | Center (0, 363.25, 127.75), X rotation 90° |
| Inclined sheet (19) | 399.5 × 426 × 5 mm | X rotation −45° |
| Upper (23) | 400 × 108 × 12 mm, R1, full-width groove 8.5 × 4 mm | X rotation 15° |
| Detached (12) | 399 × 540 × 12 mm, R2, Ø5.5 bore 31 mm from lower edge | X rotation 90°, separate original position |
| Support pair (1, 2) | 70 × 60 × 12 mm maximum, R1, symmetric sloped profile, groove 12.5 × 6 mm | Centers X ±165, Y 28.25, Z 183; one shared definition |
| Fastener rail (13) | 400 × 30 × 12 mm, R1, Ø5.5 bore, 8 mm across-flats hex recess 4 mm deep, six R1.5 reliefs | Center (0, 6, 27), X rotation 90° |
| Perforated panel (21) | 400 × 400 × 12 mm, R1, 300 × 110 mm window, 47 slots and 12 bores | Center (0, 159.895741924, 358.269488358), X rotation −45° |
| Upper cross panel (15) | 400 × 50 × 12 mm, R7 tab roots, R1 corners, 193 mm wide relieved recess 4 mm deep | Center (0,25,183) |
| Lower cross panel (16) | 400 × 185.5 × 12 mm, 196 × 133.5 mm relieved opening, two 60 × 8 mm slots at 75 mm pitch | Center (0,136.25,106) |
| Stepped block (20) | 196 × 164 × 169 mm envelope, 149 mm base, 20 mm raised top and separate polarity marks | Origin (-0.075617781,94,12) |
| Right cover insert (3) | 105.1 × 138.5 × 2 mm, six R1 corners and two R2.6 semicircular reliefs | Center (161.657094588,111.25,153.416342947), Y rotation 30° |
| Side panels (14, 22) | 406 × 610.518 mm envelope, 12 mm thickness, 4 mm internal routing, 120 mm hand opening with R15/R140 crown | Mirrored, centers X ±202 mm; common local cabinet datums |
| Left stepped cover (10) | 105.1 × 138.5 × 12 mm, 30° related rebate steps, 4 mm and 6 mm top lands | Center (-159.157095,111.5,149.086216), Y rotation −30° |
| Left upper handle panel (9) | 138.5 × 127.5 × 12 mm, R1, one 25 mm square, two 18.3 × 15.5 mm relieved openings at 29.6 mm pitch and one 60 × 25 × 4 mm underside recess | Source local frame |
| Right upper handle panel (5) | 138.5 × 127.5 × 12 mm, R1, distinct relieved connector and counterbore layout | Source local frame |
| Right recessed cover (6) | 105.1 × 138.5 × 12 mm, two underside rebates, three-level connector recess | Source local frame |
| Rear brackets (4,11) | Common rounded stock with distinct 4 mm seating pocket | Source cabinet datums; Y 182.5 and 182.75 mm |
| Front brackets (7,8) | 102 × 291 × 12 mm envelope; handle seat and lower cross-member groove | Source cabinet datums; Y 40 and 40.25 mm |

The baseline checks require 23 closed solids, independently matched
by their world bounds and volume. The diagnostic tolerances are 0.001 mm
and 0.01 mm³, chosen for reconstruction of the analytic STEP geometry,
not as physical manufacturing limits. Exact centers and volumes are
recorded in model.expected.yml and reference/README.md.

## Further checks before acceptance

Check the groove planes, bore axis and clear bore, full contour geometry,
all 23 solids and their functional interfaces. The first independent exported STEP comparison is recorded in
`reference/export-comparison-20261214.md`. Test edited shared dimensions, saved
state, reopening and recovery of nominal geometry. Final parameter
relationships and product tolerances require design review. No completed
assembly, interference acceptance or editability claim is made by this
checkpoint.

## Standalone part targets
Each of the 22 distinct parts has a separate catalog and Remote target. The nominal part checks use the independent source solid transformed back into its machining frame. Each target must produce one closed body with the local envelope and source volume in its matching `verify/parts/*.expected.yml`. It must publish its own independent dimensions. The assembly must retain all 23 original placements. The shared Support Panel has two occurrences but one standalone part definition. Saved parameter edits and automated full contour verification remain pending. The assembly contract checks the 23 occurrence frames, 22 definitions and source-state overlap volumes.

## Source-state overlap inventory

The original STEP has 13 positive-volume intersections above 0.001 mm³, measured with independent Open CASCADE Boolean intersections. The following values describe the supplied geometry only, not approved interference allowances. Preserve them for reconstruction and review before deciding how to resolve them.

| Source solids | Part pair | Intersection (mm³) |
| --- | --- | ---: |
| 1, 7 | Right support / Right front handle bracket | 809.831226 |
| 1, 22 | Right support / Right side panel | 47.803519 |
| 2, 14 | Left support / Left side panel | 47.803523 |
| 3, 22 | Right cover insert / Right side panel | 2.354996 |
| 4, 6 | Right rear handle bracket / Right recessed cover | 577.994669 |
| 7, 22 | Right front handle bracket / Right side panel | 0.039720 |
| 8, 20 | Left front handle bracket / Stepped block | 119.176953 |
| 10, 14 | Left stepped cover / Left side panel | 2.329317 |
| 14, 15 | Left side panel / Upper cross panel | 108.562254 |
| 14, 16 | Left side panel / Lower cross panel | 1.178018 |
| 15, 22 | Upper cross panel / Right side panel | 108.562252 |
| 16, 20 | Lower cross panel / Stepped block | 111.353148 |
| 16, 22 | Lower cross panel / Right side panel | 1.178019 |

The named automatic exploded view is a presentation-only review aid; the default physical state is unchanged. The native contact regression remains failing at source solids 7/22 even though independent Boolean analysis of the exported geometry confirms the original overlap. See the export comparison report. Do not waive this expected contact.

## Provisional width edit

The owner retained the original perforated-panel reference. For this checkpoint, a 420 mm transverse panel width shifts the entire left and right side groups outward by 10 mm. The central stepped block stays fixed. The support occurrences remain linked; their original rotation and the 0.25 mm longitudinal handle offset are preserved. The lower cross-panel slots keep their cap centers 71 and 19 mm from the right stock edge. Restore 400 mm and compare against the original bounds, origins and volumes at the existing limits. These are reconstruction design assumptions, not confirmed Onshape constraints or manufacturing acceptance. The assembly contact gate must pass before these assembly edit assertions can execute. Base depth, thickness and changed-width contact acceptance remain separate checks.
