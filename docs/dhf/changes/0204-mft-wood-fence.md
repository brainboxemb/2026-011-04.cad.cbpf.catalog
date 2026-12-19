# Change 0204 — Fit wooden fences to the MFT edges

| Metadata | Value |
|---|---|
| Status | Draft review |
| Author | Catalog development |
| Decision | Owner requested simple wooden fences and a rear screw stop, 2026-12-16 |
| Related | #535, rejected VIDGA candidate #536 |
| Base | d032c3fac1230e75e4e63586760d1674939348af |
| Dependency | CBPF S159 |

## Summary
Replace the experimental aluminium fence with two wooden strips fixed to the existing steel support rails. Lower the right end of the rear strip for the saw guide and fit a sliding stop to its raised section. Keep the existing work surface and support frame.

## Problem
The previous mounting arrangement is unnecessarily complex for the intended use.

## Behaviour
| Current | Intended |
|---|---|
| Aluminium profile and special mounts | Wooden strips bolted to the existing steel rails |
| Special rail stop | U-shaped printed stop with rear M6 screw |

## Requirements and verification
| ID | Requirement | Planned check |
|---|---|---|
| R1 | Rear strip 1000 mm, front support 250 mm, both 18 mm thick and extend 27 mm below the MDF; rear has a 700 mm high section and 300 mm lowered section | Measure component bounds to 0.01 mm |
| R2 | The raised rear section projects 12 mm above MDF; the lowered rear end and front support are flush with MDF | Inspect installed bounds and edge contact to 0.01 mm |
| R3 | Stop straddles the rear strip with 0.5 mm total clearance and rear M6 screw | Measure slot and screw clearance; inspect assembly |
| R4 | Retain work surface and support frame | Reuse existing definitions; inspect installed assembly |
| R5 | Publish separate review targets | Check exact TEST build and preview |
| R6 | Include the existing 800 mm Festool guide, with its bottom at worktop height | Guide spans X=321.9 to 506.1 mm, within lowered rear interval X=297.5 to 597.5 mm; front support spans X=289 to 539 mm at the MDF datum; no raised fence in the guide footprint |

## Out of scope
Production approval, physical strength, actual blade path verification, permanent integration.

## Rollout
1. Add an isolated, process-disabled review owner on a DEV-based branch.
2. Build the installed review and individual parts.
3. Review TEST with owner before permanent integration.

## Risks and rollback
M8 channel nuts and bolts require physical fit and retention checks. The guide rail must not rock or encounter the stop in its cutting path. Keep the accepted MFT unchanged; discard the review branch if rejected.

## Open questions
- [ ] Confirm front strip length and location; 250 mm centered under the guide is provisional.
- [ ] Confirm M8 channel nut fit, physical fastening and actual blade clearance.
- [ ] Confirm actual CAD build and TEST publication.

## Review correction — 2026-12-16
The owner rejected the first review because the guide was omitted and the rear strip was not lowered at the saw. Include the guide in the installed view and shorten the front strip. The 700/300 mm rear split follows the retained guide position; the shorter 200 mm front strip is a provisional choice. Keep the low section at MDF height, not above it. The physical saw and splinterguard path are not modeled.

## Second owner correction
Use the existing outward-facing M8 C-rails rather than screws into the MDF edge. Extend the wood 27 mm downward and drill M8 clearance holes at rail center Z=-13.5 mm. The rear strip is 57 mm high on the left and 45 mm on the right; the front strip is 57 mm high. Nominal mounting points avoid the left corner hardware and the seam support. Use ordinary M8 channel nuts and countersunk bolts; no new printed mounting brackets. Physical nut insertion and fastening remain to be checked.

## Third owner correction — front guide support
The short front strip must support the guide, not sit at the left end of the worktop. Center a 250 mm long, flush-height wooden support at the existing guide center X=414 mm. This covers the 184.2 mm guide width with 32.9 mm extra on each side. Its two M8 bolts at X=329 and 499 mm avoid the existing seam support. Remove the front corner relief, which is not needed at this position. The rear fence, stop and guide pose remain unchanged.

