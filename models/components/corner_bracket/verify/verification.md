# Corner Bracket — Verification Specification

## 1. Model description

The [Corner Bracket](../cbpf/corner_bracket.py) joins two perpendicular
members with two recessed screw seats per arm. Its L-shaped XZ profile
extends along +X and −Z, centred about Y=0. The inner corner can be
Sharp, Fillet or Chamfer. All three are actual product variants; the
Fillet variant has the retained [production STEP](../reference/README.md).

| Parameter | Nominal (mm) | Changed (mm) |
| --- | ---: | ---: |
| `arm_width_mm` | 24 | 26 |
| `arm_height_mm` | 12 | — |
| `horizontal_arm_length_mm` | 60 | 62 |
| `vertical_arm_length_mm` | 60 | 63 |
| `outer_corner_chamfer_mm` | 6 | — |
| `arm_end_chamfer_mm` | 3 | — |
| `side_edge_chamfer_mm` | 2 | — |
| `elephant_foot_relief_mm` | 0.6 | — |
| `inner_corner_size_mm` (Fillet/Chamfer only) | 4 | 5 |
| `material_thickness_mm` | 12 | 13 |
| `bolt_offset_mm` | 12 | 13 |
| `bolt_spacing_mm` | 18 | 19 |
| `bolt_y_offset_mm` | 0 | 1 |
| `bolt_diameter_mm` | 5 | 5.5 |
| `bolt_clearance_mm` | 0.4 | 0.5 |
| `head_diameter_mm` | 10 | 10.5 |
| `head_clearance_mm` | 0.4 | 0.5 |
| `head_recess_mm` | 1 | 1.2 |
| `bolt_hole_edge_relief_mm` | 0.2 | 0.25 |

A dash means nominal evidence only, not a qualified edit range.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF | Build, measure, save, reopen and edit CAD models | [Root ci.yml](../../../../ci.yml) |
| Runner | CAD model verification | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI selection | Three variant entry points | [Model ci.yml](../ci.yml) |
| Nominal expectations | Dimensions, parameters, seat geometry, command counts | [Fillet](model.expected.yml), [Sharp](variants/sharp.expected.yml), [Chamfer](variants/chamfer.expected.yml) |
| Edit tests | Two independent sequences per variant | [Fillet](model.verify.py), [Sharp](variants/sharp.verify.py), [Chamfer](variants/chamfer.verify.py) |
| Independent calculations | Bounds, volumes, seats and corner profiles | [verification.py](verification.py) |

## 3. Verification checks

The following checks cover the product geometry and its editable dimensions.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| CB-01 | Body and envelope | Exactly one closed body; minimum (−t,−W/2,−Lv), maximum (Lh,W/2,t), where t is arm height, W width and Lh/Lv arm lengths. |
| CB-02 | Volume | Nominal volumes below; every edited state matches Appendix A within 0.01 mm³. |
| CB-03 | Fixing seats | Four seats at the independently calculated stations and lateral offset, each with four cylindrical sections, a 45° conical half-angle and a clear bore axis. Check radii, centres, axial sections and cone geometry. |
| CB-04 | Reference comparison | Fillet only: compare with unchanged production STEP blob `cb81b2c38c4b41e1f157286b97285809602c8407`; surface deviation ≤0.05 mm, absolute volume difference ≤0.05 mm³, spacing 0.25 mm. |
| CB-05 | Editable dimensions | 18 inputs for Sharp, 19 for Fillet/Chamfer; exact nominal names and units, values within 1e-8 mm. Edited values must match the requested values and other dimensions must remain unchanged. |
| CB-06 | Inner corner | At Y=0, compare three surface intersections from +X at Z=−r/4, −3r/4 and −r−1. For Sharp X=0; for Fillet X=r−sqrt(r²−(Z+r)²); for Chamfer X=r+Z; below the corner X=0 for all. Sharp uses fixed sampling datum r=4. |

| Nominal variant | Volume (mm³) | X at Z=−1 / −3 / −5 (mm) |
| --- | ---: | --- |
| Sharp | 35053.328422281185 | 0 / 0 / 0 |
| Fillet | 35136.38448349045 | 1.354248689 / 0.127016654 / 0 |
| Chamfer | 35246.196661245405 | 3 / 1 / 0 |

All nominal bounds are (−12,−12,−60) to (60,12,12) mm.

### Construction check (implementation, not a product requirement)

