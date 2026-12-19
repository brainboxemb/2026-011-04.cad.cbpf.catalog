# Change 0016 — i002 Basic model verification contracts

| Field | Value |
| --- | --- |
| Status | Accepted on DEV as part of i002; independent requirements approach superseded |

## Objective

Consolidate Basic-model verification contracts using the Bolted Flange documentation pilot.

## Previous situation and problem

Current nominal and edited requirements were spread between active specifications and historical migration/qualification notes.

## Implemented changes

Describe the current checks and independent sources in owner-local verification.md, separate historical notes and preserve reference blobs, expected YAML, geometry and executable conditions. Behavior-neutral test readability changes use existing helper types.

## Verification method

Inspect actual YAML, Python and archived notes; compare source and assertion equivalence, check links and run existing full owner and combined catalog gates.

## Verification results

Combined #169 candidate passed 408 module tests and 52/52 full cases with 306 edits. Permanent DEV ordinary and independent full passed all 52 cases; full verification took 275.64 s CAD and 292.79 s pipeline. The evidence is for the combined i002 delivery, not a separately measured Basic batch.

## Deviations and limitations

The pilot convention was expanded without independent requirement approval. Existing coverage was documented, not newly proved sufficient. No new product requirements, tolerances or parameter ranges were authorized.

## Conclusion and acceptance

Accepted with i002 via [#169](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/169) at DEV `238bf59f8cc6bf021f28bf5eacd240ec1c4bedc6`. The current documents and historical notes are separated; the verification approach was corrected by 0019.

## Remaining work

Use the independently specified model approach in later approved model-level changes.

## Evidence

Final [48058467962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48058467962), permanent [48059617482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059617482) / [48059634223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059634223). [i002 review](../history/reviews/i002-engineering-quality.md).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0016-i002-basic-verification.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Refs #168, Change 0015. Pilot full run 48053940439 passed 245 build unit tests and the actual Bolted Flange (15 edits, 16 face observations, 248 rays); native 4.66 s, host 25.91 s. Continue approved i002 scope with the Basic model owners.

### Scope and acceptance

Consolidate active verification.md for Basic owners; separate historical migration/qualification notes without discarding evidence. Describe actual nominal and edited requirements, independent source/formula, current tolerance and limitations. Preserve existing reference blobs, expected YAML, public geometry and all executable test conditions. Existing requirements and historical notes may differ from current code; distinguish historical evidence from current verification, do not claim new coverage. Retain historical file paths as pointers where appropriate. Apply Stepdown, descriptive test documentation, existing probe types and diagnostic messages when behavior-neutral. Do not invent new generic test mechanisms or requirements.

Ordered work: inspect current executable contracts and retained notes; author current contracts and archive original historical blobs; review test inventory and executable expressions; run existing full owner qualification; record evidence and remaining gaps. Later owner groups remain separately identified changes within i002. Integration only after i001 report and exact current DEV reconciliation. No gate/CI architecture changes.
