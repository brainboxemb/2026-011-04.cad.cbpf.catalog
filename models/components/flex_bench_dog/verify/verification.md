# Flex Bench Dog — Verification Specification

## 1. Model description

The [Flex Bench Dog](../cbpf/flex_bench_dog.py) locates a workpiece on a
20 mm worktop hole. Its stop collar rests at Z=0, with a working head
a nominal 20 mm above the worktop and a slotted stem extending nominally
20 mm below it. Both heights are independently editable.
The Free shape has diametral interference at the stem end. Installed
represents the nominal bore fit; it is not an elastic deformation model.

| Parameter | Nominal | Changed test value |
| --- | ---: | ---: |
| `hole_diameter_mm` | 20 | 19.9 |
| `interference_mm` | 0.2 | 0.3 |
| `rim_diameter_mm` | 22 | 22.2 |
| `above_worktop_mm` | 20 | 25 |
| `insertion_length_mm` | 20 | 15 |
| `slot_width_mm` | 1.5 | 1.6 |
| `slot_corner_radius_mm` | 0.5 | 0.6 |
| `installed` | 0 (Free) | 1 (Installed) |

The slot is 16 mm long at nominal insertion depth. It changes with the
insertion length, leaving a fixed 4 mm solid root below the worktop. Four concave XY corners are rounded in the cut sketch; the upper termination remains flat. The engraved cube
logo uses a regular hexagon of centreline radius 4 mm and 0.6 mm wide
and deep strokes.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| CBPF / SolidCraft | Build, measure, edit and reopen | [Root ci.yml](../../../../ci.yml) |
| Runner | CAD checks and comparison | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| Independent expectations | Nominal dimensions, volume, parameters and command counts | [model.expected.yml](model.expected.yml) |
| Behaviour checks | Dimension changes, Installed rule and logo | [model.verify.py](model.verify.py) |
| Reference | Independent CadQuery 2.8.0 reconstruction | [Reference files](../reference/README.md) |
| Selection | Three named tests | [Owner ci.yml](../ci.yml) |

## 3. Verification checks

| ID | Subject | Pass criterion |
| --- | --- | --- |
| FB-01 | Body and envelope | One closed solid, nominal bounds (−11,−11,−20) to (11,11,20) mm, volume 11711.40681062187 mm³. |
| FB-02 | Editable dimensions | All eight nominal parameter names, units and values match YAML. Five original independent dimension changes match the bounds and volumes in section 4. Each restores to nominal. |
| FB-03 | Free / Installed | One configuration row Normal and one Installed rule driving installed. Unchecked value 0; checked value 1, same envelope, volume 11654.439532946024 mm³. Save and reopen Installed, then restore Free. No configuration errors. |
| FB-04 | Logo | Eleven surface points match section 4.2; three distinct island faces and a single recessed face for the seven recessed points. |
| FB-05 | Reference | Compare nominal Free with [regular-logo-reference.step](../reference/regular-logo-reference.step), blob 0b334add2ff25a4fab778487885b8f5c8bbaecf1. Surface deviation ≤0.05 mm, volume difference ≤0.05 mm³, sampling spacing 0.25 mm. |
| FB-06 | Independent heights | Edit upper and lower height separately and together. Match the independent volume and Z bounds in section 4.3; collar, slot root, both chamfers and engraving retain the specified geometry. Reopen the combined edited state, check Installed and restore Free and both heights. |

| Quantity | Limit |
| --- | --- |
| Body bounds and logo height | ±0.0001 mm |
| Volume | ±0.05 mm³ |
| Parameter values | Existing runner limit 1e-8 |
| Body count, closure, parameter names/units, rule state and face counts | Exact |

These are comparison limits, not manufacturing tolerances. The command
trace separately checks two cylinders, one cone, three chamfers, four
sketch fillets, two extrusions and one each of configure, rule and activate.

## 4. Test cases

| Case | Starting point | Action |
| --- | --- | --- |
| TC-01 | New model | Nominal geometry, inputs and construction; independent STEP in full/regression |
| TC-02 | Saved Free | Five dimension change/restore pairs |
| TC-03 | Saved Free | Switch Installed on, save/reopen, then switch off; measure four states |
| TC-04 | Saved Free | Independent and combined height edits, changed-state reopen, Installed/Free at combined heights, restore nominal |

### 4.1 Independent dimensional changes (TC-02)