## Fourth owner correction — lateral guide support
The front support must also have a raised left shoulder, not only a flat bearing surface. Align the rear and front shoulders with the existing guide's nominal left edge at X=321.9 mm. Retain the 250 mm front width, giving a 32.9 mm raised left section and 217.1 mm lowered bearing section. Rear: 724.4 mm raised, 275.6 mm lowered. Both raised sections remain 12 mm above MDF. The shoulders provide nominal lateral locating faces; physical saw housing/blade clearance, squareness and fit must be checked before cutting. No change to steel rails, fasteners, stop or guide pose.

## Fifth owner correction — interchangeable wooden guide spacers
Replace the fixed guide shoulders with two identical removable stepped wooden blocks, one on each end of the guide. The front fixed base is flat at MDF height; the rear fixed base is lowered from X=289 mm onwards. Each removable block spans X=289–539 mm, is 18 mm deep, and has a 32.9 mm left shoulder rising 12 mm above its bearing surface. The bearing thickness matches the workpiece thickness: 6, 12, 15, 18 or 22 mm. Use 18 mm as the installed review default. The guide bottom is at worktop_thickness_mm + workpiece_thickness_mm, and the same thickness is passed to both blocks. The rear fence and M6 stop stay at the original 12 mm projection. No new fasteners or adjustment mechanism. Nominal geometry only; secure the blocks against movement and verify saw housing, blade clearance, actual stock thickness and squareness before use.

## Sixth owner correction — plain rectangular height shims
The removable part must be a plain rectangular offcut, not a stepped machined block. Restore fixed left locating faces at X=321.9 mm on both wooden rail-mounted bases. At the rear, preserve the 12 mm workpiece fence and its stop, with a local 32.9 mm long raised locating shoulder; at the front the same shoulder is integral to the fixed base. The fixed shoulders project 34 mm above MDF (22 mm maximum review stock + 12 mm locating margin). Each loose shim is a flat 217.1 × 18 mm rectangle of the selected stock thickness, seated to the right of the fixed locating face. Actual saw housing and blade clearance, shim restraint and squareness must be verified before sawing. This is a review geometry, not a release for use.

## Steel rail definition reuse clarification
The pinned CBPF S100 instance contract (retained in S159) shares a definition for equal parameters; copy() is a linked occurrence, not an independently resizable definition. The existing support-frame expectations already declare two long_rail occurrences at 1000 mm and two left_section occurrences at 259.5 mm. There are two required parameter configurations, not four separate authored profiles. Investigate the observed SolidCraft feature display separately; do not introduce a linked length edit that changes all occurrences.

## Seventh owner correction — straight-cut boards only
No stepped monolithic wood geometry, including the fixed bases. Use one rectangular rail-board definition with length, projection and hole layout parameters. Rear fence X=-370 to 221.9 (591.9 mm), 12 mm projection; identical front/rear locating boards X=221.9 to 321.9 (100 mm), 34 mm projection; identical front/rear bearing boards X=321.9 to 539 (217.1 mm), flush with MDF. All are 18 mm thick and independently fixed to steel with countersunk M8 bolts. The rear fence starts after the protruding corner insert, eliminating its pocket. The loose rectangular shims are unchanged. Board stock heights at nominal MDF are 57, 79 and 45 mm. Two bolts per short board and three for the long fence. No contour machining. Retain the accepted steel profile and guide pose. Shortened rear coverage and 100 mm locator width are provisional practical choices for fastener spacing. Physical support restraint and saw clearance remain open.

## Eighth owner correction — side-fastened printed guide supports

The owner identified the 100 mm raised locator as a restriction on stop travel. Replace both raised wooden locators and loose shims with two side-fastened PETG guide supports. The high rear fence, low rear board and low front board are straight rectangular stock; no wood contour machining. Retain the existing MFT and its M8 rail interface.

