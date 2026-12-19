# i002 — Engineering quality and verification documentation

## Objective

Give each catalog owner a readable verification specification and improve source and verification maintainability.

## Previous situation and problem

Verification was difficult to understand without reading code. The Bolted Flange pilot was extended before its independent requirements had been agreed; existing assertions were reverse-documented as requirements.

## Implemented changes

Created owner-local verification descriptions and reviewed the model groups. Preserved geometry, numeric expectations, tolerances, toolchain and verification modes.

## Verification method

Checked the documentation inventory and actual owner selection; ran the final full catalog candidate and both permanent DEV gates. The original delivery also checked relative links and annotation imports.

## Verification results

All 33 owners with independent expected contracts received a specification. The five other model configuration files were directory groups. The final candidate and permanent gates passed.

## Deviations and limitations

Twelve superseded narrow runs and one cancelled full run were avoidable. The work request retained its pilot selection while owner-group changes were pushed. A wrong annotation import was corrected. Passing the pilot did not constitute approval of the design requirements. Active labor was not measured.

## Conclusion and acceptance

Accepted on DEV on 8 December 2026 as documentation work. The subsequent i003 review explicitly corrected the requirement-approval error; i002 did not establish independent design acceptance for all owners.

## Remaining work

Agree independent requirements before implementing checks. Batch model-group changes before CI, review the actual selection and test the design rather than merely documenting existing assertions.

## Evidence

| Gate | Exact source/run | Result |
| --- | --- | --- |
| Bolted Flange full pilot | 7bea2de6 / [48053940439](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48053940439) | Pass: 245 build tests, 1 model, 15 native edits, 16 face observations, 248 rays. Native 4.66 s; host 25.91 s. |
| Full candidate | bcd3732b8dbb5a25b90b85e8b0ec21993f8daa1a / [48058467962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48058467962) | Pass: 408 module tests (9 + 245 + 104 + 18 + 32), 52/52 cases, 306 native edit calls. Native 304.13 s; host 324.58 s. Three workers, six native sessions. |
| Integration | #169 / 238bf59f8cc6bf021f28bf5eacd240ec1c4bedc6 | Repository /merge policy, identical candidate and merged tree fa63eb2a4345f6de87ac183180affb143afb66cc. |
| Permanent DEV build | [48059617482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059617482) | Pass: all 52 native cases, native 97.52 s, host 115.99 s |
| Independent DEV qualification | [48059634223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059634223) | Pass: all 52 full cases, 306 native edit calls with zero failures, native 275.64 s, host 292.79 s |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/i002-engineering-quality.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
