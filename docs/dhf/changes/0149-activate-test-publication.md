# Change 0149 — Let the repository owner publish a DEV pull request to TEST

| Field | Value |
| --- | --- |
| Status | Installed on MAIN; first live publication pending |
| Author | ChatGPT |
| Tracking | [#439 (TEST activation)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/439) |
| Decision | Bonne requested activation on 12 December 2026. Recorded in issue #439; the original request is in the project conversation. |
| Base (DEV) | `16865faf83892ad8a8b60d1e20b41d1966c5364d` |
| Dependency | [#436 (MFT promotion)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/436), completed before integration |
| Integration | [#440 (DEV)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/440), [#443 (MAIN)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/443) |

## Summary

Enable TEST publication so an engineer can review an unfinished CAD model
before merging its pull request (PR). The workflow reuses CAD files from
a successful CI run. It updates the TEST website without rebuilding the
models. Only the repository owner can request publication.

## Problem

The publication workflow already exists, but it was disabled. A successful
model build produced downloadable files but could not update the TEST website.
For example, the Star Knob is being developed one construction step at a time.
The engineer needs to inspect each step without publishing it on DEV or MAIN.

## Behaviour

| Before this change | After this change |
| --- | --- |
| CI produces a TEST artifact but cannot publish it. | The owner can publish an artifact from a successful PR run. |
| TEST contains older published model output. | TEST contains the current DEV models plus the selected PR models. |
| No user can start or rerun TEST publication. | Only the repository owner can do so from MAIN. |
| PR verification does not publish. | Unchanged; publication requires a separate manual request. |
| Pages builds the website from published files. | Unchanged; TEST publication requests Pages after a successful write. |

Each new TEST publication replaces the previous review. The workflow retains
the existing DEV models. It rejects older CI runs that would overwrite a newer
review. MAIN, DEV and EXP remain separate output scopes.

## Requirements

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

## Out of scope

No changes to CAD geometry, toolchain versions, model acceptance criteria
or the permanent build policy. No changes to EXP. No automatic publication
from a PR. No new CAD build pipeline.

## Verification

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

### Results

| Stage | Result | Evidence |
| --- | --- | --- |
| PR #440 | 534 software tests passed; read-only Pages check passed. | [CI 48961949628](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961949628), [Pages 48961949626](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961949626) |
| Permanent DEV | Ordinary and independent CAD checks passed. | [CI 48963067979](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48963067979), [independent check 48963077077](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48963077077) |
| Promotion #443 | CI and Pages passed. | [CI 48964669330](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48964669330), [Pages 48964669337](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48964669337) |
| Permanent MAIN | CI, Pages and deployment passed; 51 public model variants. | [CI 48965296057](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965296057), [Pages 48965514612](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965514612), [deployment 48965585081](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48965585081) |
| Live TEST review | Not yet executed. | Owner dispatch required. |

The full DEV checks were unnecessary for a publication-only change.
The existing CI module treats every edit to its workflow as full catalog
impact. It ran 54 CAD cases twice. The ordinary pipeline took 121.38 s;
the independent check took 257.30 s. Issue #444 and draft PR #445 address
this inefficiency separately. The existing required gates were not skipped.

The automated tests prove the checked conditions and local Git behavior.
They do not prove that the owner has successfully published a live TEST review.

## Rollout

1. Complete MFT promotion #436.
2. Integrate PR #440 with the repository's `/merge` command.
3. Run the permanent DEV checks.
4. Promote through PR #443 and verify permanent MAIN and Pages.
5. The owner selects the first TEST review from the MAIN CI workflow.
6. Verify the live TEST output and record the results.

Steps 1–4 are complete. MAIN is
`e44dfef2d9e7398a1840abab584f92ed1b49c87b`.

### First live TEST review

The Star Knob is still an unfinished model in draft PR #438.
Its initial radial profile is 22 mm, giving a 44 mm diameter.
The candidate model's `ci.yml` sets `process: true` so it can appear on TEST.
The PR is not merged into DEV or MAIN.

| Input | Value |
| --- | --- |
| Pull request | [#438](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/438) |
| Source commit | `bf511b53be7cd3342b1a90062191c01874e083ab` |
| Successful CI run | [48961996130](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961996130) |
| Attempt | 1 |
| Artifact ID | 16611362528 |

The repository owner runs the following command using their GitHub account:

```bash
gh workflow run ci.yml --ref main \
  -f mode=publish-test \
  -f review_pr=438 \
  -f review_run=48961996130 \
  -f review_attempt=1 \
  -f source_sha=bf511b53be7cd3342b1a90062191c01874e083ab
```

The artifact must still be available and the PR head must remain unchanged.
If either changes, use the new exact successful run instead.

| Live check | Expected result |
| --- | --- |
| Published model count | 52 public variants: 51 existing DEV variants and Star Knob. |
| Source and run | TEST plan records the selected commit, run, attempt and plan digest. |
| Model files | STEP, STL and SolidCraft document links point to the recorded generated commit; files exist and are nonempty. An engineer opens the SolidCraft document to confirm it loads. |
| Website | The Star Knob page displays the selected source and correct initial profile. Pages records the exact source and generated build revision. |
| No second CAD build | Publication run downloads the selected artifact and does not start a CAD build. |
| Other scopes | Compare the Git tree IDs of `main/`, `dev/` and `exp/` on the generated `build` branch immediately before and after the TEST write. All three must match. |

The generated build commit before live publication was
`4998136bffa5741c269feccd7546e508fc7156c1` when checked on 12 December.
Recheck its scope trees immediately before dispatch; do not assume the branch
has remained unchanged.

## Risks and rollback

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

## Open questions

- [ ] The repository owner starts the first live TEST review.
- [ ] Verify the model downloads, source and all three unchanged output scopes.
- [ ] Confirm a recovery procedure if an older generated TEST snapshot must
  be restored exactly, rather than replaced by a new review.
- [ ] Complete the final delivery review after live acceptance.