| ID | Requirement | Planned independent check |
|---|---|---|
| R7 | Rear high fence ends at X=317.4 mm; low boards span X=317.9–501.1 mm, with their top at MDF height | Check nominal installed bounds within 0.01 mm; no raised wooden locator |
| R8 | The printed supports have a 160 mm bearing surface within the nominal guide footprint, a 4 mm left locating lip and a 5 mm outside flange extending 18 mm below the board top | Check the independent envelope and solid volume for each thickness and hand |
| R9 | Each flange has two 4.5 mm through holes with 9 mm, 90-degree countersinks; screw axes are 9 mm below the board top | Check hole geometry and side access; actual screw head and penetration remain to be confirmed |
| R10 | The front support is the Y-reflection of the rear; both use the same selected stock thickness (6, 12, 15, 18 or 22 mm) | Compare opposite envelopes and equal independent volumes; export separate printable part targets |
| R11 | The tightened stop's right edge reaches X=317.4 mm, leaving 0.5 mm to the printed locator and 4.5 mm to the nominal guide edge | Check the assembled end position and interference; 95.5 mm more nominal reach than the seventh correction |
| R12 | The printed bearing and wood end before the modeled right edge of the guide | Check 24.2 mm and 5 mm nominal setbacks respectively; actual saw blade and housing clearance still require physical verification |

The compact locating lip is a provisional design choice to retain lateral guide positioning without the previous broad raised block. Its height is 5 mm above the bearing surface. The two support screws are provisionally 4 mm wood screws with countersunk heads; only the holes are modeled. A 16 mm nominal screw would penetrate approximately 11 mm into the 18 mm board. Confirm the actual screw, guide profile, square alignment, retention, and saw clearance before use.

Implementation uses the existing CBPF S159 pin 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f. Reviewed the pinned model-authoring guide, Box, union, countersink, mirror, component and occurrence placement records and applicable examples. Update stale part entrypoints and assembly expectations together with the new geometry. Keep the candidate process-disabled and TEST-only; no DEV or MAIN merge. The prior review revision is retained in Git history.

## Ninth owner correction — compact guide support

The owner rejected the large printed seat. Replace it with a simple 60 mm wide L-section, with no raised locating lip. Retain the three straight-cut boards and the existing stop end position. The shelf rests directly on the wood; the outside flange attaches with two countersunk screws. Only the stock thickness changes between the five height variants. The front and rear sections remain mirrored.

| ID | Requirement | Independent check |
|---|---|---|
| R13 | Each support has a 60 × 18 mm contact area on wood, a 5 mm outside flange, and a 60 × 23 mm top envelope. No raised locator. | Check ten independent part envelopes and volumes. |
| R14 | Two 4.5 mm through holes with 9 mm countersinks are 30 mm apart; retain 18 mm flange drop. | Measure holes and compare front/rear volumes. |
| R15 | Keep stop edge at X=317.4 mm and guide left edge X=321.9 mm. Position support directly under the guide from X=321.9 to 381.9 mm. | Verify both assemblies and separate STL targets. |

The 60 mm width and placement are provisional. The guide section has recessed underside regions; the shelf intersects its nominal lowest bearing lands but does not support the full width. Check actual rocking, guide alignment, screw fit, saw housing and blade clearance with the physical parts. The former locating function is deliberately removed; guide alignment must be established separately. No production or permanent integration approval.

Previous exact build ef4f24a8 passed 17/17 CAD targets (run 50003400795); CAD 31.81 s, total build 50.78 s. The owner rejected its size despite the passed checks. The workflow performance and architecture correction is independent, tracked by #538 / Change 0205.

### Compact support verification checkpoint

The ninth revision was built at `8f62484bddc3719764875569f3dc5e8d352c45b1`. All 17 full CAD cases passed in run 50006401719 (CAD 27.61 s, total build 40.54 s). The TEST publication receipt identifies that exact source and run. The two 18 mm supports each contain 29,985.53 mm³ of PETG, compared with 82,861.53 mm³ in the rejected revision.

