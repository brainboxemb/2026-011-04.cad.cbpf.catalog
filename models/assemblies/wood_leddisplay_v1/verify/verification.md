# Wood LED Display V1 — product verification requirements

V1 owns its five-panel cabinet design independently of V2. The original
[design datums](../scpf/model.py), [frame](../scpf/assemblies/wood_frame.py)
and [glazing](../scpf/assemblies/glass_frame.py), the clarified bracket-seat
binding recorded in [verification.md](../../../../docs/dhf/history/design/models/assemblies/wood_leddisplay_V1/verification.md), and the pinned
production STEP define the independent expectations.

The Basic representation is the original 23-body clearance model. The Detailed
representation uses the same cabinet and the purchased panel's eight-body
geometry, rather than a second cabinet design.

Dimensions are in mm and volumes in mm³. Nominal and edited geometry use
0.0001 mm and 0.05 mm³ acceptance tolerances. The independent production
reference uses 0.05 mm deviation, 0.05 mm³ volume tolerance and 0.25 mm
sample spacing. These are verification limits, not manufacturing tolerances.

| ID | Observable requirement | Evidence |
|---|---|---|
| V1-01 | Exactly 23 closed physical bodies: five panels, five boards, eight linked brackets, four glazing strips and one window; correct occurrence identities, material, appearance, no unintended interference. | Full nominal and assembly-state contract |
| V1-02 | Clear opening 844 × 362; centered in X, starts at Z=12. Outside width 868, roof top Z=386. Thickness and opening edits move dependent parts without changing fixed panel/window stock. | Named thickness, width and height checks; all native edit states |
| V1-03 | Five panels on 160 pitch at X=-320,-160,0,160,320; center Z=193; front setback Y=25, depth 14.5. Fixed window 840 × 360 × 4, centered vertically and seated against glazing. | Nominal and height/recess/glazing checks |
| V1-04 | Frame front datum Y=0; cabinet depth 100. Rear board starts at Y=100, grows outward by its 9 mm thickness. Roof extends from Y=-10 to Y=110, following both stock thickness and separately editable overhangs. | Nominal and rear thickness, cabinet depth, roof checks |
| V1-05 | Four mitred glazing strips: horizontal outer length 844, vertical 362, width/depth 12; independent volume width × (outer length − width) × depth. Window follows retainer rear plane; panel setback remains unchanged. | Named glazing and height checks; independent profiles |
| V1-06 | Eight brackets share one native definition; width and radius edits preserve the intended seats and poses. Four bore axes per bracket at local 24/42 from the corner, changing to 25/43 for 13 mm plywood. Bore radius 2.7. Bottom and roof have two R4 longitudinal outside corners. | Bracket tests, native local cylinder axes and analytic rounded board volumes |
| V1-07 | Twelve root inputs editable at the specific qualified values below. Restore nominal after each changed state. Preserve all physical geometry, ownership and fit; independently reopen the five existing representative states. | 24 full native transactions, named model checks and persistence contract |
| V1-08 | Nominal geometry matches the immutable 23-body production STEP at the stated tolerances; retain independent profiles and existing linked-definition comparison proof. | Full STEP comparison and reference contract |
| V1-09 | Stored Assembly review view separates the glazing, window, five panels and eight brackets from the fixed wood frame without changing the physical assembly. | In the existing panel-recess changed state, select the persisted native view, verify four exact group moves, all 23 body envelopes and volumes, physical transforms and BOM. Restore assembled in a finally block and verify original envelopes and complete interference. |

## Detailed representation

The Detailed variant retains the same twelve root cabinet dimensions and
five linked panel occurrences. It contains 58 closed bodies: the same
18 non-panel bodies and five sets of eight purchased panel bodies
(housing including locator pins, two data connectors, one power connector
and four orientation marks). The panel geometry is fixed; the cabinet's
existing twelve input edits and restores move the relevant occurrences.

