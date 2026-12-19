# i003 follow-up — Explicit model test selection

## Objective

Select Bolted Flange model tests explicitly instead of inferring regression coverage from a Python function name.

## Previous situation and problem

Implicit test naming hid the intended test selection. The initial solution had only been demonstrated for a single-body model.

## Implemented changes

Declared nine full tests and one regression test in the owner configuration. Retained the existing runner and validation of missing, duplicate and invalid test names.

## Verification method

Tested the configuration and runner, including invalid selections, then built the single Bolted Flange variant with both profiles and checked permanent DEV.

## Verification results

The full candidate completed 16 edits in 4.96 s of CAD work (21.57 s pipeline); permanent full took 6.35 s CAD (20.69 s pipeline). The permanent baseline passed in 1.25 s CAD. All required checks passed.

## Deviations and limitations

A connector script syntax error was corrected before execution. No failed qualification runs were recorded. The selected scope is one model, not the entire catalog; no general assembly-selection policy was established.

## Conclusion and acceptance

Accepted on DEV on 8 December 2026. Explicit selection replaces the naming convention without altering geometry or tolerances.

## Remaining work

Before extending this selection scheme, identify which independent checks every omitted test provides. Keep runtime preparation and full workflow overhead separate from CAD time.

## Evidence

| Gate | Revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 06859b7a / [48129231030](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129231030) | 253 build tests; one variant, one edit | 1.49 | 22.96 |
| Full | ffa04bdf / [48129508411](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129508411) | 253 build tests; one variant, 16 edits | 4.96 | 21.57 |
| DEV baseline | 7e2529e8 / [48129722851](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129722851) | Passed, one variant, publication skipped | 1.25 | 22.38 |
| DEV full | 7e2529e8 / [48129744712](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129744712) | Passed, one variant, 16 edits, zero failures | 6.35 | 20.69 |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/i003-explicit-model-tests-follow-up.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
