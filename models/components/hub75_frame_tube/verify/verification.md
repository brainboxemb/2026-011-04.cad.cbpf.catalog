# HUB75 Frame Tube — Verification Specification

## 1. Model description

The [HUB75 Frame Tube](../cbpf/hub75_frame_tube_10mm.py) is a hollow aluminium tube
supporting the HUB75 display frame. It is centred at the origin along X.
The outside diameter is 10 mm, the wall thickness 1 mm and the inside
diameter 8 mm. Only the length is editable; nominal length is 360 mm.
The assembly sets the tube placement separately.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| CBPF / SolidCraft | Build, measure and edit | [Root ci.yml](../../../../ci.yml) |
| Runner | CAD checks | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| Independent expectations | Nominal dimensions, walls, parameters and presentation | [model.expected.yml](model.expected.yml) |
| Behaviour checks | Length changes | [model.verify.py](model.verify.py) |
| Design source | Retained parent-document note | [Reference files](../reference/README.md) |
| Test selection | Existing named test | [Owner ci.yml](../ci.yml) |

## 3. Verification checks

| ID | Subject | Pass criterion |
| --- | --- | --- |
| HT-01 | Body and envelope | One closed solid; bounds (−L/2,−5,−5) to (L/2,5,5) mm; volume 9πL mm³. |
| HT-02 | Hollow cross section | Two full-sweep coaxial cylindrical walls about X, radii 5 and 4 mm, centred at Y=Z=0 and spanning −L/2 to L/2. Bore axis clear throughout the length. |
| HT-03 | Parameter and presentation | One user parameter length_mm (mm), nominal 360; aluminium density 2.7 g/cm³, colour #C4C8CB. |

| Quantity | Limit |
| --- | --- |
| Bounds and wall geometry | ±0.0001 mm |
| Volume | ±0.01 mm³ |
| Parameter values | Existing runner limit 1e-8 mm |
| Body count, closure, parameter inventory and clear bore | Exact |

The construction check requires one extrusion. The current annular
sketch contains both circles; it does not use a separate bore cut.
These comparison limits are not manufacturing tolerances.

## 4. Test cases

| Case | Action |
| --- | --- |
| TC-01 | Build nominal model; check HT-01–03 and command count. |
| TC-02 | Open saved nominal model; apply three length changes, check HT-01–03 each time. |

| Length (mm) | X bounds (mm) | Volume (mm³) |
| ---: | ---: | ---: |
| 300 | −150 to 150 | 8482.300164692441 |
| 500 | −250 to 250 | 14137.16694115407 |
| 360 | −180 to 180 | 10178.760197630929 |

The independent annular area is π(5²−4²)=9π mm². The test reads the
radii, nominal length, fixed bounds, wall expectations and limits from
YAML, then calculates the area and volume for each changed length.
The wall interval changes with length; the axis, centre, radii and
full sweep do not. The inner wall retains the clear-bore check.

## 5. Execution

| Mode | Cases | Length edits |
| --- | --- | ---: |
| baseline | TC-01 | 0 |
| focused | TC-01–02 | 3 |
| full | TC-01–02 | 3 |
| regression | TC-01–02 | 3 |

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model hub75-frame-tube-10mm --verification full
```

## 6. Limitations

No edited save/reopen is asserted. The retained design note describes
the parent document but the original SC/JSON assets are not retained
here. There is no independent STEP comparison. The checks establish
the ideal annular geometry and edited lengths, not manufacturing
tolerances, physical material strength or assembly fit.
