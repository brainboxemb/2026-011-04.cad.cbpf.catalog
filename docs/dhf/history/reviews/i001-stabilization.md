# i001 — Catalog stabilization and development governance

## Objective

Establish a stable MAIN revision and introduce numbered change and review records without adding catalog milestones to CI.

## Previous situation and problem

Development and stable delivery were not sufficiently separated. The project needed a reliable publication boundary, traceable changes and independent verification of the HUB75 mounts.

## Implemented changes

Integrated the independent mount checks, assigned historical change identifiers and adopted the existing CBPF-style governance. Promoted the accepted DEV revision to MAIN.

## Verification method

Checked the retained change files and links, exact candidate and merged trees, the promotion evidence, software suites, permanent MAIN build and website deployment.

## Verification results

The stable build retained 49 public variants; the qualification inventory comprised 52 cases, including three internal cases. The promotion ran five module suites (408 tests in total). The earlier full qualification evidence was retained; the promotion was not a new full qualification.

## Deviations and limitations

An initial multiline merge comment was ignored. The exact standalone command resolved it. Premature progress reports and repeated CI checks interrupted the requested work. Active labor was not measured. Neither the 90 s baseline goal nor the 240 s full goal was met.

## Conclusion and acceptance

The stable boundary and governance were accepted on 8 December 2026. Catalog performance and independent design requirements were not resolved by this delivery.

## Remaining work

Use the exact merge command; finish the agreed gates before reporting completion. Compare equivalent verification inventories and profiles under comparable runner conditions before claiming a performance improvement. Continue independent requirements work in i002/i003.

## Evidence

| Run | Scope | CAD build and verification (s) | Total build pipeline (s) | Result |
| --- | --- | ---: | ---: | --- |
| 48047752923 | #163 full candidate, 52 cases | 456.92 | 480.17 | passed |
| 48050683517 | aa06d796 DEV baseline, 52 cases | 136.34 | 150.65 | passed |
| 48050697469 | aa06d796 independent full, 52 cases | 442.76 | 463.13 | passed |
| 48051021931 | #166 full candidate, 52 cases | 381.76 | 399.44 | passed |
| 48052211190 / 48052227323 | 5bf70a41 permanent build / impacted regression | — | — | passed, no model output |
| 48052395079 | #167 full promotion, 52 cases | 370.31 | 388.25 | passed |
| 48053879993 | 14063069 permanent MAIN baseline, exact promotion receipt | 107.86 | 128.75 | passed |
| 48054355379 / 48054525117 | MAIN Pages generation and deployment | — | — | passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/i001-stabilization.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
