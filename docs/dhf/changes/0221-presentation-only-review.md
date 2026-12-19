# Change 0221 — Skip repeated CAD builds for presentation-only changes

| Field | Value |
| --- | --- |
| Status | Integrated on DEV and MAIN; live TEST reuse demonstrated |
| Owner | Catalog CI and publication |
| Decision | Reuse existing verified CAD output when the inputs have not changed |
| Issue | [#10 — CI performance](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Implementation | [#582](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/582) |
| MAIN promotion | [#583](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/583) |
| Base revision | `97b47244224a64e966e2eea2ea74c66e645b624f` |
| Dependencies | Existing TEST producer and publisher; Changes 0205, 0213, 0215 |

## Objective

Reduce CI time when only a model description or engineering report changes.
Avoid repeating software tests and CAD generation if the original verified
CAD output is still valid. Keep the existing safety checks for publication.

## Previous situation and problem

Every revision of a TEST review repeated the tasks in its work request.
Editing the Guide Rail Square description therefore ran 354 software tests
and rebuilt all four CAD variants, although no geometry input had changed.

That review took 101 seconds before the separate publication workflow.
CAD generation and verification accounted for 9.37 seconds; the complete
build pipeline took 25.67 seconds. The remaining time included tests and
workflow overhead. Permanent DEV selection also treated owner-local model
metadata as a CAD input.

## Implemented changes

| Before | After |
| --- | --- |
| A description edit repeats the work request. | Reuse the successful CAD output from an earlier revision of the same review. |
| Model metadata is treated as a geometry input. | Recognize owner-local model.yml and page.md as presentation files, unless explicitly watched by a model. |
| Current description and CAD source are not distinguished. | Show the current presentation revision and the original CAD build revision separately. |
| Missing proof requires a new build. | Unchanged: execute the normal build if reuse cannot be justified. |

The CI module finds an earlier successful build for the same pull request.
The build module checks which files changed and validates the original
output against the current work request. The Pages renderer independently
repeats the evidence check before rendering the current description.
The existing publisher authorizes the current review and installs its
static pages. It never executes candidate CAD code.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Classify presentation files consistently in TEST, DEV and MAIN. An explicit model watch overrides this classification, including on parked owners. |
| R2 | Reuse only a successful earlier build from the same review, with the original artifact available and every selected variant passed. The work request, software, CAD inputs, tests and configuration must be unchanged. |
| R3 | Keep the original build plan and verification evidence unchanged. Check selected owners, variant IDs and verification profiles against the current request. The renderer must independently validate the source difference. |
| R4 | Identify reused previews and their original source and run. The existing publisher must enforce the current review identity and isolated TEST scope. |
| R5 | Keep permanent DEV verification and MAIN promotion requirements unchanged. |
| R6 | Refuse reuse for missing history, unknown inputs, failed or missing evidence, another review, changed work requests, executable changes, additions, deletions, renames or explicitly watched presentation files. |

Only regular modifications to existing presentation files and numbered
change reports are eligible in this delivery.

## Verification method

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R5 | Exercise selection for presentation files, dependent owners and explicit watches. | Isolated presentation selects no CAD owners; watched files and CAD source changes still select the affected models. |
| R2, R3, R6 | Use real Git history fixtures and completed TEST artifacts; exercise invalid source, mode, request, evidence and history. | Reuse only complete and unchanged CAD evidence from the same review. Otherwise build normally. |
| R4 | Exercise reused, failed and missing previews in the producer and renderer tests. | Preserve original CAD provenance and current presentation identity. |
| R1–R6 | Run the affected build, CI and Pages software suites and the ordinary permanent gates. | All required tests pass. |
| R2, R4 | Build the existing Star Knob review; change only presentation text or a report. Inspect the resulting TEST publication. | No repeated tests or CAD builds; both Star Knob previews retain their original evidence; publish the current revision. |

## Verification results

The final comparison used Star Knob Standard (`star-knob`) and Star Knob Luxury (`star-knob-luxury`). The normal
run built and verified both variants. The second run changed only this
report, so it could reuse that output. Earlier description-only trials
also skipped CAD but exposed renderer defects.

| Verification item | Normal review | Report-only review |
| --- | ---: | ---: |
| CI workflow duration, excluding separate trusted publication | 91 s | 41 s |
| Software tests executed | Yes | No |
| CAD variants generated | 2 | 0 |
| Previously verified CAD previews reused | No | 2 |
| Current TEST publication | Superseded by newer revision | Passed |

The observed workflow reduction is 50 seconds (54.9%). The runs perform
different work by design: the second avoids software tests and CAD
generation. This is not a controlled benchmark of equivalent CAD builds.
The earlier baseline publication was refused because the review branch had
advanced, confirming the existing freshness protection.

The candidate software evidence includes 354 build, 231 CI and
145 Pages tests. The restored final candidate passed, as did the ordinary
and independent DEV gates, MAIN promotion and permanent MAIN CI.

## Deviations and limitations

Two initial software test runs failed because of invalid test fixtures.
Two live description-only trials then exposed errors in the renderer:
diagnostic output was written into the GitHub output file, and the original
run identifier was not converted to the expected integer. These defects
were corrected before the final live trial. The Star Knob description and
temporary diagnostic work request were restored before integration.

The final live comparison is report-only, not a second controlled
description-only measurement. The permanent DEV and MAIN CI gates passed. The first MAIN Pages renderer
succeeded, but requesting trusted publication failed with GitHub HTTP 500.
A current MAIN publication receipt was not independently confirmed in this
review correction. A dedicated post-integration Guide Rail Square text-only
trial was not established by this record. The original 101-second Guide Rail
Square run is a separate observation, not the baseline of the 41-second
comparison.

Reuse depends on declared external file dependencies. Unknown inputs or
unavailable artifacts must cause a normal build. The current CAD output
still represents its original runtime and source.

## Conclusion and acceptance

The change demonstrates that a TEST review can publish updated text without
repeating previously successful CAD generation or software tests.
The observed reduction applies to the measured Star Knob review.
It does not prove that the full catalog meets its performance goals.
PR #582 was merged into DEV, both permanent DEV gates passed and PR #583
promoted the change to MAIN. Permanent MAIN CI passed; the publication
failure is recorded separately above.

## Remaining work

- [ ] Verify a dedicated post-integration text-only Guide Rail Square trial.
- [ ] Verify the final MAIN publication receipt after the failed dispatch.
- [ ] Measure publication time separately from the CI workflow.
- [ ] Camera-only rendering remains a separate change.
- [ ] Review broad module impact selection and full-catalog performance under issue #10.

## Evidence

| Evidence | Reference |
| --- | --- |
| Original Guide Rail Square problem | [50363208269](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50363208269) |
| Restored final candidate | [50369790801](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369790801) |
| Candidate software tests | [50366978445](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50366978445) |
| Description-only trials | [50367844138](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50367844138), [50368693954](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50368693954) |
| Normal Star Knob review | [50369089289](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369089289) |
| Report-only review | [50369446144](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369446144) |
| TEST publication | [50369576191](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50369576191) |
| Original CAD source | `fd961570c1ead765e9e8453ae5c2b69a26c06c1b` |
| Renderer revision | `a8046eddb06480318d624f872f701ec34c5342f7` |
| Ordinary DEV | [50454671719](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50454671719) |
| Independent DEV | [50454700646](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50454700646) |
| Permanent MAIN CI | [50459866696](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50459866696) |
| MAIN Pages dispatch failure | [50460198324](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50460198324) |
| MAIN promotion candidate | [50458850594](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50458850594) |
| Accepted DEV revision | `c6dfeb6dd153526191ac4481a9ba566f8e063e31` |
| MAIN merge revision | `b450e65022df2a7d46c8e7949464f93fda2f5f6d` |

## Rollout and rollback

The shared classification and artifact validation were implemented in
existing modules. Candidate tests and the live TEST trial preceded
integration. No new cache, workflow, geometry check or publisher
authorization rule was introduced.

If the reuse conditions are insufficient, revert the change through the
normal integration procedure and execute the requested build. Preserve the
original evidence. Camera-only rendering, site changes outside the stated
scope, runner scheduling and redesign of MAIN promotion are excluded.

This retrospective rewrite (2026-12-19) preserves the original requirements
and evidence. [Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/changes/0221-presentation-only-review.md).
