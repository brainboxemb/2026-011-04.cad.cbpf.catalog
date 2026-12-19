# Simple Box — design verification

## Design intent and independent basis

Independent rectangular solid 40×30×10 mm, centered in XY and resting at Z=0. Volume follows length×width×height, not a candidate measurement.

## Requirements and proof

| ID | Observable requirement and acceptance | Verification |
| --- | --- | --- |
| SB-01 | Exactly one closed body; minimum (−20,−15,0), maximum (20,15,10), coordinate error ≤0.0001 mm. | Nominal YAML measurement. |
| SB-02 | Volume 12000 mm³, absolute error ≤0.01 mm³. | Nominal YAML measurement. |

## Coverage and limitations

Only nominal geometry is declared. There is no parameter-table, behavioral edit, reference STEP or persistence requirement in this contract. Do not infer one from the model source.

[Executable contract](model.expected.yml) owns exact numeric expectations. Numeric tolerances are inherited verification limits, not manufacturing tolerances. See the [verification guide](../../../docs/dhf/architecture/verification.md).