Change one input at a time; restore it before the next change. Use the
independent volume in the table, not a result measured from the candidate.
Each restored state has the nominal volume in FB-01.

| Input | Changed value (mm) | Changed volume (mm³) | Restored value (mm) |
| --- | ---: | ---: | ---: |
| Hole diameter | 19.9 | 11595.461849569434 | 20 |
| Diametral interference | 0.3 | 11740.047820955848 | 0.2 |
| Rim diameter | 22.2 | 11721.507031003151 | 22 |
| Slot width | 1.6 | 11652.374848217261 | 1.5 |
| Slot corner radius | 0.6 | 11709.896013692185 | 0.5 |

The bounds remain nominal except for the rim change: X and Y extend to
±11.1 mm. The independent [reference calculation](../reference/reference_calculation.py)
generates these volumes. The test reads the nominal values and limits
from YAML and keeps changed-state volumes independent.

### 4.2 Configuration and logo (TC-03)

Open saved Free. Confirm the Normal row and unchecked Installed rule.
Enable the rule and activate Normal; check the parameter, volume, body
and logo. Save this Installed document and reopen it. Repeat the checks
before disabling the rule and activating Normal again. Restored Free
must match FB-01. In all four checked states, cast rays along −Z
from Z=25 mm at these XY points:

| Points (mm) | Expected Z (mm) |
| --- | ---: |
| (0,2), (−√3,−1), (√3,−1) | 20 |
| (0,0), (0,−2), (−√3,1), (√3,1) | 19.4 |
| (0,4), (2√3,0), (−2√3,0) | 19.4 |
| (5,0) | 20 |

The first three points must hit distinct faces; the seven recessed
points must hit the same engraved face. The outside point checks the
unengraved top surface.

### 4.3 Independent height changes (TC-04)

Keep the collar datum Z=0, the slot roof Z=-4 and all other inputs nominal.
Change the upper height to 25 mm and restore it; change insertion to 15 mm,
then upper height to 25 mm. Reopen the combined Free document, enable and
disable Installed, then restore both heights to 20 mm. Every state is one
closed body with XY bounds ±11 mm and the following independent geometry
from the reference calculation:

| Above (mm) | Insertion (mm) | State | Z bounds (mm) | Volume (mm³) |
| ---: | ---: | --- | --- | ---: |
| 20 | 20 | Free | -20 to 20 | 11711.406810621869 |
| 25 | 20 | Free | -20 to 25 | 13282.203137416764 |
| 20 | 15 | Free | -15 to 20 | 10415.975172082803 |
| 25 | 15 | Free | -15 to 25 | 11986.771498877701 |
| 25 | 15 | Installed | -15 to 25 | 11943.981054346315 |

Cast rays from below at (0,0) and (3,3) to check the roof and bottom;
from +X at Z=0.5 and 1.25 to check radii 10.5 and 11 mm at the fixed
collar; from +X at 0.3 mm below the head to check radius 9.7 mm.
At 0.5 mm above the lower end cast a diagonal horizontal ray: the radius
is `10 + e - 1 + 0.5*(sqrt(1 + (e/insertion)^2) - e/insertion)` mm,
where e=0.1 mm Free and 0 Installed. At the top, check the island at
(0,2), recessed centre and outside artwork at (5,0) for heights
above, above-0.6 and above. Apply the existing position and volume limits.
Verify the eight saved user parameters and Installed rule after reopen
and both configuration transitions. These sampled states are not a
continuous valid-range or mechanical strength qualification.

## 5. Execution

| Mode | Cases | Dimension edits | Configuration transitions | STEP |
| --- | --- | ---: | ---: | --- |
| baseline | TC-01 | 0 | 0 | No |
| focused | TC-01–04 | 15 | 4 | No |
| full | TC-01–04 | 15 | 4 | Yes |
| regression | TC-01–04 | 15 | 4 | Yes |

All three behavioural tests are required: the original dimension and
configuration checks and the independent height relationships.

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model flex-bench-dog --verification full
```

## 6. Limitations

The sampled changes do not prove continuous parameter ranges or every
combination. The nominal Installed and combined-height Free edited states are reopened. The STEP
comparison covers nominal Free, not Installed. Surface sampling does
not prove every point on the engraving. No elastic fit, force,
fatigue or material simulation is implied.

The [historical verification](../../../../docs/dhf/history/design/models/components/flex_bench_dog/verification.md)
records the earlier design work. The current reference is separate
from the older production STEP.
