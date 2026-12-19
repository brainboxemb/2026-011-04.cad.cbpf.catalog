# Issue #10 — Verify complete independent MFT worktop drawing

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Verify complete independent worktop boundary in standalone and installed contexts.

## Previous situation and problem

Repeated dense comparisons protected a known planar extrusion: 805×555×18 mm chamfered perimeter, 51 round Ø20 holes and eight slots.

## Implemented changes

Extended profile verifier with explicit full-circle inner loops, analytic cylindrical inventory and seam azimuth independence. One explicit independent profile in single-body reference gate; reuse the same owner-local drawing for installed identity/default-datum worktop.

## Verification method

Positive/mutation tests, complete native/reference topology and exact independent area/volume. Expected 8 outer line segments, 51 circles, 32 slot segments and 7397527.729135619 mm³. Retain all seven standalone and four assembly edits and other reference checks.

## Verification results

S119 standalone diagnostic 47883523033 passed 220 tests and seven edits, zero sampled calls, 18.773 s native /35.276 s host, profile 0.873 s. Reconciled S121 #120 exact 47884948464 passed and permanent DEV baseline/full 47889329856/47889348500 passed.

## Deviations and limitations

Diagnostic and reconciled runs differ in pin/scope; no controlled wall-time comparison. Historical 51-hole geometry applies to this revision, not later design changes.

## Conclusion and acceptance

Accepted #120 at c6a52e6fb0693f15da4510315f4565d8ea1b7445.

## Remaining work

Keep one independent drawing and explicit placement checks; preserve later approved geometry changes separately.

## Evidence

Historical runs: [47883523033](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47883523033), [47884948464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884948464), [47889329856](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47889329856), [47889348500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47889348500).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0004-mft-worktop-profile.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Scope
The standalone Simple MFT and assembled worktop repeat dense comparisons
of the same source design. The worktop has an independently specified
805 × 555 × 18 mm chamfered perimeter, 51 surviving round 20 mm holes,
and eight 24 mm wide slots with 80 mm center spacing. Use the actual
complete 2D boundary rather than a distance field.

Extend the existing straight/circular-arc profile verifier with explicit
full-circle internal cut loops. A closed circle has arbitrary seam
azimuth; prove its entire analytic cylinder, exact circumference, radial
location, cap plane and straight axial seam instead of requiring a fixed
native seam vertex. Keep complete face/edge inventory and original tight
geometry and volume tolerances. No relaxed comparison fallback.
Allow exactly one explicit independent profile in the existing single-body
STEP gate. Retain the immutable historical STEP and compare both bodies
against the same independent drawing. All other parameter/presentation,
material, cylindrical-wall and edited-state checks remain.

Independent counts: 8 outer line segments, 51 full circles, 8 × 4 slot
segments; 93 faces, 273 edges, 182 vertices when each full circle has one
native seam. The expected volume is 7397527.729135619 mm³. Full native
qualification must prove the actual API seam representation, not a mock
assumption. The existing #115 S121 pin qualification is not interrupted;
this first standalone proof uses the unchanged accepted catalog pin.
The assembly should reuse the same independent drawing only after success.

### Acceptance
- [ ] Positive and mutation tests with a displaced circle at equal volume
  and bounds; seam azimuth invariant, incorrect length/position rejected.
- [ ] Existing build tests and full native standalone Simple MFT proof:
  original candidate/reference complete topology and independent drawing.
- [ ] Preserve every original edit check and reference byte.
- [ ] Record measured RPC/phase differences; integrate only after
  reconciliation with the accepted S121 pin and pending profile changes.
