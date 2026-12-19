# Change 0015 — i002 engineering quality and verification documentation

| Field | Value |
| --- | --- |
| Status | Accepted on DEV as documentation work; approach corrected by i003 |

## Objective

Make current design and verification contracts readable and improve maintained test source without changing accepted CAD behavior.

## Previous situation and problem

Engineers had to reconstruct current requirements from historical notes and executable assertions. The proposed owner-local specification convention needed a pilot before wider application.

## Implemented changes

Create one owner-local verification specification and separate retained historical notes. Start with Bolted Flange; apply Stepdown, descriptive docstrings, test diagnostics and existing helper types. Preserve numeric expectations, geometry and execution behavior. The convention was then applied across the Basic, component and assembly groups (0016–0018).

## Verification method

Review the pilot contract and actual test expressions, historical notes and links. Qualify the exact pilot and all affected owners under existing full gates. Verify nominal YAML, source and numeric limits remain unchanged.

## Verification results

The Bolted Flange pilot passed 245 build tests and all 15 edits, with 16 face observations and 248 rays (4.66 s CAD, 25.91 s pipeline). Combined #169 delivery provided specifications for 33 owners, retained 40 historical notes byte-identically and kept all 62 expected YAML blobs unchanged. The final candidate passed 408 module tests and 52 full cases; permanent DEV and independent full passed.

## Deviations and limitations

The pilot was rolled out after technical qualification but without substantive agreement on independent product requirements. Existing assertions were reverse-documented as requirements. Twelve superseded narrow runs and one cancelled full run were avoidable, and a wrong annotation import was corrected. Passing checks does not prove that the check design is independently appropriate.

## Conclusion and acceptance

Accepted via [#169](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/169) at DEV `238bf59f8cc6bf021f28bf5eacd240ec1c4bedc6` as documentation and behavior-neutral source work. Change 0019 explicitly corrects the requirement-approval error.

## Remaining work

Agree independent design requirements before implementing or extending verification. Keep historical evidence and distinguish actual coverage from proposed limits.

## Evidence

Pilot [48053940439](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48053940439), final [48058467962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48058467962), permanent [48059617482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059617482) / [48059634223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059634223). [i002 review](../history/reviews/i002-engineering-quality.md).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0015-i002-engineering-quality.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Approved by maintainer 2026-12-08; #168. Dependent integration boundary: #165/i001 permanent MAIN and Pages, plus i001 review. Draft preparation may proceed without moving DEV during promotion. Remote #119 stays deferred until a stable release is available.

### Objective and scope

Make the current design and verification contract understandable without reconstructing historic CI notes. Apply the shared meta.cad.solidcraft Python style and engineering principles, including Stepdown, descriptive docstrings, type hints for maintained verification functions and helpful assertion diagnostics. Start with BoltedFlange; review the standard before extending it across owners. Keep model geometry, expectations, tolerances, edit sequence and execution policy unchanged. No new framework, CI schema or generic resolver. Do not remove tests solely because their purpose is not yet documented.

### Information ownership

- verify/verification.md: current design requirements and verification methods, independent derivation, applicable state, tolerance and evidence; not a diary. Existing requirements.md must be reconciled into one current contract, not maintained in parallel.
- *.expected.yml: executable nominal expectations; *.verify.py: behavioral verification. Explain nontrivial math and risks, not every line.
- docs/dhf/history/design/: retained historical model notes, with original source and links; existing qualification.md evidence must not be discarded. Numbered changes and accepted reviews document new work. Keep model-local links to relevant history.
- Product source stays in cbpf/; generic runner documentation stays in docs/verification.md.

### Ordered checkpoints and acceptance

1. Inventory current docs and Python verification ownership (27 *.verify.py, 22 verification.md, 11 qualification.md and 3 requirements.md at 5bf70a41; shared helpers additional).
2. BoltedFlange pilot: preserve historical note byte-for-byte; replace active verification.md with traceable current requirements; explain nominal volume, all eight cumulative and seven independent edits, fixture behavior, limits of reopen evidence and existing tolerances. Do not claim a manufacturing tolerance or full edited persistence check without evidence.
3. Reorder primary tests before helper, document all eight tests and the helper, use existing probe types, meaningful diagnostic messages and unchanged acceptance conditions. Verify no change in test inventory, edit values/order, analytic formula or native calls; nominal YAML values and model source unchanged.
4. Qualify pilot through existing full owner gate and relevant cheap checks. Review whether the result is concise and usable. Resolve documentation ambiguities before rolling out.
5. Inventory the remaining owners and group coherent follow-up changes, reconciling duplicate historical notes and requirements. Do not mass-rewrite before the pilot proves the convention; independently qualify executable changes at the appropriate scope.
6. Only after i001 is complete and current DEV is reconciled, integrate via /merge; verify permanent impacted gates. Final i002 report at docs/dhf/history/reviews/i002-engineering-quality.md after all accepted scope, including gaps and actual evidence.
