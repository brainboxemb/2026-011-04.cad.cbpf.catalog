# Wood LED Display V2 — design verification requirements

The five-panel cabinet is an independent design. Use the retained
[original model](../scpf/model.py) and [frame design](../scpf/assemblies/wood_frame.py)
for design intent, not the current CBPF implementation or its measured output.
See [reference provenance](../reference/README.md) and [migration evidence](../../../../docs/dhf/history/design/models/assemblies/wood_leddisplay_V2/verification.md).

## Current acceptance

All dimensions are in mm, all volumes in mm³. Geometry tolerance is
0.0001 mm and volume tolerance is 0.05 mm³ for the existing nominal and
edited-state contracts. The independent production STEP gate retains
0.05 mm deviation/0.05 mm³ volume tolerance and 0.25 mm spacing. These are
verification tolerances, not manufacturing tolerances.

| ID | Product requirement and observable acceptance | Existing evidence |
|---|---|---|
| V2-01 | 26 closed physical bodies at nominal state; correct ownership, poses, material/density, color, and no unintended interference. | Nominal and full native assembly checks in model.expected.yml |
| V2-02 | Clear inside width 844; clear lower height 70; two 12 mm dividers give clear bays 246 / 328 / 246 (30/40/30% of width excluding divider stock). Shelf rests on both dividers and fits between walls; shelf and dividers end at Y=110. | Nominal contract; width, thickness, storage height and depth edit checks |
| V2-03 | Vertical stack: bottom 12, storage 70, shelf 12, opening 362, roof 12. Opening Z=94..456; roof top Z=468. Fixed 840 × 360 × 4 window centered vertically; five panels centered at Z=275 on 160 mm pitch. Dependent features follow edited thickness and compartment height. | Nominal contract; named stack checks and edited geometry |
| V2-04 | Side wall slots fixed at local Y=70..100 and Z=162..364, R15 ends; through thickness. Rear board fits inside the cabinet depth, with two open side recesses 50 deep, R20, vertically aligned with the side slots. Rear board nominal volume 2662194.266447077. | Native cylinder axes and analytic volume checks, full nominal independent profiles and corrected rear STEP |
| V2-05 | Eight linked corner brackets, correct native definition identity, local bore axes and placement. Rounded frame corners and bracket radius follow the corner radius input; bracket width affects seats without moving cabinet datums. | Full native assembly and edit contract |
| V2-06 | Cabinet depth and side depth are separate inputs: rear and shelf follow cabinet depth; side walls, bottom and roof follow side depth. Roof extends 10 front and 1 rear at nominal state; rear panel thickness remains inside cabinet depth. | Existing full edit states; named analytic checks |
| V2-07 | All 14 named root parameters editable at the specific qualified states below. Restore each to nominal; all 26 physical bodies, identity, interference and applicable geometry remain checked. | Existing 28 edit/restore transactions and seven edited reopens |
| V2-08 | Nominal 26-body reference parity, including the documented original rear-board discrepancy and separately pinned source correction. | Full STEP/profile contract; no replacement of historical reference |
| V2-09 | Stored Assembly review view separates the glazing, window, five panels and eight brackets from the fixed cabinet and storage compartment without changing the physical assembly. | In the existing panel-recess changed state, select the persisted native view, verify four exact group moves, all 26 body envelopes and volumes, physical transforms and BOM. Restore assembled in a finally block and verify original envelopes and complete interference. |

## Detailed representation

The Detailed variant retains the same independent V2 cabinet and fourteen
root dimensions. Five linked purchased panel occurrences replace the five
Basic envelopes. There are 61 closed bodies: 21 original non-panel bodies
and five sets of eight detailed panel bodies. No panel geometry is modified.

| ID | Independent expected result | Verification |
|---|---|---|
| V2-D01 | 26 physical placements, 61 closed bodies, five occurrences sharing one detailed panel definition. | Native assembly ownership, signed frames, all bounds, volumes, applicable colors and complete interference with no positive-volume overlaps. |
| V2-D02 | At nominal recess, rear envelope Y=42.5 including pins, data connector rear Y=38.27 and power connector rear Y=35. Rear board starts at Y=111; respective gaps 68.5, 72.73 and 76 mm. | Verify independent native body bounds and rear-board plane in nominal and edited states. |
| V2-D03 | All fourteen cabinet inputs can be edited and restored at the same states as Basic, with seven representative edited reopens. | Native parameter verification using independent nominal multi-body geometry and explicit compact translations, complete assembly checks and save/reopen. |
| V2-D04 | At recess=27, the five eight-body panel occurrences retain their signed frames, LED/window gap 11 mm and the independent rear interface gaps. All 61 bodies follow the four stored group offsets; physical transforms and BOM remain unchanged. | The named Detailed recess test reuses the existing parameter transaction, checks all observed rear limits, selects the stored view, checks every displayed and restored body and verifies complete interference after restoration. |

