# Change 0014 — i001 catalog stabilization and development governance

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN |

## Objective

Stabilize the catalog on MAIN and establish traceable change control without introducing new CI milestone mechanisms.

## Previous situation and problem

Development, rejected diagnostics and stable delivery needed clearer separation. Thirteen existing unnumbered change records needed stable references. Catalog delivery steps are independent of upstream CBPF pins.

## Implemented changes

Adopt numbered changes, a single live plan, development policy and post-acceptance reviews. Assign 0001–0013 in alphabetical inventory order, preserving original content and compatibility links. Reconcile accepted DEV, close rejected diagnostics and park unrelated work. Promote the stabilized revision through normal policy.

## Verification method

Check original file bytes, unique numbers and links, exact candidate and merged trees, all module and catalog checks, permanent MAIN and website deployment.

## Verification results

Full #166 candidate passed 52 cases (381.76 s CAD build and verification, 399.44 s pipeline). Full promotion passed 52 cases and 408 software tests (370.31 s CAD, 388.25 s pipeline). Permanent MAIN baseline passed (107.86 s CAD, 128.75 s pipeline) and Pages deployed 49 public variants, excluding three internal cases.

## Deviations and limitations

An initial multiline merge comment was ignored; the standalone merge command resolved it. Premature status reports and repeated CI checks interrupted the requested work. Neither the 90 s baseline nor the 240 s full goal was met. Active labor and controlled performance effects were not measured.

## Conclusion and acceptance

Accepted via [#166](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/166) at DEV `5bf70a41f0212b3f150732ca377e9be79fe97250` and [#167](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/167) at MAIN `1406306940079163fd1e4afed89d9a1b7fa65be8`. Governance and stable delivery were established, not independent design acceptance for the entire catalog.

## Remaining work

Continue independent verification under i002/i003. Keep retrospective IDs distinct from milestones and compare equivalent profiles before claiming a speedup.

## Evidence

Candidate [48051021931](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48051021931), permanent DEV [48052211190](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48052211190) / [48052227323](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48052227323), promotion [48052395079](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48052395079), permanent MAIN [48053879993](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48053879993), Pages [48054355379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48054355379) / deployment [48054525117](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48054525117). [i001 review](../history/reviews/i001-stabilization.md).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0014-i001-development-governance.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Maintainer approved 2026-12-08; refs #165 and #10.

### Objective and scope

Freeze new feature and performance work, stabilize accepted DEV and promote to MAIN.
Align the catalog documentation and working discipline with CBPF's DHF layout.
Assign retrospective unique numbers 0001–0013 to the 13 existing unnumbered change records (deterministic alphabetical inventory, not a claim of historical chronology).
Retain original text and old URLs as compatibility links. Use 0014 onward prospectively.
Use independent catalog stepNNNN and infrastructure iNNN identifiers; upstream CBPF step pins retain their existing meaning. Do not introduce a step tag, step.txt or new CI gate for documentation or infrastructure work.
No change to geometry, public variant IDs, toolchain pins, verification tolerances, CI execution architecture or publication rules.

### Ordered acceptance checkpoints

1. Reconcile #163: full candidate run 48047752923 passed; actual squash aa06d796 verified. Verify permanent regression on its exact source.
2. Dispose of #124/#164/#148 diagnostics without merging; record evidence and decisions. Park unrelated #69/#128/#129/#134/#136 with explicit owner and restart condition.
3. Establish numbered canonical change records, a single live plan under docs/notes, development policy under docs/dhf/architecture and retrospective convention under docs/dhf/history/reviews; update AGENTS.md. Keep existing inbound links functional. Verify all 13 originals are retained byte-for-byte, all numbers unique, and no software or qualification input changes except branch-local request if required.
4. Qualify exact current head and merge via /merge; verify permanent DEV baseline and full catalog evidence (52 cases at current pin) before stable promotion. Reuse only according to existing promotion receipt rules.
5. Promote DEV to MAIN via /merge after full exact promotion CI; verify permanent MAIN and Pages. No experimental changes included. 
6. Write final i001 retrospective as separate Markdown-only follow-up after permanent acceptance. Record exact revisions, runs, scope, failures, elapsed and CI time if observed, unknown active time and unresolved work. No new step or snapshot for the report.