Each arm uses one revolved seat cut and one linear pattern. The SolidCraft
command trace must contain one extrusion, two revolves, two rectangular
patterns (one direction each), zero hole operations, zero combines and
zero mirrors. Sharp: 0 fillets, 4 chamfers; Fillet: 1 fillet, 4 chamfers;
Chamfer: 0 fillets, 5 chamfers. This checks the selected modeling method,
not the shape of the manufactured part.

### 3.1 Fixing-seat geometry

Let b=(bolt diameter + bolt clearance)/2, h=(head diameter + head
clearance)/2, e=edge relief, q=head recess, u=t−q and l=u−(h−b).
The stations are material thickness + bolt offset, and that station +
bolt spacing (nominal 24 and 42 mm). The horizontal arm has Z-axis
seats at (station,Y); the vertical arm has X-axis seats at (Y,−station).
The following sections use distance from the inner mounting face toward
the outer face; negate and reverse the intervals for the X-axis seats.

| Section | Radius (mm) | Axial interval (mm) | Nominal radius / interval |
| --- | --- | --- | --- |
| Bore | b | e to l | 2.7 / 0.2–8.5 |
| Inner edge relief | b+e | 0 to e | 2.9 / 0–0.2 |
| Head recess | h | u to t−e | 5.2 / 11–11.8 |
| Outer edge relief | h+e | t−e to t | 5.4 / 11.8–12 |

Cone apex is u−h from the inner face (nominal 5.8 mm); cone half-angle
45°, area π(h+b)(h−b)√2 (nominal 87.74693802862774 mm²).
The bore axis must be clear in both directions.

### 3.2 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounds, seat centres/radii and inner-corner coordinates | ±0.0001 mm |
| Sampled cylindrical axial centroid | ±0.02 mm |
| Volume | ±0.01 mm³ |
| STEP comparison | CB-04 limits |
| Cylinder axis and signed cone axis components | ±0.0001 |
| Cone apex / half-angle | ±0.0001 mm / ±0.0001° |
| Cylindrical and conical face area | ±0.01 mm² or ±0.00001% of expected area, whichever is larger |
| Parameter values | ±0.00000001 mm |
| Body count, closure, parameter names/units, command counts, clear axes | Exact |

These are CAD comparison limits, not manufacturing tolerances.

### 3.3 Test functions and CAD operations

| Check | Test function | CAD operation |
| --- | --- | --- |
| CB-01/02 | Nominal YAML; [check_bracket and expected_volume](verification.py) | Body measurement |
| CB-03 | Nominal YAML; [screw_seats and check_bracket](verification.py) | Face inspection and bore-axis rays |
| CB-04 | [verify_saved_reference](../../../../modules/build/src/cad_model_build/reference_verification.py) | STEP import and comparison |
| CB-05 | Nominal YAML and [parameter verification](../../../../modules/build/src/cad_model_build/parameter_verification.py) | Parameter table before and after each edit |
| Construction check | Nominal YAML | SolidCraft command trace |
| CB-06 | [check_inner_profile](verification.py) | Three exact surface rays, `view.pick` |
| Edited states | [check_sequence](verification.py), `test_parameter_sequence` in each variant | Reopen nominal document, apply cumulative parameter edits and measure |

## 4. Test cases

| Case | Starting point | Edits | Evidence |
| --- | --- | ---: | --- |
| TC-01 Nominal | New model per variant | 0 | CB-01–05 as applicable; Fillet STEP in full/regression |
| TC-02 Fillet | Saved nominal Fillet | 12 | CB-01–03 each state; CB-06 at marked checkpoints |
| TC-03 Sharp | Saved nominal Sharp | 11 | Same; skip inner corner size |
| TC-04 Chamfer | Saved nominal Chamfer | 12 | Same |
| TC-05 Direct diameters and persistence | Saved nominal model, each of the three variants | 2 per variant | CB-01–03 and CB-05 after each edit; reopen edited model and repeat geometry, parameter and corner checks |

Apply the edits in this order, retaining the previous values. The first
checkpoint checks the nominal inner corner size after the spacing edit;
it is not a check of the entirely unedited state.

| Step | Change (mm) | Expected first / second station (mm) | Additional profile check |
| --- | --- | --- | --- |
| 1 | bolt spacing → 19 | 24 / 43 | All |
| 2 | bolt Y offset → 1 | 24 / 43 | — |
| 3 | bolt offset → 13 | 25 / 44 | — |
| 4 | material thickness → 13 | 26 / 45 | — |
| 5 | bolt clearance → 0.5 | 26 / 45 | — |
| 6 | head clearance → 0.5 | 26 / 45 | — |
| 7 | head recess → 1.2 | 26 / 45 | — |
| 8 | bolt hole edge relief → 0.25 | 26 / 45 | — |
| 9 | inner corner size → 5 (not Sharp) | 26 / 45 | Fillet, Chamfer |
| 10 | horizontal arm length → 62 | 26 / 45 | — |
| 11 | vertical arm length → 63 | 26 / 45 | — |
| 12 | arm width → 26 | 26 / 45 | All |

