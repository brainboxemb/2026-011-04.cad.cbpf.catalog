# Change 0148 — Star Knob revolved blank

Step0046 / #437. First user-requested modeling checkpoint only, separate from MAIN promotion #436. Source: supplied drawing and XZ sketch screenshots, [tutorial](https://www.youtube.com/watch?v=4-Mcu9bwIks). Video playback unavailable; dimensions are interpreted from drawing. Provisional part name Star Knob.

## Design
Five independent inputs: height 35, head Ø44, stem Ø28, straight head rim height 16, crown radius 130 mm. Interpret 16 as measured from the underside shoulder to the outer crown edge, not the apex. Crown center on Z axis at Z=35-130. Rim at 33.124939024 mm, shoulder at 17.124939024 mm. Sharp external section only; bore, scallops, R2 shoulder fillet, bottom chamfer and presentation deferred. One closed XZ sketch and a 360° revolve around Axis.Z.

## Source and verification
CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Read pinned model-authoring guide and ArcTo, cadmath.sqrt, revolve, component API and path/revolve examples. Use a true three-point circular arc with radius-derived coordinates (dimensionless square-root ratios), not an approximated spline. No private API. Model owner is enabled only on the unmerged draft review branch to make it eligible for TEST publication. It is absent from permanent lanes.

Verify one closed solid, extent ±22 mm XY / Z=0..35, nominal volume 36302.207523038 mm³, exact stem and rim cylinder radii and intervals. Independently calculate volume as two cylinders plus spherical cap; verify saved edits of head diameter and crown radius using the same design equations, with 0.0001 mm and 0.05 mm³ absolute limits. Check one revolve command. No complete finished-part STEP or manufacturing acceptance claim. Keep on draft branch until review; no change to DEV or MAIN during ongoing promotion.

## First checkpoint correction and feedback loop

Initial exact head `abaab4e5d55aa87319c00fdf8425b5712a0a89bc`, run 48959677741: 309 build tests, full blank check and two parameter edits passed; CAD 0.96 s, pipeline 14.41 s. The first implementation interpreted the final drawing Ø54 as the initial head diameter. Maintainer clarified that the tutorial starts with radius 22 mm (Ø44); defer interpretation of Ø54 until the later profile. Correct the design input and independently computed expectations, not the tolerances. The diameter edit now uses 48 mm. Use the existing full model build only for the next iteration (no infrastructure source changed) and request the existing TEST candidate artifact. Actual rolling TEST Pages publication remains disabled in the trusted MAIN workflow; no activation or bypass. Keep the candidate draft; no merge or permanent activation.

## TEST candidate eligibility

Full corrected R22 run 48961000297 passed (CAD 1.01 s, pipeline 15.44 s; two parameter edits). The existing rolling publisher excludes process-disabled owners. For review only, set `process: true` on this draft branch; do not merge. No model or verification inputs change. The owner-authorized TEST activation is tracked separately in #439 / Change 0149.

## Review presentation checkpoint

Change 0158 installs automatic TEST publication. The first automatic review
used the unchanged R22 candidate, CI 48961996130 attempt 2, artifact
16619134418, publication 48981025762 and Pages 48981080228.
The TEST plan records the exact source and 52 public variants, including Star
Knob; MAIN, DEV and EXP generated subtrees are unchanged by that publication.

For the second review, add one orthographic side snapshot and its model-page
caption so the crown and shoulder are easier to inspect. Use the existing
model-local snapshot and extra-view contracts (HUB75 coupler and Flex Bench
Dog). Select only Star Knob, no infrastructure tests, with the same full CAD
verification. The geometry source, parameters and independent tolerances
remain unchanged. Acceptance: one selected model; all existing checks pass;
side.png is present and the TEST page shows the exact new source and image.
The model remains a draft and is not accepted for DEV or MAIN.

## Tutorial reference image

Use the existing image downloader repository (`brainboxemb/tool.image.downloader.PRV`), request branch `request/star-knob-thumbnail`, successful run 48982815996, result commit `03429f290994257499cebe656a1b86f3cb318770`. Transfer the exact original JPEG and 320 px WebP blobs, then use the same linked local asset convention as Wall Hook. No change to CAD geometry, verification or the shared website renderer.
