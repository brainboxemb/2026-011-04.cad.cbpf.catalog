# Change 0223 — Audit CI and publication ownership before simplification

| Field | Value |
| --- | --- |
| Status | Audit accepted on MAIN, 19 December 2026; implementation remains separate |
| Author | ChatGPT, at maintainer request |
| Decision | Inspect the existing architecture before changing it |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| DEV inspected | `c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1` |
| MAIN inspected | `b450e65022df2a7d46c8e7949464f93fda2f5f6d` |
| EXP inspected | `60e61fac8a784d445c0e6032c5b07afd35cfddb2` |

## Summary

The existing catalog uses one CAD pipeline and separate publication scopes. Some earlier publication implementations still remain beside their replacements. Module-wide impact rules also select unrelated CAD work when only presentation or workflow code changes. Remove proven obsolete paths first, then improve responsibility and impact boundaries without weakening verification.

## Objective and scope

This is the read-only architecture review in the agreed delivery order: historical documentation, MFT, Guide Rail Square, architecture review, simplification, then performance measurement. At the original audit revision, the two prototype PRs were ready for review. The MFT and Guide Rail Square have since been integrated and verified; physical acceptance remains a separate decision. This record makes no change to their geometry, preview availability, or activation.

Review the current workflow entrypoints, module ownership, input selection and publication handoffs. Record evidence of redundancy before proposing removal. Do not change implementation, dependency pins, verification limits, release granularity or worker scheduling in this audit. Preserve the existing work on independent part releases (#581).

## 1. Current architecture

DEV and MAIN have ten identical workflow files by Git blob identity and six discoverable Python module directories. EXP has five workflows and five modules; its isolated implementation is not part of this cleanup.

| Workflow | Actual responsibility | Disposition |
| --- | --- | --- |
| ci.yml | Exact PR check, ordinary build, independent DEV verification, TEST rendering | Keep the three execution contracts distinct; review common setup and selection |
| merge-policy.yml | Maintainer authorization, source integration and exact dispatch | Retain |
| branch-cleanup.yml | Temporary branch cleanup | Retain |
| pages.yml | Read-only PR preview and permanent branch renderer | Compare PR preview with independent candidate |
| pages-independent-candidate.yml | Render a read-only DEV candidate package | Compare with Pages PR preview |
| pages-publish.yml | Trusted MAIN static publication and review reconciliation | Retain authorization and sibling-scope protection |
| test-publication.yml | Read-only PR lifecycle notification; no candidate checkout | Retain the trigger; distinguish it from the old Python module |
| release-preview.yml | Read-only release preflight package | Retain |
| release-model.yml | Confirmed release, preflight, publication, distribution | Retain trust boundaries |
| release-distribution.yml | Retry distribution of an existing immutable release | Retain until release workstream decides otherwise |

| Module | Responsibility |
| --- | --- |
| CI | Selection, orchestration, historical evidence and release orchestration |
| Build | Model configuration and inventory, CAD execution, checks, exports, build publication |
| Pages | Render static output, authorize and publish static packages |
| Test publication | Earlier rolling TEST policy; current lifecycle workflow is notification-only |
| Merge policy | Source integration and dispatch |
| Branch cleanup | Eligible ref cleanup |

The expected direction remains CI → Build, and Pages consumes CAD outputs without running CAD. [modules/ci/src/cad_model_ci/items.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/items.py) delegates model discovery to Build's validated inventory. No second CI model registry was found in that path. Do not replace the shared inventory or create a new orchestration framework.

## 2. Concrete findings

### A1 — Earlier rolling TEST implementation remains discoverable

The current TEST path is `ci.yml:verify → pages-review → pages-publish.yml`. It uploads `cad-review-output-pr-N-RUN-ATTEMPT` and a static Pages package. The lifecycle workflow only signals changes to active reviews.

The earlier `modules/test-publication` package still contains `completed_run`, `review_request`, and `stage_review_candidate`. It expects the superseded `cad-test-output-pr-*` artifact and old upload step. Its own ci.yml makes the module discoverable, and CI's watch list includes its configuration. The CI manual explicitly labels it retained earlier policy. The current workflow entrypoints do not call this Python package. This is a removal candidate, not an instruction to delete the still-required lifecycle workflow.

The subtree contains 7 files and 31,145 bytes including tests and packaging. This measures code inventory, not runtime savings. The full qualification in [50465242820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50465242820) explicitly selected this module along with five others.

Evidence: [.github/workflows/test-publication.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/.github/workflows/test-publication.yml); [.github/workflows/ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/.github/workflows/ci.yml); [.github/workflows/pages-publish.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/.github/workflows/pages-publish.yml); [modules/test-publication/src/cad_model_test_publication/policy.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/test-publication/src/cad_model_test_publication/policy.py); [modules/test-publication/ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/test-publication/ci.yml); [docs/ci.md](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/docs/ci.md).

Disposition: confirm all live imports, external supported CLI references and unique refusal tests before removing the obsolete Python package and its watch entries. Preserve the live lifecycle trigger, static package authorization, fallback behavior and review retirement. Transfer only unique requirements, not tests of a deleted implementation.

### A2 — Earlier whole-site writer remains in Pages

`cad_model_pages.publish` describes publishing one complete generated site. The accepted independent publication uses `scope_publish → scope_git`, with a package for one authorized scope. The current MAIN/DEV workflows do not invoke the earlier writer; the live workflow contract tests explicitly forbid that invocation. Its old publisher still has its own tests in `test_publish.py`.

The old writer and that test file contain 22,491 bytes combined. This is potential deletion scope, not a measured improvement. The `assemble` module is not wholly obsolete: Pages PR verification still invokes it with one scope, and `scope_render` imports its Git helper. Do not delete the complete module without resolving those consumers.

Evidence: [modules/pages/src/cad_model_pages/publish.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/src/cad_model_pages/publish.py); [modules/pages/tests/test_publish.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/tests/test_publish.py); [modules/pages/tests/test_site_contract.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/tests/test_site_contract.py); [modules/pages/src/cad_model_pages/scope_publish.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/src/cad_model_pages/scope_publish.py); [modules/pages/src/cad_model_pages/assemble.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/src/cad_model_pages/assemble.py); [.github/workflows/pages.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/.github/workflows/pages.yml).

Disposition: verify all supported local callers and unique safeguards. Remove the superseded whole-site write path and unused modes only after equivalent scope-writer refusal coverage is established. Do not combine independent scope writes into a single whole-site publisher.

### A3 — Two read-only Pages PR rendering paths overlap

Both `pages.yml` and `pages-independent-candidate.yml` trigger on DEV PR changes under `modules/pages/**`. Both check out the PR source and durable DEV CAD scope, prepare Python and Hugo, and render output. The former calls `assemble --scope dev`, with separate release and license tests. The latter calls `scope_render` and retains a static candidate package.

This overlap occurred in the same historical candidate revision `8633f95f216960c6d8e76746571e9ee92891e367`: [50114432997](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50114432997) and [50114432854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50114432854) both passed. These are not identical assertions. Retain the release/license checks, TEST deferral, MAIN preview and independent package validation when consolidating.

Evidence: [.github/workflows/pages.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/.github/workflows/pages.yml); [.github/workflows/pages-independent-candidate.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/.github/workflows/pages-independent-candidate.yml); [modules/pages/src/cad_model_pages/scope_render.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/src/cad_model_pages/scope_render.py).

Disposition: establish a single read-only rendering entrypoint for equivalent PR preview work, using the existing independent renderer rather than a new wrapper architecture. Compare behavior and exact scope identity before removing a route. Do not remove the trusted writer or the distinct permanent render.

### A4 — Impact follows module directory, not actual responsibility

Each module automatically watches its whole directory. Build declares `impact: models`; CI declares `impact: full`. CI's additional watch list includes the shared Build configuration, the CI workflow and earlier TEST module configuration. The current `changed_selection` returns the full inventory for any matched full-impact module. A models-impact module selects every active owner. The rule cannot distinguish a snapshot capture adapter from a geometry or verification change.

Observed example: Change 0222 added named configuration snapshot capture. Ordinary DEV ran all 82 baseline cases: 171.74 s CAD, 187.25 s pipeline. Independent DEV ran all 82 full cases: 399.61 s CAD, 413.00 s pipeline; 492 s total workflow. Logs explicitly select 34 owners and six software modules. The entire catalog is selected by current policy, not by an observed geometry dependency for each model.

By contrast, the historical documentation completion at current DEV selected no CAD or software modules on both ordinary and independent jobs ([50490426088](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50490426088), [50490448248](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50490448248)). Thus the selection mechanism already supports zero affected work; the problem is the granularity of the ownership and impact contracts, not the absence of a selector.

Evidence: [modules/build/ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/build/ci.yml); [modules/ci/ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/ci.yml); [modules/ci/src/cad_model_ci/items.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/items.py); [modules/ci/src/cad_model_ci/selection.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/selection.py); [modules/ci/src/cad_model_ci/__main__.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/__main__.py); [Change 0222](0222-configuration-snapshots.md); [50465230049](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50465230049), [50465242820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50465242820).

Disposition: first remove superseded routes, then review existing module responsibilities and classify their real input/output dependencies. Do not replace `impact: models` with `impact: self` wholesale. Do not add a per-change whitelist merely to bypass CAD. Shared geometry, verification, toolchain and uncertain impact must remain conservative.

### A5 — Migration compatibility path still exists

`pages_dispatch_ref` checks whether MAIN has the accepted publisher workflow and otherwise returns the former centralized MAIN route. All current MAIN/DEV workflow blob identities agree and MAIN contains the publisher. `pages_dispatch_refs` also dispatches all permanent renderers when the MAIN publisher workflow changes, for the original bootstrap behavior. EXP uses a separately maintained workflow set.

Evidence: [modules/ci/src/cad_model_ci/workflow.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/workflow.py); [.github/workflows/pages-publish.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/.github/workflows/pages-publish.yml); [i006 review](../history/reviews/i006-workflow-architecture.md).

Disposition: the old fallback is a candidate for retirement after verifying the supported branch and recovery contracts. The all-lane bootstrap rule needs separate evaluation, not automatic deletion. Never merge EXP into DEV or MAIN.

### A6 — Report-only work-branch selection falls back to full inventory

The work-branch selector loads the root build request for the current branch. If that request does not match the branch, it returns the full inventory. It does not first classify an exact report-only PR delta. Permanent DEV selection is a separate path and already supports empty impact.

Observed in [#621 candidate CI](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50527381736): five root Markdown paths, 791 software tests, 84 baseline CAD cases, 144.49 s CAD build and verification, 161.84 s total build pipeline. This is actual candidate work, not the presentation-only message emitted inside a unit-test fixture. The permanent DEV checks passed separately. The same issue was previously observed in #610. Track the correction in #259.

Use the existing regular-file ancestry comparison and selection rules; do not extend the promotion proof exemption to arbitrary root Markdown or reuse a TEST result to authorize a merge. Prove the exact base and candidate source, the changed paths and modes, and absence of watched inputs. If history or classification is uncertain, retain full selection. A mixed report and code/model change, executable or symlink change, toolchain change, and a branch with an explicit request must retain their current applicable checks.

Evidence: [work-branch selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/d3d992f93f2fd101c9ad546c3300b5feda89a26d/modules/ci/src/cad_model_ci/__main__.py), [input comparison](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/d3d992f93f2fd101c9ad546c3300b5feda89a26d/modules/build/src/cad_model_build/input_changes.py), [permanent impact selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/d3d992f93f2fd101c9ad546c3300b5feda89a26d/modules/ci/src/cad_model_ci/selection.py).

## 3. Boundaries that must not be collapsed

Ordinary DEV creates publishable CAD output; independent DEV verification maintains its own qualified ancestor chain and retains immutable proof without publishing. Their overlapping CAD operations are not sufficient evidence that the two jobs are redundant. PR verification, MAIN promotion, stable reuse, release confirmation, generated output and trusted website writes likewise serve distinct purposes. Separate read-only candidate rendering from the writer that can modify gh-pages.

The existing selection and reuse paths share the regular-file ancestry comparison and the model presentation classifier. `review_reuse` checks exact same-review identity and a successful prior artifact; promotion has a stricter complete-evidence contract. Do not merge these policies simply because they compare Git paths, or invent a second cache. Retain the accepted failure, stale-preview and provenance behavior.

Evidence: [modules/build/src/cad_model_build/input_changes.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/build/src/cad_model_build/input_changes.py); [modules/ci/src/cad_model_ci/review_reuse.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/review_reuse.py); [modules/ci/src/cad_model_ci/promotion_inputs.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/promotion_inputs.py); [modules/ci/src/cad_model_ci/history.py](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/ci/src/cad_model_ci/history.py).

## 4. Requirements for the following simplification package

| ID | Requirement | Verification |
| --- | --- | --- |
| R1 | Every retained workflow and module has an identified live caller and distinct responsibility. | Exact source reference inventory and workflow/job table, including local supported entrypoints; classify removed routes and retained exceptions. |
| R2 | Remove proven superseded code, not just hide or wrap it. | Compare source/test file and line counts; absence of obsolete invocations and passing equivalent unique behavior/refusal tests. |
| R3 | Keep one model inventory and the existing conservative verification fallback. | Test direct model, downstream dependency, verification-only, presentation-only, shared CAD, unknown and toolchain changes against expected owner/profile sets. |
| R4 | Retain exact identity, independent qualification, MAIN promotion and TEST publication gates. | Successful and failed TEST, current/stale source, sibling isolation, ordinary/independent DEV and MAIN promotion evidence. |
| R5 | Measure only after the simplification is accepted. | Equivalent before/after request, profile, target inventory, runner conditions, CAD/pipeline/job boundaries and results; report unproved savings separately. |

Out of scope: model edits, parameter or tolerance changes, changing release granularity, moving to another architecture, altering the CBPF pin, or changing worker count to obtain a better measurement.

## 5. Proposed rollout

1. Finish source-reference and test-purpose inventory for A1/A2/A5. Confirm the old local entrypoints have no remaining supported consumer.
2. Remove confirmed obsolete paths and update current architecture/manual together. Preserve unique safeguards in the existing active module tests.
3. Consolidate overlapping read-only PR rendering only where both old contracts can be demonstrated by one existing renderer.
4. Redesign impact ownership based on the actual retained architecture. Demonstrate the selection matrix before altering full-catalog triggers.
5. Apply normal candidate and permanent acceptance. Measure equivalent performance after the accepted simplification.

Rollback: use the normal source integration policy. Stop if publication identity, current preview, independent proof or existing refusal behavior changes. Do not compensate by relaxing model tolerances or skipping verification.

## 6. Audit conclusion and implementation boundaries

The initial source findings were rechecked against the current DEV workflow and module entrypoints at `d3d992f93f2fd101c9ad546c3300b5feda89a26d`. All ten tracked workflow files were inspected, together with the relevant current publication and selection modules, their configuration and focused tests. No active workflow invokes the old TEST Python package or whole-site Pages writer. The live TEST lifecycle workflow remains necessary. The current CI module still watches the old TEST package configuration; removal therefore requires updating selection tests and ownership, not just deleting files.

| Finding | Audit disposition | Required before implementation acceptance |
| --- | --- | --- |
| A1 | Retire the earlier TEST Python policy, not the notifier | Move the three live lifecycle tests; update CI/Pages watch ownership and negative selection tests; compare exact attempt/artifact, authorization and preview-plan refusals. |
| A2 | Retire the whole-site writer after equivalent safeguards are proved | The active writer stages into a clean temporary checkout and protects sibling scopes. The scope renderer rejects a dirty generated plan. A direct dirty renderer working-tree refusal is not established by the current renderer tests; retain or add that safeguard before deletion. |
| A3 | Consolidate equivalent read-only rendering | Preserve release/license tests, exact candidate scope and artifact, TEST deferral and MAIN preview; prove these on the single retained route. |
| A4 | Improve impact ownership after removing obsolete routes | Keep shared model inventory, downstream expansion, independent full verification and conservative unknown-input selection. |
| A5 | Retire only the pre-cutover route when recovery policy permits | Current MAIN has the publisher. Keep valid permanent-scope checks and separately decide the all-lane bootstrap behavior. |
| A6 | Correct report-only PR selection in #259 | Prove report-only positive case and mixed, unsafe, missing-history and explicit-request negative cases on the actual PR path. Do not remove permanent acceptance gates. |

The old missing-sibling test protects the entire-site contract; the replacement contract instead explicitly preserves siblings and checks the exact staged index. The old dirty-renderer safeguard concerns the rendering input, not a downloaded package; exact commit identity alone is not proof of clean source bytes. Current scope authorization and package tests cover the changed producer/artifact boundary. Existing selection tests still assert ownership by the old TEST module, and workflow tests still exercise the pre-cutover dispatch fallback. These are concrete prerequisites, not authorization to delete them.

The audit is complete as a decision record for the next bounded implementation. It does not claim exhaustive third-party CLI caller discovery, assertion-by-assertion equivalence or measured performance improvement. The broad connector search did not return reliable code matches; direct reads established the workflow and relevant module paths only. Confirm remaining local/external callers and the identified safeguards in the implementation changes. No production source, test, generated artifact, dependency pin or verification limit was changed.

## 7. Supporting test-purpose comparison

The earlier TEST package's two test files have different purposes. Three tests in `test_policy.py` exercise the old completed-run resolver, old artifact and staging path. Current `scope_auth` tests cover exact run, current authorized review, artifact origin, producer job and absent or ambiguous package. Current `scope_review` calls the Build-owned `require_test_review` / `require_reused_review` functions. These are the active contracts against which the old assertions must be compared.

The three tests in `modules/test-publication/tests/test_workflow.py` are **not obsolete**. They verify the current notification-only lifecycle workflow, exact event types, absence of credentials and candidate execution, and the trusted MAIN reconciliation route. Move these intact to the existing Pages workflow contract tests if removing the earlier Python package. Preserve their behavior; the module's retirement must not delete live safeguards.

The earlier whole-site publisher has 12 tests. The active scope tests cover package identity and payload, reserved paths, wrong or moved source, stale run, same-scope generated advance, competing writes, sibling scope preservation and trusted authorization. This supports reviewing the old tests for retirement, but test names alone do not prove equivalence. Specifically compare the dirty input checkout, missing tracked scope and generated/stable ref changes against the new scope contracts before removal. Scope publication checks freshness again after staging and requires a regular existing .nojekyll file. Do not copy assertions about replacing the entire site into a scope-specific writer.

Evidence: [current lifecycle tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/test-publication/tests/test_workflow.py), [old writer tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/tests/test_publish.py), [scope authorization tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/tests/test_scope_auth.py), [scope Git tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/tests/test_scope_git.py), [scope package tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1/modules/pages/tests/test_scope_package.py).

This is a static test-purpose review, not a rerun or an assertion-by-assertion proof. No source or tests have been removed.

## Acceptance

PR #608 integrated the completed audit. Candidate 50532140239 passed 242 CI tests without CAD work. Permanent DEV 50532721743 and independent DEV 50532736050 selected no software or CAD. MAIN promotion #623, permanent MAIN 50533335675 and website publication succeeded. This accepts the audit only. Findings A1–A6 remain implementation inputs under #10 and #259; no old route was removed. See the [final engineering review](../history/reviews/change0219-0223-0225-final-delivery.md).