The static part checks cover five stock heights but do not yet demonstrate that editing the installed assembly's stock parameter changes both supports and guide elevation together. Add an independent installed-model test at 6 and 22 mm, then restore 18 mm. Require the exact guide/support X bounds, board and support contact datums, unchanged stop position and no unintended assembly interference. Derive each support's expected volume from two rectangular solids minus two countersunk bores, not the observed CAD output.

The measured profile source places two zero-height bearing lands within the compact 60 mm shelf (0–16.052 mm and 48.207–51.969 mm relative to its left edge). Their nominal contact area is 455.722 mm² per 23 mm deep shelf. This is a geometric calculation for the modeled aluminium profile, not a physical contact, stiffness or rocking test. Actual guide tape, saw load and screw retention remain unverified. Do not extend the shelf or add a locator without an identified design need.

## Tenth owner correction — simple sideways T-section

The owner rejected the remaining solid shelf/block and supplied a side-section sketch of a sideways T with approximately three screws. Interpret that sketch as an outside vertical plate extending from below the wood top to the guide underside, with a short inward horizontal seating rib at the wood top. No solid fill above the rib, no full-width cap over the wood, and no locating lip. Retain the 60 mm length along X and the existing stop and board positions. Use the same parametrized component for both mirrored sides.

Provisional dimensions: 5 mm vertical plate thickness, 18 mm drop below the wood top, 8 mm inward rib reach and 4 mm rib thickness. Three 4.5 mm through holes with 9 mm countersinks at X=-15, 0, +15 mm, 9 mm below the wood top. The plate's upper edge, not the rib, supports the guide at the selected stock height. The rib rests on the board to establish the mounting datum. For 6–22 mm stock the rib remains below the guide. The nominal guide contact width along Y becomes 5 mm; no physical load/rocking or fastener fit proof is claimed.

Check separate part envelopes/volumes for both hands and all five stock heights, installed geometry and the existing three real stock-height edits. Preserve the prior stop reach and interference checks. Use 60*(5*(18+stock)+8*4) minus three countersunk bore volumes as the independent volume expression. No DEV/MAIN integration without design acceptance.

## Eleventh owner correction — flat XZ rail stop

The owner rejected the YZ support section. The approved sketch is a flat sideways T in the XZ plane, mounted flush to the outside of each wooden board. Its primary function is to locate the guide laterally, not carry its weight. The horizontal arm and vertical head are coplanar; three countersunk holes point into the wood (two in the horizontal band, one lower in the head). No over-wood rib, shelf or stock-thickness-dependent support.

Provisional dimensions: 60 mm overall X, 5 mm constant Y thickness, 16 mm vertical head width, 25 mm projection above the low wood, 34 mm below, horizontal arm 14 mm high at Z=-20..-6 relative to wood top. Hole centers relative to the head's guide-contact face at X=0: (-8,-13), (34,-13), (-8,-26) in XZ; diameter 4.5 mm, 9 mm countersink. In world coordinates the non-cutting left edge of the modeled guide is X=321.9. The head occupies X=305.9..321.9, arm X=321.9..365.9 below the wood top. Mirror the countersinks across the table, not the guide-contact datum.

Mounting requires wood under all three screws, and the old maximum stop location overlaps the new head. The low boards start at X=305.9, the high fence ends at X=305.4 (12 mm shorter). Keep the 0.5 mm clearance to the moving stop. Preserve the existing low-board M8 stations at 337.9 and 481.1 so they avoid the frame supports. This trade-off is provisional and must be visible to the owner; do not silently claim unchanged stop reach.

Replace ten height-specific support targets with two handed stop targets. Verify flat silhouette envelope, analytical volume, countersunk hole axes, wood-side seating, X contact datum and positive vertical overlap with the guide at 6, 18 and 22 mm stock. The guide underside remains set by the stock, not by this stop. The actual saw envelope, screw length, mounting alignment and safe passage past the stop remain physical checks; no operating approval is implied.

