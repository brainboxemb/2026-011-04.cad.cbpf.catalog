# Change 0040 — Corner Bracket performance investigation

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; construction improvement, original reduced-edit proposal rejected |

## Objective

Reduce the expensive Corner Bracket verification workload without weakening independent geometry and editable-state coverage.

## Previous situation and problem

Full S128 Corner Bracket verification took 43.12 s CAD, with 35 parameter changes consuming 81.49 of 96.02 cumulative worker seconds. Grouping edits might reduce work but could hide single-input behavior. The original hole-based construction itself caused extensive recomputation.

## Implemented changes

Investigate grouped edits separately, retaining the approved geometry. Then compare a direct construction using two revolved seat cuts and two one-direction feature patterns instead of 16 individual holes. After explicit owner approval, implement the alternative on a separate acceptance branch. Preserve all 35 original edits and add six direct bolt/head-diameter edits and three edited reopens. Keep full and regression scope equal for this owner. Separate CB-05 editable parameter requirements from construction witnesses.

## Verification method

Compare the original and alternative on the same host with unchanged 35-state geometry and Fillet STEP. Check all 16 cylindrical sections, four cones, bore axes, eight corner checkpoints and command history. Verify both direct Wood LED Display consumers in full. Exercise supplementary diameter/reopen checks and the exact acceptance branch.

## Verification results

| Same-host serial comparison | Original | Alternative |
| --- | ---: | ---: |
| Cumulative model time | 75.50 s | 29.74 s |
| Paired edit-state elapsed sum | 55.55 s | 16.75 s |
| Recomputed operations | 594 | 246 |
| Cache restores | 0 | 25 |

All 70 states and two STEP comparisons passed on one Xeon 8370C runner with one worker. Cumulative model time fell 60.6%; reported recomputations fell 58.6%. Separate full consumer run passed 52 edits and 12 edited reopens across V1/V2 (48.20 s CAD, 61.55 s pipeline). Supplementary 41-edit/three-reopen diagnostic passed. Acceptance regression passed three variants, six Python tests, 41 edits and three reopens (16.80 s CAD, 30.15 s pipeline); final full and permanent gates passed.

## Deviations and limitations

Grouped-only diagnostics were closed unmerged; fewer edits cannot establish the omitted intermediate behavior. First alternative run failed the command-history gate because the linear pattern lowers to solid.pattern.rectangular; the expectation was corrected without changing geometric limits. Same-host comparison always ran original first in each pair, so ordering/cache effects remain possible; it is not a three-worker wall-time claim. Automatic hole annotations, machining feature metadata and five nominal-only inputs remain limitations. Permanent qualification selected no affected active owner under the freeze; exact candidate full evidence is the owner proof.

## Conclusion and acceptance

Accepted via [#240](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/240) at DEV `81182fb0660cab4a15ec3de39dbcc522937d5f5c`. The approved construction provides substantial measured local improvement without removing the original edits; diagnostic branches were not merged.

## Remaining work

Retain independent geometry and construction distinction. Reassess annotation or machining requirements separately if needed; do not generalize the local gain to the full catalog.

## Evidence

Original [48261375358](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261375358), control [48265920374](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48265920374), failed command witness [48269160549](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48269160549), corrected [48269457894](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48269457894), instrumented [48269776151](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48269776151), same-host [48270263317](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48270263317), consumers [48271234147](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48271234147), supplementary [48271738875](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48271738875), acceptance regression [48274724336](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48274724336), full [48274984974](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48274984974), permanent [48275379222](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48275379222) / [48275395729](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48275395729). [Step0014 follow-up](../history/reviews/step0014-corner-bracket.md#follow-up--change-0040-approved-seat-construction); issue #234.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0040-corner-bracket-performance.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

### Experiment, not acceptance

- Use current S128/i004 source 1321a7d4eb9f36b74a3676ee290fd1a2d697d653, same three workers and unchanged model and YAML contracts. First run the complete 35-state control. Then on this draft branch only, group the existing requested values into 4 Fillet, 3 Sharp and 4 Chamfer transactions.
- Check every retained state against independent volume, bounds, all 16 cylindrical sections and four cones, and clear bore axes. Keep all eight corner profile checkpoints (nominal-size, changed corner size where applicable, final envelope), nominal checks and STEP comparison. Keep stock thickness and bolt offset in separate transactions to test their distinct contributions to seat position.
- Group A: stock thickness, spacing, Y offset. Group B: bolt offset and four seat-section inputs. Group C: corner size (not Sharp). Group D: both arm lengths and width. Preserve final parameter values. Intermediate states intentionally change; grouped checks cannot prove all former single-input transition behavior.
- Record exact source, runner CPU, durations, edit and query counts. A practical experiment target is CAD time below 25 s and pipeline below 45 s, not a correctness waiver or an approved permanent performance requirement. Compare like runner classes where possible; hosted runners cannot be guaranteed identical.
- Examine failure witnesses (position, radius, depth, corner, envelope, cancellation). A green run alone does not demonstrate equivalent intermediate-state coverage. Do not merge the pilot or reduce the permanent qualification until explicit design acceptance. No new framework, CAD geometry, YAML, reference, dependency, activation or publication changes.


### Approved construction change — 2026-12-09

Maintainer approved the revolve/pattern construction at 09:46 UTC. The experiments above remain historical records; #238 is never merged. Accept on a separate branch from DEV 1321a7d4eb9f36b74a3676ee290fd1a2d697d653. This is a follow-up to step0014, not a new functional step.

- CB-05 product requirement remains the exact editable parameter table. The construction witness is now separately identified as one extrusion, two direct revolved cuts and two one-direction patterns, zero Hole/Combine/Mirror and unchanged corner modifiers. No geometry, nominal parameters, independent references or limits change. Automatic hole annotations and machining-feature metadata are not claimed equivalent; the maintainer accepts the construction choice for this model.
- Retain all original 35 edits. Include the six direct-diameter edits and three edited reopens already demonstrated in [48271738875](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48271738875). Keep full/regression scope equal for Corner Bracket rather than dropping historical intermediate checks. Five inputs remain nominal-only. No generic selector or runner changes.
- Update model description and the current Verification Specification. Run Corner Bracket regression, then full for Corner Bracket and both direct Wood LED Display consumers on the acceptance branch. Keep three-worker setting, S128 pin, process flags and publication freeze. Verify exact geometry/YAML/reference differences and relative links. Governed integration only after successful gates, then record permanent DEV status and final review.
