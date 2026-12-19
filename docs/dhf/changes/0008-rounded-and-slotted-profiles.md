# Issue #10 — Direct curved profiles for rounded and slotted boards

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Extend complete independent profile verification to six actual simple circular-boundary extrusions.

## Previous situation and problem

Rounded boards and slotted side boards used dense samples despite fully defined line/arc boundaries.

## Implemented changes

Added explicit extrusion axis/interval, oriented loops and circular arc segments with independent area, bounds, edge lengths, midpoints, plane and cylinder geometry. Scoped to four R4 boards and two V2 side boards with R15 slots; preserved all original contracts and remaining bracket/rear checks.

## Verification method

Nine isolated Python tests, independent CadQuery rounded/Boolean-slotted solids and STEP roundtrip; moved equal-volume slot mutation; full native both owners.

## Verification results

Local nine tests passed, all six generated and six reimported solids accepted, moved equal-bounds/volume slot rejected. Exact #113 47877959294 passed and permanent DEV ordinary/independent passed. Original acceptance target was 32 profile pairs, 49 bodies, 52 edits, 12 reopens and four remaining sampled calls; final detailed phase counts not recovered here.

## Deviations and limitations

Scope is explicit straight/circular extrusions, not generic arbitrary B-rep matching. Local test results do not prove native representation. No causal timing claim or tolerance change.

## Conclusion and acceptance

Accepted #113 at 99f29a61e66f390d1f91f558d1346501221de663.

## Remaining work

Retain complete topology rejection and address rear correction separately (0005).

## Evidence

Historical runs: [47877959294](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47877959294), [47879046524](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47879046524), [47879063425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47879063425).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0008-rounded-and-slotted-profiles.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Purpose
Extend the accepted direct profile method to the actual six remaining simple
extrusions with circular boundaries: four rounded bottom/roof boards and two
V2 side boards with hand slots. Do not compare millions of surface samples
when the complete profile is independently defined by lines and circular arcs.

### Change
- Keep the existing polygon form; add an explicit axis, extrusion interval,
  oriented outer loop and optional clockwise internal cut loops.
- Each segment is a line or circular arc with endpoint, center and signed
  sweep (maximum 180 degrees). Compute expected area, bounds, edge lengths,
  arc midpoints and plane/cylinder face locations and areas independently.
- Verify complete native face and edge inventory, closure and volume using
  the same strict tolerances. An unexpected face/edge, wrong radius, moved
  slot or invalid boundary fails; no fallback to sampling on mismatch.
- Scope only four R4 boards and two V2 side boards (R15 × 172 mm center
  spacing slot, 30 × 202 overall cut). Maintain every existing reference,
  parameter edit and reopen obligation. Retain all bracket comparisons and
  both V2 historical/corrected rear checks.
- Not a general arbitrary B-rep equivalence algorithm; support only the
  declared straight/circular extrusions. No SolidCraft or CBPF changes.
