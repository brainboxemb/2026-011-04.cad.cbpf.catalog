# Step0008 — Vent Plate verification specification and coverage

## Objective

Improve independent corner verification and exercise the Vent Plate's main dimensions and combined input state.

## Previous situation and problem

The prior twelve edits did not separately exercise length, width and corner radius. Opening coordinates and volume alone did not establish all wall connections.

## Implemented changes

Added three independent dimension edits and one combined edit of all twelve inputs. Added direct corner geometry measurements; retained the existing opening checks.

## Verification method

Calculated the tested opening positions and separation independently; ran sixteen full edits and the single combined regression.

## Verification results

Both candidate profiles passed. Nominal volume was 32132.247719318984 mm³. The permanent gates did not select this parked owner.

## Deviations and limitations

Separate coordinate lists do not prove opening connectivity or through-depth. Arbitrary count boundaries and edited persistence are unproved. A mistaken module lookup was corrected during the review. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026. The new tests improve coverage of tested states without changing the geometry.

## Remaining work

Define through-opening or wall witnesses where the design requires them. The later Change 0082 named the actual cut for the rectangular pattern; all sixteen edits and nominal reopen passed in run 48394683576.

## Evidence

Accepted on DEV on 2026-12-09. Issue #205, Change 0030, PR #206.

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 2eefee5d / [48245784797](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245784797) | 1 variant, 1 edit, passed | 1.50 | 21.40 |
| Full | faf98ab1 / [48245931223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245931223) | 1 variant, 16 edits, passed | 2.46 | 20.19 |
| DEV build | e1f2ae4a / [48246073381](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246073381) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | e1f2ae4a / [48246085988](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246085988) | 32 Pages module tests passed; no active affected model | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0008-vent-plate.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
