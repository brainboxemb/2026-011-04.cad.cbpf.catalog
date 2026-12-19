# Step0039 — Wood V2 source quality

## Objective

Separate physical Wood V2 cabinet parts, assemblies and material ownership without changing the existing panel arrangement.

## Previous situation and problem

The earlier source mixed mechanical responsibilities and converted fixed constants unnecessarily. Later cabinet presentation and detailed panel integration needed their own verification.

## Implemented changes

Split the cabinet construction into physical parts and assemblies; removed num() around fixed handle-slot constants only. Retained symbolic inputs and the independent reference contract. Later changes added stored views and detailed integration checks.

## Verification method

Ran the original 26-body case, 14 parameters, 28 edits and seven edited reopens. For the later display changes, checked independent Basic STEP comparisons, Detailed placement and the 104 existing edit transactions.

## Verification results

The original candidate passed. Change 0130 later passed 309 build tests, 104 edits, 28 named checks and both Basic comparisons (269.78 s CAD / 285.52 s pipeline). The same DEV source passed 54 baseline cases at 152.98 s CAD and 54 full cases at 364.37 s CAD. All 16 display PNG/STEP blobs were unchanged.

## Deviations and limitations

Native edit telemetry returned zero counters despite passing geometry. The telemetry itself was not certified. Detailed cases were missing from old scheduling weights. Different inventories and runners prevent a causal speedup claim. Physical electrical and fit questions remained. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for original source quality; subsequent presentation and integration changes were accepted separately. The later full-catalog measurement did not meet the 240 s goal.

## Remaining work

Review detailed display creation and repeated parameter checks under #10 using equivalent profiles. The later scheduling refresh (0131, then 0211) must not be reported as a durable performance improvement without measured comparable runs.

## Evidence

Accepted on DEV on 2026-12-09; #133, Change 0066, PR [#317](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/317).

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | 8a51cb38 / [48345339994](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48345339994) | 1 cases, 28 edits passed |
| DEV primary | [48346800263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48346800263) | Passed |
| DEV impacted | [48346820747](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48346820747) | Passed |

| PR | Exact full run | CAD / pipeline (s) | Permanent full run | CAD / pipeline (s) |
| --- | --- | ---: | --- | ---: |
| #392 | 48577445474 | 45.98 / 57.25 | 48578693304 | 35.58 / 51.50 |
| #393 | 48578978056 | 36.30 / 50.85 | 48579426139 | 47.58 / 62.23 |
| #394 | 48580100209 | 84.13 / 95.50 | 48580764391 | 80.23 / 93.05 |

| PR | Exact full run | CAD / pipeline (s) | Permanent full run | CAD / pipeline (s) |
| --- | --- | ---: | --- | ---: |
| #398 | 48587046037 | 77.51 / 88.70 | 48587865739 | 62.69 / 76.73 |
| #399 | 48589610446 | 72.73 / 88.07 | 48590350447 | 117.25 / 129.02 |
| #400 | 48591078493 | 81.24 / 95.11 | 48591731807 (53 cases) | 502.97 / 514.78 |
| #401 | 48592351713 | 161.10 / 175.62 | 48594859157 | 256.30 / 272.88 |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0039-wood-v2-source-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
