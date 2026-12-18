# Change 0221 — Render model descriptions without repeating CAD work

| Field | Value |
| --- | --- |
| Status | Implemented; live TEST reuse and publication passed; permanent acceptance pending |
| Author | ChatGPT, at maintainer request |
| Decision | Reuse the existing successful TEST artifact; keep one selection policy |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10); reproduced by [review #579](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/579) |
| Base revision | `97b47244224a64e966e2eea2ea74c66e645b624f` |
| Dependencies | Existing TEST producer and trusted publisher; Changes 0205, 0213, 0215 |

## Summary

Changing a product description must not require another CAD build. Use the existing successful review output when only presentation text or a change report has changed. Keep the original CAD evidence and identify its source on the new page. Apply the same model presentation boundary to permanent DEV selection and existing promotion input checks.

## Problem

The guide rail square review changed only its model description and change report. [CI run 50363208269](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50363208269) nevertheless ran 354 software tests and four full CAD variants. The CAD build and verification took 9.37 s; the build pipeline took 25.67 s. The workflow took 101 s before the separate trusted publisher. The explicit work request in build.yml is treated as an unconditional execution list for every PR revision. Automatic DEV selection also treats a model.yml edit as a CAD input because it matches the whole model owner directory.

## Behaviour

| Current | Intended |
| --- | --- |
| Model metadata matches the broad CAD owner watch. | Recognize the owner's model.yml and page.md as presentation inputs unless a model explicitly watches them. |
| A TEST work request repeats tests and CAD for a description edit. | Compare the current source with a successful earlier build from the same review. Reuse its original artifact when all CAD and software inputs are unchanged. |
| The page identifies the current source as the build source. | Identify the current presentation source and the actual earlier CAD source separately. |
| Uncertain or missing evidence requires a new build. | Preserve this fallback. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Share one classification of owner-local presentation inputs. Explicit model watches must override it, including watches on parked owners. |
| R2 | A TEST review may skip repeated software tests and CAD only when the exact earlier same-review run passed, its original artifact is available and all variants passed. The work request, CAD inputs, tests, configuration and software must be identical. Only regular modifications to existing owner presentation files and numbered report edits are admitted in this first delivery. |
| R3 | Keep the original candidate build plan and evidence unchanged. Validate the selected owners, variant IDs and verification profiles against the current request. The renderer must independently check the source difference before it publishes reused output. |
| R4 | The page must distinguish a reused successful preview from a failed build or a new build. Link the original source and run. The trusted publisher must continue authorizing the current renderer and isolated TEST scope exactly as before. |
| R5 | Apply the same presentation classification to DEV change selection and existing MAIN proof comparison. Do not reduce the existing stable promotion or independent DEV checks. |
| R6 | Unknown, added, removed, executable, renamed or explicitly watched presentation files, changed request, changed CAD or software, failed or missing prior evidence, wrong review and missing history must not authorize reuse. |

## Out of scope

Camera-only rerendering, changes to geometry verification coverage, arbitrary site edits in TEST reuse, new workflows, new caches, changes to publisher authorization or runner scheduling. Do not redesign MAIN promotion in this change.

## Design

The build module already owns model configuration and TEST completion evidence. Keep the model presentation boundary there and use it in ordinary CI selection. The CI module locates an existing same-review successful artifact using GitHub run metadata. It calls the build module to validate the input difference and exact original evidence. The same build-side validator is called by the existing renderer. Keep an origin reference with the artifact; never rewrite the earlier build report to claim a current CAD build. The current review package still has the current source and renderer identity. The page carries the earlier built source and run.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R5 | Selection tests with owner metadata, a dependent owner, explicit watches and actual Pages module watches. | Pages selected where appropriate; no CAD owners for isolated presentation; explicit watches and source changes still select CAD. |
| R2, R3, R6 | Real Git fixtures and completed TEST artifact tests. Exercise metadata/report edits and rejected source, request, mode, history, and evidence changes. | Only isolated edits with complete original proof are reusable. All other cases follow ordinary execution. |
| R4 | Existing review producer and site contract tests; add reused preview test. | Current presentation source, earlier built source and run remain distinct. Failed and missing preview behaviour stays unchanged. |
| R1–R6 | Candidate CI and later normal DEV and MAIN gates. | Selected software suites pass; permanent gates unchanged. |
| R2, R4 | After acceptance, use the existing guide rail review and a genuine description-only edit. | Zero repeated software tests and CAD execution, correct text and earlier CAD provenance in published TEST. Measure the complete workflow and trusted publication separately. |

## Rollout

1. Reserve this record and update the live plan.
2. Implement the shared boundary and original-artifact reuse in existing modules.
3. Run focused CI, build and Pages module tests. Inspect exact selection and artifact validation.
4. Integrate through the normal permanent acceptance process. Rebase the existing review through a normal source update; establish an eligible successful build before measuring a text edit.

## Risks and rollback

The repository mounts source files for CAD execution. External file dependencies must remain declared in model watches. Unknown inputs or an unavailable artifact cause a full requested build, never a falsely successful reuse. The retained artifact proves its original runtime only; the page identifies that origin. Revert this change through normal merge policy if the boundary or evidence checks are insufficient.

## Open questions

- [ ] Candidate tests and permanent acceptance.
- [ ] Observe a live text-only TEST reuse after integration.
- [ ] Camera-only generation remains a separate architecture task.

## Candidate checkpoint

[PR #582](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/582) at `70a42aafe872b8edefeb99e632ae444fcb28f4a5` passed [CI 50366978445](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50366978445). Build, CI and Pages software suites passed (354, 231 and 145 tests). The first two runs failed in the new Git fixture: unsupported example toolchain names, then an unanchored generated-output ignore pattern. Corrected the fixtures without weakening any production checks.

Before integration, exercise the existing TEST route with the accepted Star Knob owner. First request the normal build and software tests; then edit only its product text. Compare the original artifact, current CI log and published receipt. Restore the product text and test selection before merging the infrastructure. This is an isolated review, not a catalog geometry or product change.

Two live description-only trials ([50367844138](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50367844138), [50368693954](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50368693954)) both skipped software tests and CAD and successfully uploaded the retained candidate. Pages initially failed because history logging polluted GITHUB_OUTPUT, then because the original run ID was rendered without the integer conversion used for the current run. Corrected both boundaries without relaxing proof validation. Restored the original Star Knob description. The final same-review report-only trial below confirms the complete publication path.

Final diagnostic baseline [50369089289](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369089289) passed with both Star Knob variants and the corrected renderer. This report-only edit exercises retained CAD output through the exact existing TEST renderer and publisher without altering product metadata.

## Live proof

[CI 50369446144](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369446144) succeeded in 41 s, versus 91 s for the preceding normal candidate [50369089289](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369089289). The log explicitly records no software tests or CAD build executed. The trusted publisher [50369576191](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369576191) succeeded. The published TEST receipt binds renderer `a8046eddb06480318d624f872f701ec34c5342f7` to run 50369446144. Both public variants have preview `reused`, successful original verification and original CAD source `fd961570c1ead765e9e8453ae5c2b69a26c06c1b` (run 50369089289). The preceding baseline publication was refused after the review head advanced, as expected by the existing authorization boundary. The original Star Knob metadata is restored; only the diagnostic work request needs restoration in this final checkpoint. The final focused software suite and permanent integration remain separate acceptance steps. Camera-only rendering and further task selection are outside this change.