Final bounds (−12,−13,−63) to (62,13,12) mm. Final seat radii
2.75, 3.0, 5.25, 5.5 mm; centres at stations 26 and 45, Y=1.
Final expected volumes: Sharp 39601.56626290626 mm³, Fillet
39741.86092597416 mm³ and Chamfer 39927.64538498802 mm³.
Use Appendix A for the volume of every row. Each sequence starts from
its own saved nominal document. The runner checks successful recomputation
and the expected parameter table after each change. There is no restoration transaction.

### 4.1 Direct seat diameters and persistence (TC-05)

Start again from the saved nominal model. Change the bolt diameter to
5.5 mm and then the head diameter to 10.5 mm, retaining both clearances
at 0.4 mm. Seat centres and overall bounds remain nominal. The expected
volumes follow the seat-volume calculation in Appendix A.

| State | Bore / inner relief / head / outer relief radii (mm) | Sharp volume (mm³) | Fillet volume (mm³) | Chamfer volume (mm³) |
| --- | --- | ---: | ---: | ---: |
| Bolt diameter 5.5 | 2.95 / 3.15 / 5.2 / 5.4 | 34899.95063294517 | 34983.00669415444 | 35092.81887190939 |
| Head diameter also 10.5 | 2.95 / 3.15 / 5.45 / 5.65 | 34804.48286819033 | 34887.53892939960 | 34997.35110715455 |

Save the second state, close it and reopen the saved document. Verify the
same parameter table, body bounds, volume, all four seats and the three
corner profile intersections. The same comparison limits apply. See
`test_direct_seat_diameter_changes` in each variant's test file.

## 5. Test execution

| Mode | Cases | Total edits | Saved nominal STEP comparison |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01–05 | 41 | No |
| full | TC-01–05 | 41 | Fillet |
| regression | TC-01–05 | 41 | Fillet |

Each variant uses its matching Python test file. Both full and regression retain all 41 edits and three edited reopens.

Select the owner explicitly on the work branch; it is excluded from
ordinary DEV builds. To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model corner-bracket --verification full
```

Evidence is retained in the variant build directories under
`build/<namespace>/models/`: measurements, parameter verification,
model-checks, verification scope, command trace and the Fillet
reference-comparison JSON, where applicable.

## 6. Limitations

- The five unchanged inputs in section 1 have nominal evidence only.
- Cumulative edits do not prove independent effects or continuous input
  ranges. The edited diameter state is reopened once per variant; other
  edited-state reopens and restoration are not checked.
- The three corner intersections distinguish the variants but do not
  prove the entire corner surface. Bore rays check the axes, not every
  point of the openings. The independent STEP comparison covers only
  nominal Fillet geometry and samples surfaces.
- The seat is a revolved cut, not a drilling feature. Automatic hole
  callouts and machining-feature metadata are not verified.

## Appendix A — Independent calculations

Let L=Lh+Lv, W0=24, t=12, a=2 (side bevel), d=0.6 (print relief).
The sharp nominal volume is 35053.328422281185 mm³ from the accepted
independent S70/S75 contract. Length delta is (L−120)(W0*t−a²−d²).
Width delta is (W−W0)[(L+t)t−6²/2−3²−d²].

Added inner-corner material C is zero for Sharp,
(1−π/4)(Wr²+2rd²+2d³/3) for Fillet, and
Wr²/2+r(2−√2)d²+(2−√2)²d³/3 for Chamfer.

Using the dimensions of section 3.1, the volume removed by four seats is

S = 4π[b²(l−e)+(b+e)²e+h²(q−e)+(h+e)²e+(h−b)(b²+bh+h²)/3].

Expected volume = variant nominal volume + length delta + width delta +
(C−C_nominal) − (S−S_nominal). The Python checks read the nominal
parameters, volume and comparison limits from the matching expected YAML.
The three nominal volumes satisfy the original sharp-baseline formula;
this rearrangement retains the independent geometry calculation.

See the [historical verification](../../../../docs/dhf/history/design/models/components/corner_bracket/verification.md)
and [original requirements](../../../../docs/dhf/history/design/models/components/corner_bracket/requirements.md)
for the origin of the accepted nominal volumes and derivations.