The first candidate run 50015424257 passed both flat printed parts and five other individual targets, but failed both assembly contracts: the unequal low-board bolt offsets were reversed by the front-board rotation. Correct the front board's local drilling pattern to preserve the same global M8 positions as the rear; retain separate handed board definitions using one class. No change to the T geometry or the approved triangular hole layout.

## Twelfth owner correction — finish and locate the accepted T-stop

The owner accepted the flat T silhouette in the installed view and requested a thicker, finished part and small wood alignment edges. Keep the existing guide-contact face, triangular screw positions and 25 mm upright projection. The horizontal arm now reaches 3 mm above the low wood. Increase plate thickness from 5 to 8 mm. Add a short 3 mm deep top lip and a 2 mm wide end lip, both on the wood-facing side. Keep the guide-contact face square; round the non-contact outline corners and bevel only the exposed top edge of the upright. Do not restore a weight-bearing shelf.

| ID | Requirement | Independent verification |
| --- | --- | --- |
| R16 | Plate is 8 mm thick with unchanged X contact datum and upright height. | Part envelope and installed guide contact; 6, 18, 22 mm stock edits. |
| R17 | Arm top projects 3 mm above wood; top lip bears on wood top at Z=0, end lip registers against board end at X=-14. | Part envelope, volume, wood seating and assembly interference. |
| R18 | Three countersunk holes retain their XZ centers and open through the plate. | Native cylindrical and conical face checks. |
| R19 | Round non-contact outline corners R2 and chamfer the exposed upright top edge 1 mm. | Independent volume and envelope; inspect installed view. |

The low boards start 2 mm further right to accommodate the end lip without shortening the high fence again. Their mounting stations stay unchanged. These dimensions are provisional. Top lip is local, not a guide support. Check physical fit, saw clearance and screw length before use.

Source contracts: catalog pin CBPF step0159, 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f. Read the model authoring guide, Path2D, Plane.XZ, signed sketch extrusion, named profile edge selection, chamfer, Box and CountersinkHole contracts and examples. Absolute hole entries retain the already verified XZ-side orientation; face-relative holes on other extrusion planes are not qualified at this pin. Focused work request remains the MFT review owner, no unrelated model changes.

Implementation detail: four R2 outline corners (two lower upright corners and two outer arm corners), two 1 mm top edge bevels. The guide-contact face remains square below the bevel. The independent volume is 15307.688642225 mm³. Top lip X=12..28, end lip X=-16..-14. Low-board length 193.2 mm; no further reduction in sliding stop travel.

### Review presentation checkpoint

Run 50112826925 passed all nine full variants and the three stock edits. The published TEST receipt and all nine current previews match d6f2c178e14f9ef88516747e2d10070c7991f3b7. Actual rear part and installed render were inspected. The previous front camera hid the T-stop behind the guide; change only that camera to a closer, lower mirrored rear-side view. Preserve all CAD source, dimensions, hole positions, contracts and STL targets. Visual review and physical saw clearance remain open.

### Review branch synchronization

The presentation-only camera candidate `a534d4e53b5fc50a5a20e1292827feb08e63a8d3` became unmergeable after DEV infrastructure integration and the i006 plan update. Synchronize only this temporary review branch with exact DEV `411fc82994ad3b4c6b4bafa6f93e49465bec385b`, preserving its MFT owner tree and build.yml request byte-for-byte. Resolve the change index and plan by retaining both accepted infrastructure and the MFT record. This does not integrate the MFT into DEV or MAIN. The normal /merge policy remains the only final integration route. Reverify the nine requested targets with the current independent renderer.

### Unobstructed mounting views

