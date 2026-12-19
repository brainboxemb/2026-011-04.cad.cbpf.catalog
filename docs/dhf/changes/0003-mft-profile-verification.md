# Issue #10 — Direct MFT right-extension and GuideRail profiles

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Replace unnecessary sampled comparisons for the right extension and guide; retain meaningful historic dog evidence.

## Previous situation and problem

Prior focused S121 run used seven compare calls (62.84 summed seconds) including simple explicitly known extrusions and a recorded non-gating dog comparison.

## Implemented changes

Verified plain right extension 195×555×18 mm and measured 59-vertex Festool guide profile from independent drawings for both candidate and historical reference. Retained original dog STEP signature, independently expected Installed geometry and 11 logo checks, and retired only the unused sampled dog diagnostic.

## Verification method

Full S121 MFT with all 11 bodies, contacts, 40/40/21 rail openings, four edits, historic 17-region left discrepancy and remaining sampled pairs.

## Verification results

Diagnostic 47882457668 passed 216 build tests, 11 closed bodies, four edits and both profiles. Sampled calls 7→4, 20528774 points eliminated. Native 121.117→67.025 s, summed compare 62.837→29.675 s. Reconciled exact #118 47884384811 and permanent DEV passed.

## Deviations and limitations

Different runner, not controlled timing. Historical dog comparison was not a pass assertion; original reference evidence retained. No geometry change or relaxation.

## Conclusion and acceptance

Accepted #118 at 93e622413c28dfd5816a16b724534733048515cf.

## Remaining work

Retain guide source data blob and distinct historic/current checks; remaining worktop and rail comparisons addressed separately.

## Evidence

Historical runs: [47880199845](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47880199845), [47882457668](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47882457668), [47884384811](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884384811), [47884820386](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884820386), [47884843407](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47884843407).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0003-mft-profile-verification.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Scope
Start from actual S121 consumer evidence #115; this isolated dependent
candidate must not be merged before that pin/model is accepted on DEV.
S121 focused run 47880199845 measured 7 inspect.compare calls / 62.84 s,
native wall 121.12 s. Three calls are unnecessary for the following reasons.

- The right extension is a plain 195 × 555 × 18 mm board. Verify both
  candidate and historical reference against its independently specified
  rectangular drawing (12 edges, 6 faces, 1948050 mm³).
- GuideRail is a fixed measured 59-vertex Festool cross section, original
  data blob bdc9595202ad73b0c62f4d421bde38aafe915481. Independently calculated
  shoelace area 446.7737 mm², length 800 mm, volume 357418.96 mm³,
  177 edges and 61 faces. Translate the original source coordinates to
  the explicit assembly datums X321.9, Z18, Y[-400,400]. Verify the entire
  boundary of both solids using the already accepted profile verifier.
- Historical FlexBenchDog is known intentionally different after the
  approved logo and Installed state; the old sampled comparison was
  recorded but never a pass assertion. Keep original STEP blob, exact
  historic closed/bounds/volume signature, current independently expected
  Installed geometry and 11 explicit logo surface checks. Link the old
  diagnostic evidence instead of repeating it every run.
- Retain all other source comparisons, all 11 bodies, contacts, 40/40/21
  openings, four root edits and the 17-region left-rail discrepancy.
  Do not lower tolerances or modify any geometry, engine or reference.

The two former direct profile comparisons executed 20,399,900 sample
points combined; the old dog sampled another 128,874. Expected remaining
sampled calls: four, not seven. Time gain must be measured.

### Acceptance
- [x] Full targeted actual S121 MFT qualification, both profile pairs
  accepted independently, exact original reference and all other checks.
- [x] Inspect actual phase times and RPC counts; no runner-controlled claim.
- [ ] Requalify exact reconciled candidate after #115 and #116.
- [x] Keep existing global full qualification rules.
