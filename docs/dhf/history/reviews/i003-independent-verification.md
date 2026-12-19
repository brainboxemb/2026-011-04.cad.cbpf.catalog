# i003 — Independent verification plan and regression

## Objective

Establish an independently specified Bolted Flange pilot and a justified focused regression.

## Previous situation and problem

i002 documented existing assertions as if they were independent requirements and rolled the approach out before approval. A technically green pilot did not resolve design acceptance.

## Implemented changes

Rewrote the pilot plan around independent dimensions, expected results, inspection methods and pass/fail limits. Aligned the instructions and verification guidance; retained separate numerical tolerance discussions.

## Verification method

Reviewed the pilot design contract, ran the selected regression and full verification, and checked permanent DEV acceptance. Exercised selection with Git-history fixtures.

## Verification results

The pilot and reduced regression structure passed the required gates. Only the agreed Bolted Flange scope was accepted. The original evidence records the complete run sequence.

## Deviations and limitations

The maintainer had to repeat the completion request after status reports at 17:22 and 17:24 UTC. Merge-to-permanent qualification elapsed 6m16s; active labor was not measured. This was a continuity failure, not evidence of CAD slowness.

## Conclusion and acceptance

Accepted on DEV on 8 December 2026. The pilot demonstrates the required approach; it does not authorize catalog-wide rollout or a tolerance change.

## Remaining work

Resolve independent numerical design decisions in #174. Obtain explicit agreement before expanding to other models. Complete the integration, permanent gates and issue closure before reporting the delivery finished.

## Evidence

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Focused full pilot | 4bc95682 / [48093241563](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48093241563) | 245 host tests; 1 model, 15 edits; native 6.04 s, host 24.68 s |
| Regression controls | 53cc2267 / [48097010291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097010291) | 359 host tests; 3 models, 9 edits (Flange 1, Sample Plate 4, Simple MFT Assembly 4); native 65.69 s, host 82.13 s |
| Initial full candidate | e3cde1a0 / [48097551413](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097551413) | 418 host tests; 52 variants, 307 edits; native 448.44 s, host 468.25 s |
| Rename safety correction | e343e7c9 / [48112823312](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48112823312) | 420 host tests; 52 variants, 307 edits; native 366.03 s, host 392.25 s |
| Final exact full candidate | 4e8623e56cea581674e83c2c5684ef81035e2687 / [48115720023](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48115720023) | 420 host tests (9+250+111+18+32); 52/52 variants, 307 edits, zero failures; native 368.94 s, host 389.17 s; 3 workers, 6 sessions |
| Integration | #173 / 4fdedd45ac093457285b2bc81f0ef957512b06ea | Squash by repository /merge workflow; merged 17:23:58 UTC; identical candidate and merged tree 9335f8aa20e9ddc1fb3703525637d5b450660e1f |
| Permanent DEV build | [48117802480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117802480) | Passed 17:26:57 UTC; 420 host tests, 52 variants; native 115.40 s, host 135.41 s |
| Independent DEV full qualification | [48117821608](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117821608) | Passed 17:30:14 UTC; 420 host tests, 52 variants, 307 edits, zero failures; native 310.25 s, host 327.32 s; 3 workers, 6 sessions |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/i003-independent-verification.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