| ID | Independent expected result | Verification |
|---|---|---|
| V1-D01 | 23 physical placements, 58 closed bodies, five occurrences sharing one detailed panel definition. | Native assembly ownership, signed frames, all body bounds, volumes and applicable colors; complete interference with no positive-volume overlaps. |
| V1-D02 | At nominal recess, rear envelope Y=42.5 including pins, data connector rear Y=38.27 and power connector rear Y=35. Rear board starts at Y=100; gaps 57.5, 61.73 and 65 mm respectively. | Check the independently located native body bounds and rear board plane at nominal and all existing edited states. |
| V1-D03 | All twelve cabinet edits and restores retain the independent physical expectations and full assembly fit; same five representative edited reopens as Basic. | Independent nominal multi-body expectations and compact rigid translations in detailed.expected.yml, parameter transactions, save/reopen and complete interference checks. |
| V1-D04 | At recess=27, the five eight-body panel occurrences retain their signed frames, LED/window gap 11 mm and the independent rear interface gaps. All 58 bodies follow the four stored group offsets; physical transforms and BOM remain unchanged. | The named Detailed recess test reuses the existing parameter transaction, checks all observed rear limits, selects the stored view, checks every displayed and restored body and verifies complete interference after restoration. |

The Detailed checks derive panel-local geometry from the accepted purchased
panel specification and the independently defined cabinet frames. Cabinet
dimensions, bracket axes and edited states retain the Basic expectations.
The original production STEP describes the Basic envelope, not the
Detailed representation; its independent comparison remains required
for Basic. No new Detailed production STEP or measured plug clearance is
claimed. The purchased panel's separate verification covers its mounting
bores and socket geometry. Mating connectors, cable bends, actual fasteners,
insertion access and electrical chain assignment remain outside this
check.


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
routing or Detailed rear geometry. The original Basic-envelope STEP
reference remains unchanged.

## Assembly review view

The stored presentation uses the following fixed world Y offsets (mm).
These are display distances, not physical geometry or root parameters.

| Group | Offset Y |
|---|---:|
| GlassFrame | −960 |
| Window | −640 |
| HUB75Panels | −320 |
| WoodFrame | 0 |
| CornerBrackets | +300 |

The saved model opens assembled. The exploded PNG is a separate
presentation artifact; physical STEP and fit verification stay assembled.

## Qualified input states

Each changed value is qualified individually from nominal, then restored.
These are discrete accepted states, not proof of continuous ranges or
combined extrema.

| Input | Nominal → changed | Edited reopen |
|---|---:|---|
| frame_wood_thickness_mm | 12 → 13 | Changed and restored |
| corner_radius_mm | 4 → 5 | Changed |
| bracket_width_mm | 24 → 26 | — |
| opening_width_mm | 844 → 854 | Changed |
| opening_height_mm | 362 → 366 | — |
| cabinet_depth_mm | 100 → 105 | — |
| panel_recess_depth_mm | 25 → 27 | — |
| glazing_wood_depth_mm | 12 → 13 | — |
| panel_wood_thickness_mm | 9 → 10 | — |
| roof_front_overhang_mm | 10 → 12 | — |
| roof_rear_overhang_mm | 1 → 2 | — |
| glazing_wood_width_mm | 12 → 13 | Restored |

[model.verify.py](model.verify.py) expresses all twelve changes with
model-owned independent assertions, using the existing
REUSE_ASSEMBLY_EDITS mapping. In full verification the named checks run on
the already required native changed states; no additional native edits
or reopens are requested. Existing native bore inspection is unchanged.
The full YAML contract remains authoritative for complete nominal,
changed and restored physical states. Neither the physical acceptance
criteria nor the existing persistence/reference gates are reduced.

[Original design requirements](../../../../docs/dhf/history/design/models/assemblies/wood_leddisplay_V1/requirements.md) are retained for provenance.
