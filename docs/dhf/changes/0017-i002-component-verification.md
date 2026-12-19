# Change 0017 — i002 component verification contracts

| Field | Value |
| --- | --- |
| Status | Accepted on DEV as part of i002; independent requirements approach superseded |

## Objective

Give each component owner a current verification contract with traceable existing design and reference evidence.

## Previous situation and problem

Component variants and fixed products had multiple notes and potentially differing current and historical assertions. Corner Bracket requirements already had independent IDs and numeric proof that needed preservation.

## Implemented changes

Consolidate one owner-root specification per component, preserve requirement IDs and existing nominal/edited coverage, separate rejected proposals and archived notes, and apply behavior-neutral source readability rules. Preserve existing helper ownership and consumer checks.

## Verification method

Compare actual source, YAML, references and assertions; review model and downstream consumer scope. Run the existing full combined delivery and permanent qualification.

## Verification results

Combined i002 full candidate and permanent gates passed all 52 active cases. Across the delivery, 27 model-owned behavioral entrypoints and four shared helpers received readability updates; all 62 expected YAML blobs and non-verification model files were unchanged. Component-only timings were not separately recorded in the original change.

## Deviations and limitations

Technical success did not independently validate the requirements for every component. No continuous parameter range or new verification coverage was established by documenting existing assertions.

## Conclusion and acceptance

Accepted with [#169](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/169) at DEV `238bf59f8cc6bf021f28bf5eacd240ec1c4bedc6`. The documentation organization is accepted; later independent design reviews are separate.

## Remaining work

Keep Corner Bracket requirement identity and reference evidence independent; use the corrected approach in 0019 for subsequent approved changes.

## Evidence

Final [48058467962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48058467962), permanent [48059617482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059617482) / [48059634223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059634223). [i002 review](../history/reviews/i002-engineering-quality.md).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0017-i002-component-verification.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Refs #168, Changes 0015–0016. Apply the accepted Bolted Flange pilot convention to the actual component owners, including multi-variant and fixed products. Read current YAML, Python and retained independent reference/requirements before editing. Existing requirements (notably CornerBracket) retain their IDs and numeric proof; rejected proposals move out of the current contract. Record nominal versus edited coverage and limitations, rather than inventing new requirements or claiming full continuous parameter ranges.

Archive historical notes byte-for-byte, retain compatibility links where needed, and keep one authoritative verification.md per owner. Use existing Python helper ownership and Stepdown/type/docstring conventions, without changing geometry, reference, tolerance, native edit scope or adding a framework. Verify source-equivalence of documentation/style edits and qualify all affected active models with the existing full gate, including consumers where applicable. Record actual acceptance only after observed evidence.
