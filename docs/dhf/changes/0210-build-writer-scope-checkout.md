# Change 0210 — Fetch only the scopes required by the ordinary CAD writer

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN for selective object retrieval; no established elapsed-time improvement |
| Author | ChatGPT, at maintainer request |
| Decision | Trial selective checkout within the existing publisher |
| Issue | [#554](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/554) |
| Base revision | `068f2b65bcbb18168dd81438a610316996445eb4` |
| Dependencies | Changes 0205, 0208, 0209 |

## Objective

Reduce CAD output retrieved by each environment's build publisher while preserving independent environment trees.

## Previous situation and problem

The depth-one publisher still materialized the entire generated tree. DEV fetch took 7.42 s; MAIN's 0.25 s fetch may have benefited from prior objects. Each writer needs only its own output, except the historical rolling TEST path needs DEV and TEST.

## Implemented changes

The existing publisher uses a dedicated local remote alias with blob:none at depth one and a sparse linked worktree. Only required scopes are materialized. Origin settings, historical MAIN proof, normal pushes, retries and unsupported-filter fallback remain intact. The alias must use the same URL as origin.

## Verification method

Use fresh Git repositories with unique retired and sibling blobs. Compare complete and sparse retrieval; check missing objects, exact parent, sibling trees, origin settings, conflicting aliases, unsupported filters and competing pushes. Measure combined fetch and checkout and complete publication time. Run normal permanent gates.

## Verification results

| Live writer stage | DEV before | DEV after | MAIN before | MAIN after |
| --- | ---: | ---: | ---: | ---: |
| Fetch | 7.42 s | 0.26 s | 0.25 s | 0.31 s |
| Checkout | 1.12 s | 9.11 s | 1.50 s | 0.87 s |
| Combined retrieval | 8.54 s | 9.37 s | 1.75 s | 1.18 s |
| Complete command | 17.65 s | 17.39 s | 13.28 s | 14.66 s |

Controlled local median fetch plus checkout: 3.072 s full versus 0.631 s sparse; 23,078,435 versus 8,396,255 local object bytes.

## Deviations and limitations

Lazy retrieval moved work from fetch to checkout. Production samples show no consistent elapsed-time gain. The previous tip contained 300.72 MB unique logical data and DEV required 169.00 MB; logical data is not transferred bytes. The current independent TEST route does not use this writer.

## Conclusion and acceptance

Accepted on DEV and MAIN via #555 and #556 for selective retrieval and scope isolation, not faster production publication. DEV command was 1.5% shorter; MAIN was 10.4% longer.

## Remaining work

Reassess scoped checkout complexity during the architecture audit. Retain scope integrity, but compare equivalent cold and warm production retrieval before adding optimization.

## Evidence

Candidate #555: [50242236193](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242236193) / [50242236167](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242236167) (347 build tests and Pages passed). DEV ordinary [50242431319](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242431319) (153.03/169.99 s), independent [50242487602](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50242487602) (469.11/486.04 s). MAIN #556: promotion [50247645804](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50247645804), permanent [50248227204](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50248227204) (187.41/199.87 s). MAIN Pages [50248945215](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50248945215) / [50249061107](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50249061107) / [50249137630](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50249137630).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0210-build-writer-scope-checkout.md) preserves the complete historical evidence and chronology. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | With a filter-enabled remote and a fresh writer, no unrelated scope blob or retired historical blob is retrieved. |
| R2 | A successful write must preserve every sibling tree ID and create a direct child of the current remote build tip. |
| R3 | Full and incremental writes, rolling TEST baseline and previous review reads, and first publication must retain existing behavior. |
| R4 | Source checkout, source refs, ordinary origin fetch configuration and historical MAIN proof must remain unaffected. |
| R5 | Failed fetch, invalid alias, stale input, and staged-diff errors must fail without writing. Competing writes must retry from the latest tip. |
| R6 | An unsupported Git filter must be logged and publication must remain correct. |
| R7 | Record requested scope, fetch, checkout and push durations and compare real production samples without attributing runner differences to this change. |


### Out of scope

No new publisher, generated branch, workflow, CAD source, pin, verification limit, history rewrite, or change to the separate MAIN reuse proof. No integration into the historical EXP branch.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R2 | Real filter-enabled bare Git remote; unique retired and sibling blobs; inspect with no lazy fetch | Missing blobs remain absent after push; parent and all sibling tree IDs match |
| R2, R3 | Existing real publication tests including incremental update, full MAIN, EXP and rolling TEST | Exact output and completion archive; no sibling change |
| R4 | Real origin source fetch after filtered publication and inspect source HEAD, file and remote settings | Source untouched; origin fetch obtains new blob normally; existing MAIN proof tests pass |
| R5 | Existing failure and competing-push tests; alias collision test | No unsafe write; rejected stale push retries and preserves competing write |
| R6 | Real local remote with filtering disabled | Warning recorded; exact result and sibling trees unchanged |
| R7 | DEV ordinary publication and subsequent MAIN gate | Actual stage timings and scope identity; no loss of acceptance evidence |

Local feasibility: three fresh Git 2.47.3 file:// clones per mode, 22 independent 1 MiB blobs. Median full shallow fetch and checkout 2.948 s / 23,078,408 local object bytes; sparse DEV 0.625 s / 8,396,227 bytes. Two competing writers, replacement, deletion, normal push, and unsupported-filter fallback passed. A separate alias fixture preserved ordinary origin fetch behavior, retained 14 missing sibling blobs, and materialized DEV plus TEST correctly. Synthetic observations are not production benchmarks.


### Risks and rollback

Sparse checkout must never cause unselected tracked files to be staged as deletions. Compare sibling tree IDs in real Git tests. Keep the dedicated alias restricted to the same origin; refuse a conflicting alias. The alias remains available for lazy retrieval while the checkout exists. Restore the accepted 0209 fetch and checkout through normal source integration if the candidate is unsafe or does not justify its complexity.