The previous close front installed camera still showed mostly the rail because the rail extends to Y=-400 mm while the mounting face is at Y=-303.5 mm. Preserve the existing geometry; the installed view uses the mirrored rear-side azimuth candidate. Add two close mounting views to the existing wooden-fence assembly variant, which contains no guide rail. This shows both T-stop mounting faces without removing any part from the installed CAD model. All original geometry sources, STL targets and independent verification contracts remain unchanged. Actual camera results require inspection before visual acceptance.

The review branch is synchronized with DEV `817d6e96973021e77a83c81b9f8e920e36db098a` after Change 0208 integration. All 25 model-local blobs, including the new camera metadata, and the focused work request are preserved exactly. This does not integrate the MFT into DEV.

### Mounted candidate review and infrastructure synchronization

The exact published review 6fa2c7fad7c9185bd857a75a51de05f442cdbba2 passed all nine full variants (50126391876). Actual front and rear mounting detail PNGs were reviewed. The current guide-side T silhouette is retained. The modeled upright overlaps the Festool side face vertically by 10.5, 7 and 3 mm at 6, 18 and 22 mm stock; at 6 mm the upright projects 8.5 mm above the guide. The two upright screw centers lie 6 mm from the low board end; the nominal 8+18 mm thickness stack requires a screw shorter than the stack with compatible head and pilot-hole proof. These are geometric review dimensions, not physical clearance, strength or safe-operation qualification. No screw length or further geometry was selected.

DEV advanced to b4827a5838438a17915ad7d0708a1cd228eb3164 (Change 0209), causing an index/plan conflict. Synchronize the temporary review branch with exact DEV and preserve all 25 model-local blobs and the focused work request byte-for-byte. No geometry change or permanent model integration; keep the draft review open.


## Thirteenth owner correction — keep the horizontal arm flush

The installed view shows the horizontal arm and registration lip 3 mm above the low wood. The owner wants this surface flat for the guide and workpiece. Only the upright guide stop may project above the wood.

Set the horizontal arm top to Z=0 relative to the wood top. Remove the over-wood top lip entirely; retain the end-registration lip below the top, the 8 mm plate, four R2 corners, two 1 mm upright chamfers and existing three countersunk screw centers. The upright retains its 25 mm projection and X=321.9 mm guide datum. Do not cut a recess into the wood or move the boards.

The arm remains 20 mm high, with its bottom at Z=-20. The independent volume is reduced by 44 × 3 × 8 + 16 × 3 × 3 = 1200 mm³, to 14107.688642225 mm³. Retain the overall envelope, seating face and end lip. The horizontal arm has an upward planar face at the wood top, extending from local X=0 to X=42 before the outer R2 corner, with area 336 mm². Verify this face and the unchanged guide overlap and complete interference at the three stock heights. The nine full candidate targets and TEST publication remain required. Actual screw fit, guide loading and saw passage remain physical checks.


## Fourteenth owner correction — extend only the upright over the wood

The previous correction made the horizontal arm flush in Z, but the
upright remains entirely outside the board in Y. The owner wants the
upright itself to extend inward over the board. Keep the arm flat and
do not restore its top lip.

Use an 8 mm inward extension as the provisional design dimension.
Above the wood top, the upright is 16 mm thick in Y (8 mm outside,
8 mm inside). It remains 16 mm wide in X and 25 mm high above the wood.
Below the wood top, keep the original 8 mm mounting plate and the
3 mm end registration lip. Retain the three screw centers, R2 lower
outline corners and 1 mm top chamfers. The two handed parts use the
same symmetric upper head.

| ID | Requirement | Independent verification |
| --- | --- | --- |
| R20 | The upright extends 8 mm inwards in Y, only above Z=0. | Both part envelopes 60 × 16 × 59 mm; downward planar face 16 × 8 mm at Z=0; check installed face position over wood. |
| R21 | The horizontal arm remains at wood height. | Retain the 336 mm² upward face at Z=0 and the mounting face and screw contracts. |
| R22 | The guide datum and board positions do not move. | Retain exact X=321.9 mm contact and the existing assembly and interference checks at 6, 18 and 22 mm stock. |

