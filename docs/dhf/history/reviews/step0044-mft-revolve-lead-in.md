# Step0044 — Simple MFT revolved dog-hole lead-in

## Objective

Add a printable and machinable top lead-in to the MFT dog holes without duplicating the repeated cutting operation.

## Previous situation and problem

The existing hole pattern lacked the requested top bevel. Several alternative constructions had different measured costs.

## Implemented changes

Adopted one revolved cut and a centered 9 × 7 rectangular feature pattern with twelve omissions. Used the trial 0.5 mm × 45-degree bevel, retaining 51 Ø20 bores, eight slots, outer contour and assembly placement at that revision.

## Verification method

Compared grouped, countersink, revolve and original diagnostic constructions. Qualified the selected worktop and consuming MFT against independent nominal volume and profile evidence, eight standalone edits, four assembly edits and saved reopen checks.

## Verification results

Diagnostic case times: grouped 118.24 s, countersink 77.03 s, revolve 22.16 s, original 27.08 s. The final two-case candidate passed 309 tests and CAD in 64.66 s (76.80 s pipeline); permanent baseline 17.31/28.62 s and independent full 48.70/65.83 s. The independent nominal volume was 7397120.500187897 mm³, removal 407.228947722 mm³.

## Deviations and limitations

The diagnostic cases ran concurrently, not as a controlled crossover. The first assembly candidate failed because of a standalone material assertion; the verifier was corrected without changing geometry. The 0.5 mm bevel was an implementation assumption, not a separately specified owner dimension. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV for Change 0135 after the final permanent gates and Pages deployment. The selected revolve geometry passed; isolated performance improvement and physical manufacture were not demonstrated.

## Remaining work

Preserve the historical reference and deliberate volume difference. Treat the subsequent central-hole omission and later MFT revisions as distinct changes; do not present this historical 51-hole count as current. Controlled coupler performance work remains #415.

## Evidence

Accepted Change 0135 / #286 / PR #414 on DEV `13b9e35792441980583ccb35f6c6faf907d19339`, CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Maintainer selected revolve after diagnostic #413. Retained the trial 0.5 mm × 45° upper bevel as the implementation assumption, not a separately specified dimension. One revolved cut and a centered 9 × 7 rectangular feature pattern with twelve omissions; 51 Ø20 bores, eight slots, outer contour and assembly placements retained. New nominal volume 7397120.500187897 mm³, deliberate removal 407.228947722 mm³. Historical STEP and original independent profile unchanged.

| Run | Result | CAD / pipeline |
|---|---|---|
| 48841135312 | Four diagnostic approaches passed; grouped 118.24 s, countersink 77.03 s, revolve 22.16 s, original 27.08 s per case | Concurrent, not controlled |
| 48847052516 | 309 build tests and standalone passed; assembly failed first edit on one-body material assertion | Standalone 28.55 s |
| 48847435882 | 309 tests, both full cases passed, exact candidate 2f82a0ee37a084bbea0b2d380672144ba6c38608 | 64.66 / 76.80 s |
| 48847950190 | Permanent baseline both passed | 17.31 / 28.62 s |
| 48847990948 | Independent full both passed | 48.70 / 65.83 s |
| 48848162620 / 48848333793 | Pages assembly and deployment passed (deployment attempt 2) | Not measured |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0044-mft-revolve-lead-in.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
