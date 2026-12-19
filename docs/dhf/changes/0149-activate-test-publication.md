# Change 0149 — Let the repository owner publish a DEV pull request to TEST

| Field | Value |
| --- | --- |
| Status | Installed on MAIN; manual route superseded before live review |
| Author | ChatGPT |
| Tracking | [#439 (TEST activation)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/439) |
| Decision | Bonne requested activation on 12 December 2026. Recorded in issue #439; the original request is in the project conversation. |
| Base (DEV) | `16865faf83892ad8a8b60d1e20b41d1966c5364d` |
| Dependency | [#436 (MFT promotion)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/436), completed before integration |
| Integration | [#440 (DEV)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/440), [#443 (MAIN)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/443) |

## Objective

Allow an engineer to inspect a selected unfinished DEV model on TEST without rebuilding CAD or merging its source.

## Previous situation and problem

The existing publication workflow was disabled. Successful model builds produced artifacts but could not update the TEST site. Requiring DEV or MAIN merges for every design iteration was inappropriate.

## Implemented changes

Enable a separate owner-only manual MAIN dispatch of the existing trusted artifact publisher. It validates the exact current open DEV PR, successful run, attempt, source and artifact; stages regular files and overlays selected models on DEV in the historical rolling TEST scope. It rejects older reviews and preserves other scopes. Pages starts only after successful publication.

## Verification method

Use existing workflow and local Git tests for actor identity, PR/run/artifact validation, unsafe files, stale sources, review ordering, sibling scope preservation and Pages trigger. Verify normal permanent DEV, MAIN and Pages. The original live manual check was planned separately.

## Verification results

PR #440 passed 534 software tests and read-only Pages. Ordinary and independent DEV checks passed 54 cases each (121.38 s and 257.30 s total build pipeline). MAIN promotion, ordinary CI, Pages and deployment passed with 51 public variants. No actual manual TEST review was performed in this delivery.

## Deviations and limitations

The publication-only workflow edit triggered full catalog checks under the existing shared impact policy. This is unnecessary work, not a justification for skipping gates. The manual route was superseded by Changes 0151/0158 before the planned live manual review. Historical rolling TEST was later replaced by independent reviews.

## Conclusion and acceptance

Installed via [#440](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/440) and MAIN [#443](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/443) at `e44dfef2d9e7398a1840abab584f92ed1b49c87b`. Tests establish policy behavior, not a live manual publication. Two automatic live reviews were demonstrated later under 0158.

## Remaining work

Use the accepted successor rather than the historical manual command. The first-review design and original safeguards are retained for traceability.

## Evidence

Candidate [48961949628](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961949628), Pages [48961949626](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961949626). DEV [48963067979](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48963067979), [48963077077](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48963077077). Promotion [48964669330](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48964669330), [48964669337](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48964669337). MAIN [48965296057](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965296057), [48965514612](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965514612), [48965585081](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965585081). Issue #439.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0149-activate-test-publication.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | TEST publication must start only from a manual MAIN workflow request. |
| R2 | The original actor ID and rerun initiator must match the repository owner. |
| R3 | The selected PR must be open, belong to this repository and target DEV. |
| R4 | The artifact must match the selected successful CI run, attempt and current PR commit. |
| R5 | Publication must execute trusted MAIN code, not code from the PR. |
| R6 | The workflow must stage only regular files in a separate candidate directory. |
| R7 | TEST must contain every existing DEV public model and the selected PR models. |
| R8 | An older CI run or attempt must not replace a newer TEST review. |
| R9 | The MAIN publisher and candidate branch must still match their selected commits before publication. |
| R10 | The workflow must start Pages only after the TEST write succeeds. |
| R11 | Publication must not change the MAIN, DEV or EXP model output. |

R2 checks both identities because GitHub reruns retain the original actor.
Another user may have initiated the rerun.

For R8, the publisher orders reviews by CI run number and attempt. It also
checks the run ID. Repeating the same attempt is a no-op only if its source
and build plan match the recorded review.

### Out of scope

No changes to CAD geometry, toolchain versions, model acceptance criteria
or the permanent build policy. No changes to EXP. No automatic publication
from a PR. No new CAD build pipeline.

### Verification

The following checks use existing unit tests and local Git repositories.
They do not require a second CAD build.

| Check | Covers | Method and expected result |
| --- | --- | --- |
| Manual request and owner | R1, R2 | Inspect the exact workflow condition in `test_test_publication_is_separate_from_pr_execution`. Only a manual MAIN request from the owner can start the job. |
| PR and artifact identity | R3, R4 | `test_review_request_matches_exact_open_pr_run_and_artifact` supplies valid and invalid API responses. The valid request resolves one artifact; closed or foreign PRs, wrong commits, failed runs and wrong attempts raise an error. |
| Trusted code and separate files | R5, R6 | `test_stage_review_requires_committed_selection_and_exact_plan` uses a local Git fixture with a model that raises if executed. Staging succeeds without executing the model; altered plans, links and missing files are rejected. `test_rolling_publication_cli_imports_only_stable_publisher` checks the publisher import. |
| DEV inventory | R7 | `test_rolling_test_scope_overlays_candidate_on_dev_baseline` compares the published model set with the expected baseline and candidate models. |
| Review order | R8 | `test_review_requires_identity_and_never_replaces_newer_different_source` and `test_older_review_loses_concurrent_push_and_cannot_replace_on_retry` reject stale reviews. |
| Source refs | R9 | `test_rolling_publication_requires_separate_fresh_stable_checkout` and `test_stale_source_never_writes_generated_branch` require the expected source refs and reject stale publication. |
| Pages trigger | R10 | `test_stable_pages_dispatch_follows_successful_test_publication` checks the success condition and Pages command. |
| Output isolation | R11 | `test_scope_replacement_preserves_every_sibling` and the rolling publication fixture compare the other generated scopes. |

Test sources are in `modules/ci/tests/test_workflow.py`,
`modules/ci/tests/test_workflows.py` and `modules/build/tests/test_publish.py`
at the implementation commit of PR #440.

### Rollout

1. Complete MFT promotion #436.
2. Integrate PR #440 with the repository's `/merge` command.
3. Run the permanent DEV checks.
4. Promote through PR #443 and verify permanent MAIN and Pages.
5. The owner selects the first TEST review from the MAIN CI workflow.
6. Verify the live TEST output and record the results.

### Risks and rollback

| Risk | Control and recovery |
| --- | --- |
| Unauthorized request | Owner-only condition. A refused request must not change TEST. |
| Candidate code runs with write permissions | Separate MAIN checkout; execute only the trusted publisher. Reject unsafe candidate files. |
| Stale or wrong artifact | Check the open PR, successful run, attempt and source refs. Request publication of a new successful candidate if needed. |
| Older review overwrites newer output | Compare run number and attempt on every publication retry. |
| Publication changes another scope | Compare Git tree IDs and stop further TEST requests if they differ. Investigate before restoring any output. |
| A bad TEST review becomes visible | Stop requesting publication. Publish a new approved candidate with the desired model content. |

To disable TEST publication, revert the activation through the normal DEV
and MAIN merge process. Existing published TEST content remains until a new
approved review replaces it. There is no verified automated procedure for
restoring an older generated TEST snapshot. Do not force-push the build branch.
