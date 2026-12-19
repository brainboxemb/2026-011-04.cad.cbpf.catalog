# Issue #10 — Direct folded rail profile verification

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Verify the three actual folded MFT rails directly against independent section and opening geometry.

## Previous situation and problem

S121 prior three sampled comparisons consumed 27.14 s; the historical 519 mm left rail has a known 17-opening discrepancy.

## Implemented changes

Defined finished C-section 27×18 mm, 1.25 mm wall, 15 mm opening, R1.25 inner radius, and independent through-opening drawing. Proved native split-cylinder and separated end-cap topology as explicit representations. Retained 40/40/21 current openings, distinct historical four-opening rail and 17-opening delta.

## Verification method

Check all faces and edges, independent line/arc/circle geometry and axial seams, closure, volume, placement and every historical/native pair. Require actual native equal-volume displaced-hole mutation rejection and original edits.

## Verification results

Raw runs 47890147498 and 47890584071 failed closed: 158 faces/436 edges versus logical 122/340. Nine end regions per end and half-cylinder splits explained the complete extra inventory. Exact #121 CI 47891225636 and permanent DEV 47891692223/47891712335 passed. Subsequent 0007 evidence records zero sampled calls in Simple MFT.

## Deviations and limitations

Unexpected raw topology was not ignored; no tolerance relaxation or fallback. Final isolated phase time and mutation output not separately recovered here. No claim of arbitrary seam/split acceptance.

## Conclusion and acceptance

Accepted #121 at 5a62fd01fa4dd8637769510d2073d289e6cb43af.

## Remaining work

Reuse independent section under component ownership where applicable (0007); preserve complete topology proof.

## Evidence

Historical runs: [47884948464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884948464), [47890147498](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47890147498), [47890584071](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47890584071), [47891225636](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47891225636), [47891692223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47891692223), [47891712335](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47891712335).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0002-mft-folded-rail-profiles.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Design and verification change

The three remaining Simple MFT comparisons are the two identical 1000 mm
rails and the 519 mm left rail with a known historical pattern discrepancy.
The accepted S121 run 47884948464 measured 27.14 s of sampled comparisons:
two times 11,216,646 sample points, plus 6,726,993 for the left rail.

Replace all three by an independently drawn finished C-section
(27 x 18 mm, 1.25 wall, 15 opening, R1.25 inside), extruded along length,
and a separate independent through-opening drawing on the back web.
Compare full analytic plane/cylinder inventories, line/arc/circle edges,
bounds, closed volume and exact placement, for both native and immutable
STEP bodies. The old left rail contains only four seed openings; require
its complete distinct drawing and the exact 17-opening subset/delta.
No modeled geometry, historical reference bytes, edit sequence or
tolerances are changed. Seam-free versus fully exposed circular seams
are explicit representation alternatives, not ignored edges.

### Acceptance

- Full targeted Simple MFT assembly qualification on the S121 pin.
- Verify all three physical occurrences and both sides of each pair.
- Actual native upper-rail observation rejects an equal-volume displaced
  round opening. Existing edits and other profile checks remain unchanged.
- Verify exact 40/40/21 current openings, 4 historical left openings and
  expected volume discrepancy; no sampled compare calls for this assembly.
- Record native measured time and compare-call counts; do not merge on a
  failed or incomplete qualification. No fallback to a weaker test.