Panel geometry comes from the independently specified purchased component.
The storage and rear-board design retain the accepted V2 expectations.
The original production STEP, including its documented rear-board correction,
remains the independent reference for Basic only. No new Detailed production
STEP is claimed. Mating connectors, actual fasteners, insertion access,
cable bend radii and electrical chain assignment remain outside these checks.


## Panel orientation and front clearance

The LED front face is local Z=0. The electronics are behind it along
local +Z, which points along cabinet +Y on every panel. The five
occurrence origins are at Y=25 nominal and Y=27 in the existing recess
edit. The Basic envelope remains 14.5 mm deep and its front is 9 mm
behind the window at nominal dimensions (11 mm at recess=27).

| Panels (left to right in world X) | Local X | Local Y | Local Z |
|---|---|---|---|
| 1, 3, 5 | −X | +Z | +Y |
| 2, 4 | +X | −Z | +Y |

Verify the signed occurrence frames at nominal and all existing
edited/reopened states, with direction tolerance 1e−8. The recess test
also checks the front origin and window clearance directly. This
alternation follows the existing five-panel screen layout; it does not
yet qualify the actual data-chain assignment, mating plugs, cable
routing. The Detailed variant separately checks the purchased rear geometry
in the cabinet. The original Basic-envelope STEP
reference remains unchanged.

## Assembly review view

The stored presentation uses the following fixed world Y offsets (mm).
These are display distances, not physical geometry or root parameters.

| Group | Offset Y |
|---|---:|
| GlassFrame | −960 |
| Window | −640 |
| HUB75Panels | −320 |
| WoodFrameV2 (including shelf and dividers) | 0 |
| CornerBrackets | +300 |

The saved model opens assembled. The exploded PNG is a separate
presentation artifact; physical STEP and fit verification stay assembled.

## Qualified input states (not continuous ranges)

Every input is edited individually from the nominal design and restored to its
nominal value before the next input. The full contract remains the authority
for complete physical assertions, including unchanged placements.

| Input | Nominal → changed | Design effect | Edited reopen |
|---|---:|---|---|
| frame_wood_thickness_mm | 12 → 13 | Frame, shelf, dividers, opening height datum, brackets and panels | Changed |
| corner_radius_mm | 4 → 5 | Bottom/roof corner radii and linked brackets | Changed |
| bracket_width_mm | 24 → 26 | Eight bracket seats and bracket geometry | — |
| opening_width_mm | 844 → 854 | Inside width, divider ratio, shelf, frame, glazing, rear and brackets | Changed |
| opening_height_mm | 362 → 366 | Display height, top frame/brackets, window and panel centering | — |
| cabinet_depth_mm | 120 → 125 | Rear board, rear brackets, shelf and divider depth | — |
| panel_recess_depth_mm | 25 → 27 | Five panels shift together; window unchanged | Changed |
| glazing_wood_depth_mm | 12 → 13 | Retainer depth and window location | — |
| panel_wood_thickness_mm | 9 → 10 | Rear panel thickness within cabinet depth | Changed |
| roof_front_overhang_mm | 10 → 12 | Roof front edge | — |
| roof_rear_overhang_mm | 1 → 2 | Roof rear edge | — |
| glazing_wood_width_mm | 12 → 13 | Four glazing retainers | — |
| lower_compartment_height_mm | 70 → 75 | Storage height, shelf, display and roof shift | Changed |
| side_panel_depth_mm | 120 → 122 | Side walls, bottom and roof depth | Restored |

The seven edited reopen selections are already accepted historical policy,
not new reductions. No continuous operating range or combinations of extrema
are claimed by these single-input checks. Initial qualification after a
substantial redesign must review relevant limits and interaction risks.

## Readable analytical assertions

[model.verify.py](model.verify.py) expresses the V2-specific relationships
directly: clear bay widths (not divider centers), shelf fit and volume,
vertical stack, panel pitch, separate depth datums, bracket seats, mitred glazing and rounded cut areas.
It imports no model code and uses the existing model-owned test adapter.
In full verification, REUSE_ASSEMBLY_EDITS attaches each named assertion to
its existing edit observation: no extra parameter transaction is required.
V2-09 adds native presentation queries and verifies restoration. Focused verification can exercise
all fourteen named changed states directly. Full verification additionally preserves
all 28 states, seven edited reopens, native interference and reference checks.

This is an incremental readability improvement and independent cross-check,
not yet a replacement of the full numerical assembly contract. Remove
duplicated literal expectations only when the replacement proves all
affected physical geometry at the required states and is simpler to maintain.

[Original design requirements](../../../../docs/dhf/history/design/models/assemblies/wood_leddisplay_V2/requirements.md) are retained for provenance.