The expected volume increases by 16 × 8 × 25 = 3200 mm³ to
17307.688642225 mm³. The same two top bevels remove the same volume.
The inward underside has 128 mm² nominal area, of which 112 mm²
lies above the board (14 mm X overlap). This is not a loaded-contact
or physical saw-clearance proof.

Source: pinned CBPF step0159. Use the existing XZ outline and a separate
symmetric XZ extrusion for the upper head, with a named top edge and
the existing profile chamfer. The lower plate joins into the head by
1 mm on the outside of the board. No new parameter or library change
is needed for the inward extension. Run all nine candidate targets
and update TEST. Do not integrate permanently before visual review.


## Fifteenth owner correction — finish the exposed corners and edges

The inward upright is now present, but its vertical corners and the
mounting plate rim remain sharp. Finish both handed parts consistently.
Keep the mounting and locating faces flat; do not chamfer away their
functional contact areas.

| ID | Requirement | Independent verification |
| --- | --- | --- |
| R23 | Round the lower arm root with R2 and bevel the exposed outer mounting plate rim by 1 mm. | Retain the 60 × 16 × 59 mm envelope and 294 mm² flush arm land. |
| R24 | Bevel all four vertical head corners and the complete top rim by 1 mm. | Top land 195.656854249 mm²; inward underside 127 mm² at wood height. |
| R25 | Break the exposed end lip rim by 0.5 mm. | Retain the planar registration face and a closed solid. |
| R26 | Retain all mounting and guide datums and three countersunk holes. | Existing independent hole, placement and interference contracts at 6, 18 and 22 mm stock. |

Use the pinned public Path2D, Box, chamfer, Edges.from_faces and
Edges.VERTICAL operations. The 1 mm and 0.5 mm edge breaks are chosen
for this prototype; the owner has not specified a finishing dimension.
A separate local CadQuery/OCP reconstruction reproduces the previous
volume 17307.688642225 mm³ before the finishing operations, and predicts
17163.596793233 mm³ for the finished part. This is independent geometry
evidence, not a SolidCraft build result. Retain the 0.05 mm³ limit.
The exact candidate must pass all nine full checks and be published
to TEST before visual review. Physical fit and saw clearance remain open.

## Current candidate review — 2026-12-19

The current design uses three plain wooden boards and two handed printed
T-stops. Both horizontal arms end at the top of the wood. Each upright
extends 8 mm over the board and 25 mm above it. The finished stops keep
three countersunk holes, an end registration lip and the original guide
datum. The R2 outline and exposed chamfers follow requirements R23–R26.
The earlier alternative support shapes and board lengths are superseded.

The actual full CAD run [50289403647](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50289403647)
at `425baea1ffaf15ea088d27a2ac6797f5817665d5` passed all nine targets in 30.66 s CAD build and verification
time (45.04 s total build pipeline). The installed-model check passed at
6, 22 and 18 mm stock, including the flush arm land, the underside and
top of each upright, and complete assembly interference checks. The TEST
publication receipt identifies this exact source and renderer, run
50289403647, attempt 1, Pages artifact 17223701476.

Source review: the existing named plate, upright and end-lip methods
express the physical construction and retain semantic chamfer selections.
The CBPF S159 model-authoring guide and public extrusion, Box, chamfer,
Edges and CountersinkHole contracts were checked. Retain the already
verified fixed hole-entry positions at this pin; no construction or
parameter change is needed for the requested finishing revision.

The review branch is synchronized with DEV `c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1` because the historical
documentation integration advanced the base. Preserve the entire MFT owner
tree `2452a509ce5792d1e72d5279cc1a240a630aca5a` and the selected work
request byte-for-byte. The existing accepted Simple MFT owner is unchanged.
Recheck all nine selected targets and publication on the synchronized
revision. No permanent integration or physical fit approval is implied.
The current rendered images still require owner acceptance. Actual screw
fit, saw passage, guide alignment under load and strength are not established.
