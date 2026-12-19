# Step0044 — Flex Bench Dog rounded cross (Change 0071)

## Objective

Replace coordinate-picked solid fillets at the four inward cross corners with the same rounded sketch geometry. Preserve the existing flat-ended slot and the Installed bench dog behavior.

## Previous situation and problem

The construction used four edge picks after cutting the cross. This hid the intended physical corner radii and relied on fragile numeric positions. A separate proposal to round the upper termination would change the physical design.

## Implemented changes

Defined the four inward radii in the XY sketch and kept the 16 mm cut depth, flat roof at Z=-4, six parameters, exterior geometry and independent Free-state STEP. Tested a semantic TOP selection for the head chamfer separately. Restored the existing head selection after that test failed.

## Verification method

Ran the two actual affected cases: Flex Bench Dog and the Simple MFT assembly that consumes its Installed state. Checked the existing independent volume, logo and reference geometry, ten dimensional edits, two configuration changes, saved Installed behavior and four assembly edits.

## Verification results

| Gate | Result | CAD (s) | Pipeline (s) |
| --- | --- | ---: | ---: |
| Initial candidate [48377301400](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48377301400) | Rejected: TOP did not identify one exact face | — | — |
| Final candidate [48377737491](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48377737491) | Two cases, ten dimension edits, two configuration changes and four assembly edits passed | 54.98 | 69.77 |
| Permanent DEV [48379538772](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48379538772) | Passed | — | — |
| Independent DEV [48379559667](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48379559667) | Passed | — | — |

## Deviations and limitations

The failed first run concerned the head selection, not the sketch radii. The rounded upper termination was not approved or adopted. The retained STEP and edited states do not establish strength or printed fit. No controlled performance comparison was recorded.

The historical identifier Step0044 was also used for the later MFT lead-in review. Both records retain their original identifiers and distinct Change numbers; this review does not renumber either delivery.

## Conclusion and acceptance

Accepted via [#327](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/327) at DEV `1ef116cea31957ba16379d4f901fa5469c2bc979`. The construction change preserved the verified geometry. The separate upper-root redesign remained unmerged.

## Remaining work

Address the upper-root design separately under [#260](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/260) and the public edge selection capability upstream. Retain the independent reference.

## Evidence

[Change 0071](../../changes/0071-step0044-flex-rounded-cross.md), [#327](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/327), final candidate `5cf23974`, permanent gates above and cleanup [48379544059](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48379544059). The separate [MFT lead-in review](step0044-mft-revolve-lead-in.md) concerns Change 0135.

This review was reconstructed on 2026-12-19 from the accepted Change records and original PRs. Selected run metadata was checked against GitHub; detailed historical measurements are from the retained evidence. Historical tests were not rerun. [Source record snapshot](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/d466185417c1631e5f96ccdd83e5633f067c93d7/docs/dhf/changes).
