# NRK — independent export comparison, 2026-12-14

This report describes a one-time independent check of actual SolidCraft output, not a change to the catalog acceptance criteria.

- Source: retained Onshape STEP, SHA-256 `8168e548dbf6e89f402a75ac6bf4f2ce002d6a855bd444a4a979b55ca7cbbffe`.
- Export: `models/nrk/model.step` from Actions artifact 16741252474, run [49269127663](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49269127663), source commit `fbb76ea7641cdd59c32d49472f63399b311e8cc3`.
- Export SHA-256: `096e2d93e4a4d870e4c8a9af9a2ed02b513a436b2a4dbae6c3a555b0313b1229`.
- Reader: CadQuery 2.8.0, OCP 7.9.3.1. Both files contain 23 valid solids. Match the six world-space bounding coordinates by minimum summed absolute deviation, requiring a unique one-to-one assignment.
- Compute each intersection using Open CASCADE Boolean common. Record the signed numerical residual `V(source) + V(export) - 2*V(common)`; small negative values indicate integration/Boolean numerical error, not negative physical difference.
- Maximum absolute bound error: 7.979e-9 mm. Maximum absolute volume delta: 6.036e-5 mm³. Maximum absolute symmetric residual: 8.968e-5 mm³.

| Source solid | Export solid | Signed residual (mm³) |
| ---: | ---: | ---: |
| 1 | 6 | -2.97889346e-6 |
| 2 | 23 | -2.97889346e-6 |
| 3 | 12 | -2.67881114e-5 |
| 4 | 21 | -1.04270293e-6 |
| 5 | 16 | 6.17664191e-5 |
| 6 | 18 | 1.49843690e-5 |
| 7 | 19 | 2.71946192e-7 |
| 8 | 20 | 1.75787136e-7 |
| 9 | 17 | 5.96743776e-5 |
| 10 | 15 | 2.79714004e-5 |
| 11 | 22 | -8.94156983e-7 |
| 12 | 5 | -9.31322575e-10 |
| 13 | 7 | -7.33416528e-9 |
| 14 | 13 | -6.81541860e-6 |
| 15 | 9 | -8.16071406e-8 |
| 16 | 10 | -3.23634595e-7 |
| 17 | 2 | 0.00000000e+0 |
| 18 | 1 | 0.00000000e+0 |
| 19 | 3 | -1.48657709e-5 |
| 20 | 11 | 8.96770507e-5 |
| 21 | 8 | -2.17086636e-5 |
| 22 | 14 | -6.81728125e-6 |
| 23 | 4 | 2.82285037e-5 |

For all unordered pairs, skip the Boolean common only if both source and export bounding boxes have no positive-length intersection on at least one axis. Report a pair if either computed intersection exceeds 0.001 mm³. The source and export have the same 13 pairs. Maximum absolute difference of their intersection volumes is 1.530e-5 mm³.

| Source solid pair | Source intersection (mm³) | Export intersection (mm³) |
| --- | ---: | ---: |
| 1, 7 | 809.83122594530 | 809.83122588022 |
| 1, 22 | 47.80351943534 | 47.80353472759 |
| 2, 14 | 47.80352281639 | 47.80352689203 |
| 3, 22 | 2.35499647981 | 2.35499638046 |
| 4, 6 | 577.99466900093 | 577.99467073222 |
| 7, 22 | 0.03972010739 | 0.03972007113 |
| 8, 20 | 119.17695322840 | 119.17695322153 |
| 10, 14 | 2.32931706587 | 2.32931705179 |
| 14, 15 | 108.56225396049 | 108.56225238005 |
| 14, 16 | 1.17801828547 | 1.17802174262 |
| 15, 22 | 108.56225238215 | 108.56225392172 |
| 16, 20 | 111.35314759563 | 111.35314759591 |
| 16, 22 | 1.17801864387 | 1.17802025601 |

The native assembly check failed after nominal geometry and occurrence matching, at paths (2,128) and (2,202), corresponding to the right side panel and right front handle bracket. The independently read actual export reproduces this source overlap (0.03972007113 vs 0.03972010739 mm³). Thus the exported solids are not missing this overlap. Investigate the native inspection/reporting discrepancy, including any documented minimum-volume policy, without changing the model or waiving the original contact. No assertion is made that the source overlaps are acceptable assembly clearances. The stricter native contract remains failing pending investigation.

The comparison is an independent nominal geometry diagnostic, not proof of saved parameter editability or functional clearance.

## Width-datum refactor: independent nominal regression

The owner retained this original reference rather than the two later ZIP exports. Actual export from CI [49356860895](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49356860895), artifact 16793820114, revision `7f469878108d6ed89a50e204e73610cca181b3ab`, SHA-256 `98b7e77993205ebd2daee3b19f586211482871e5b53ac59662b3356a3d14c103`. The same independent CadQuery/Open CASCADE method matched all 23 valid solids with maximum bound error 7.979e-9 mm, maximum volume delta 6.036e-5 mm³ and maximum absolute symmetric residual 8.968e-5 mm³. Nominal geometry therefore remains unchanged within the existing diagnostic limits after converting the side stations to editable first placements. This comparison does not establish edited-state fit or remedy the failing interference query.
