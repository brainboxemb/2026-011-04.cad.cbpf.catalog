# Independent rear-board correction profiles

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Verify the historical stock and corrected rear-board design independently rather than repeating migration sampling.

## Previous situation and problem

The corrected rear board differs intentionally from original stock; recurring dense comparison duplicated known migration evidence.

## Implemented changes

Defined explicit line/arc profiles for original 844×374×9 mm stock and corrected board with two 50 mm deep, 202 mm high R20 notches. Kept both immutable STEP blobs and prior migration evidence. Added side-face centroid discrimination.

## Verification method

Independent OCCT construction by subtracting rounded solids, STEP roundtrip and exact original/corrected boundaries; reject wrong signatures and retain unique mismatch and existing full display checks.

## Verification results

Original volume 2840904 mm³, corrected 2662194.266447077 mm³; two removed regions approximately 89354.86677646 mm³ each. Local boundaries passed. Exact #114 CI 47879710211 and permanent DEV ordinary/independent passed.

## Deviations and limitations

Local independent geometry is supplementary, not native CI. No repeated sampled region comparison claimed; historical migration run retained. Final isolated phase timing not recovered. No geometry, reference or tolerance change.

## Conclusion and acceptance

Accepted #114 at 1e6f19371d0569f2a75b007ba7dc77e27abe8274.

## Remaining work

Maintain separate exact original and corrected expectations; preserve sampled correction for other contracts without explicit profiles.

## Evidence

Historical runs: [47573712942](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47573712942), [47879710211](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47879710211), [47880468156](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47880468156), [47880488434](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47880488434).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0005-rear-board-profiles.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

Continue issue #10 after PR #113: check the actual design, not repeated surface sampling.

- Original STEP and corrected STEP remain pinned and independently imported.
- Original stock is 844 × 374 × 9 mm; corrected board has two 50 mm deep, 202 mm high side notches with R20. Explicit line/arc boundaries verify candidate, historical stock and corrected STEP separately.
- Historical migration evidence (run 47573712942) remains recorded; no new claim of a sampled region comparison. Current acceptance requires unique mismatch, exact recorded signatures, complete boundary and separate corrected reference. The old sampled correction remains available for contracts without profiles.
- Distinguish coplanar side faces by centroid as well as normal, plane and area.
- Independent local OCCT construction by subtracting two rounded solids, and STEP roundtrip: original 2,840,904 mm³, corrected 2,662,194.266447077 mm³, two removed regions each approximately 89,354.86677646 mm³. Both actual and imported boundaries passed.
- Native qualification required before integration. No change to model, tolerance, reference assets, or parameter coverage.
