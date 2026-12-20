# Delivery review — Changes 0230–0232: CI selection and publication cleanup

Status: draft evidence collection; DEV and MAIN CAD passed, MAIN publication failed. Correction 0234 remains open. No new milestone is assigned by this review.

## 1. Objective

Avoid rebuilding CAD for an exact report-only pull request. Retire the earlier TEST staging module and full-site publisher without losing their necessary checks. Keep one CAD pipeline and independent website scopes.

## 2. Previous situation and problem

An unmatched documentation branch fell back to the full catalog. PR #621 changed only five root Markdown paths but selected 791 software test methods and 84 CAD cases. The CAD build and verification took 144.49 s; the build pipeline took 161.84 s. This consumed runner capacity without a changed CAD input.

The older TEST Python package still appeared in the module inventory. The earlier Pages writer could replace the whole website, although current workflows use a trusted writer for one scope at a time. The old code contained request and cleanliness checks that could not simply be deleted.

## 3. Implemented changes

| Change | Implemented behaviour |
| --- | --- |
| [0230](../../changes/0230-report-only-ci-selection.md) | For a same-repository docs PR to DEV, prove the exact regular-file change set and select CI and Pages tests only for controlled, unwatched report paths. Mixed inputs, uncertain history and explicit requests retain their existing selection. |
| [0231](../../changes/0231-retire-test-publication.md) | Verify the TEST output against the committed model request before upload. Verify the downloaded artifact tree before rendering. Move the three lifecycle tests unchanged to Pages and remove the old staging package. |
| [0232](../../changes/0232-retire-whole-site-writer.md) | Apply the old clean-input guard in the permanent renderer and trusted writer. Retire the earlier complete-site writer and retain all current scope workflows. |

The old source/test subtrees measured 53,636 bytes combined. The PR diffs for 0231 and 0232 contain 464 insertions and 1,143 deletions, a net reduction of 679 lines including documentation. The renamed lifecycle test file has identical Git blob identity. No model geometry, verification expectations, runtime pin or NRK files changed.

## 4. Verification method

- Exercise regular additions, deletions, mixed changes, mode changes, shallow history, stale/missing history, watched inputs and explicit work requests.
- Use an actual unmatched Markdown-only PR to prove the new selection outside unit-test fixtures.
- Verify the committed request, artifact paths, toolchain, exact source and dirty-input rejection. Build and publish an actual Simple Box TEST preview using the new request gate.
- Exercise the permanent renderer and trusted writer against dirty inputs, source/build movement, unrelated CAD history and sibling-scope writes. Verify all existing Pages routes.
- Retain the normal merge procedure, ordinary DEV, independent full DEV and MAIN promotion checks. A successful Pages-only run must not be mistaken for a full catalog CAD run.

## 5. Verification results at the DEV boundary

| Evidence | Software test methods | CAD | CAD build and verification (s) | Build pipeline (s) | Result |
| --- | ---: | --- | ---: | ---: | --- |
| #621 report-only before correction | 791 | 84 baseline | 144.49 | 161.84 | Passed, unnecessary CAD |
| #625 implementation candidate | 400 | none | — | — | Passed |
| #626 first unmatched Markdown candidate | 400 | none | — | — | Passed; selected-items step 38 s, CI job 48 s, workflow 55 s |
| #626 final evidence update | 400 | none | — | — | Passed; selected-items step 45 s |
| #625 permanent DEV ordinary | 809 | 84 baseline | 121.86 | 137.50 | Passed |
| #625 independent full DEV | 809 | 84 full | 348.38 | 364.87 | Passed |
| #627 implementation candidate | 764 | 1 full Simple Box | 0.98 | 15.62 | Passed; actual TEST package published |
| #627 permanent DEV ordinary | 809 | 84 baseline | 193.37 | 211.45 | Passed |
| #627 independent full DEV | 809 | 84 full | 262.43 | 278.02 | Passed |
| #628 implementation candidate | 400 | none | — | — | Passed |
| #628 permanent ordinary DEV | 145 | none | — | — | Passed; Pages only |
| #628 independent DEV | 145 | none | — | — | Passed; Pages only |
| #629 MAIN promotion candidate | 803 | 84 full | 319.11 | 334.35 | Passed; no complete exact DEV proof, normal full fallback |
| #629 permanent MAIN | 803 | 84 baseline | 148.48 | 164.50 | Passed; exact promotion receipt, prior generated output not reused |
| #629 trusted MAIN publication | — | none | — | — | Failed at writer startup; old root site remains |

Counts are the reported unittest methods, not all executed assertions. The Pages suite includes four Hugo-dependent skips in normal CI; the separate Pages workflow runs its Hugo-specific checks. The permanent #626 record update required no CAD work. The exact TEST publication of #627 produced a receipt and model page at Pages commit `f9648f526357e8c4409635f4e1980389bde6c7b1`. Its candidate and separate Pages checks passed.

## 6. Deviations and limitations

The 55 s new workflow is not directly comparable to the prior 161.84 s CAD pipeline, which has a different timing boundary. The reduction from 84 CAD cases to zero is proved; an equivalent-work system-wide speedup is not.

The two DEV full-profile samples used different runner CPU types. They have the same model inventory, toolchain and observed runtime image digest. The remaining 90 s baseline and 240 s full CAD targets have not been consistently met. Seven current variants lack scheduling weights. They are a separate performance investigation, not justification to remove required verification. Private external callers of retired internal CLIs cannot be exhaustively verified; Git history preserves them.

The final #628 permanent DEV runs intentionally selected only Pages. The promotion therefore ran all 84 full cases rather than assume that this source had complete full DEV proof. The actual promotion check passed. The first trusted MAIN writer failed before staging or pushing. The new clean-input check imported the read-only renderer, which imports PyYAML. The write job installs Python only. Unit tests had PyYAML available and therefore missed this runtime dependency. The failure is recorded in run 50601497671. The correction moves the same Git check to the standard-library history module and adds an isolated-interpreter CLI startup test (Change 0234).

## 7. Conclusion and acceptance

DEV changes 0230–0232 are integrated and their required permanent checks passed. MAIN promotion #629 merged at `a261fafb30a401b7f296d4e1f81d6432351f8d32`. The permanent MAIN build and read-only Pages renderer passed. The trusted writer failed at startup, so the complete delivery is not accepted. Final acceptance must include the corrective MAIN publication from Change 0234.

## 8. Remaining work

- MAIN permanent acceptance and publication; close #259 only after acceptance.
- A3: consolidate overlapping read-only PR render routes with equivalent checks.
- A4: improve impact selection only for proved input boundaries.
- A5: retire the migration dispatch fallback in separate Change 0233.
- #10: refresh missing scheduling weights from exact profile evidence and measure comparable actual workloads.
- #348: durable latest-attempt and latest-full reporting off the PR critical path.

## 9. Exact evidence

Repository: [CBPF Catalog](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog). Accepted DEV revisions: 0230 `3b3872ff3ae1c873b04efe94e28cf999e63fef61` and evidence update `9879d60abb42bf29f8e15b590c067613a1f30f0c`; 0231 `f676d0af307055a59a8a5a27bd042897a564a078`; 0232 `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`. Promotion PR [#629](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/629).

The following appendices record actual Actions job/step metadata. Job times overlap. A skipped step or missing timestamp is not measured as a completed operation. Nested worker phases and RPC times overlap and must not be added to wall time.

## Appendix A — Candidate workflow steps

### Earlier report-only candidate #621

[Run 50527381736, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50527381736) — source `951305958225dcc30f05f29a2ae7b448c86102c3`, success. Creation to first recorded active job: 6 s; creation to last active job completion: 223 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 217 | success |
| ci | Set up job | Allocate runner and prepare job environment | 1 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Execute named workflow operation | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| ci | Install CI runtime dependencies | Execute named workflow operation | 1 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 205 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 1 | success |
| ci | Upload current performance evidence | Execute named workflow operation | 1 | success |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 2 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Execute named workflow operation | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 1 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| build | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### 0230 implementation candidate #625

[Run 50594483077, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594483077) — source `020c7b6628df34fd02dc4ba0564af1f1adbb6728`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 60 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 53 | success |
| ci | Set up job | Allocate runner and prepare job environment | 1 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Execute named workflow operation | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 1 | success |
| ci | Install CI runtime dependencies | Execute named workflow operation | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 41 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 1 | success |
| ci | Upload current performance evidence | Execute named workflow operation | — | skipped |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 0 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Execute named workflow operation | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### #625 Pages check

[Run 50594483134, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594483134) — source `020c7b6628df34fd02dc4ba0564af1f1adbb6728`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 34 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages | **Job total** | Workflow job boundary | 27 | success |
| pages | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages | Check out pull request renderer | Materialize exact source or selected generated inputs | 2 | success |
| pages | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| pages | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages | Test release navigation with Hugo | Check rendered license or release navigation | 2 | success |
| pages | Test model license presentation with Hugo | Check rendered license or release navigation | 1 | success |
| pages | Resolve Pages verification route | Resolve requested scope or evidence selection | 0 | success |
| pages | Record deferred rolling review | Execute named workflow operation | — | skipped |
| pages | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 11 | success |
| pages | Verify matching durable scope | Render and verify static output from selected CAD scope | 5 | success |
| pages | Post Check out only matching durable CAD scope | Release action resources and credentials | 1 | success |
| pages | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages | Post Check out pull request renderer | Release action resources and credentials | 0 | success |
| pages | Complete job | Finalize runner and job result | 0 | success |
| Request trusted publication | **Job total** | Workflow job boundary | — | skipped |
| pages-render | **Job total** | Workflow job boundary | — | skipped |

### 0230 actual report-only candidate #626

[Run 50594728625, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594728625) — source `c1bb900079b4e5f425543b56a5cfb419eeed3668`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 55 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 48 | success |
| ci | Set up job | Allocate runner and prepare job environment | 1 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Execute named workflow operation | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 1 | success |
| ci | Install CI runtime dependencies | Execute named workflow operation | 4 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 38 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Execute named workflow operation | — | skipped |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 0 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Execute named workflow operation | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 1 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### #626 final record update

[Run 50595365635, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50595365635) — source `3cb569ce23b68ce039f02c2b87b0a3addff013e8`, success. Creation to first recorded active job: 6 s; creation to last active job completion: 62 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 56 | success |
| ci | Set up job | Allocate runner and prepare job environment | 1 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Execute named workflow operation | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| ci | Install CI runtime dependencies | Execute named workflow operation | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 45 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Execute named workflow operation | — | skipped |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 1 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Execute named workflow operation | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### 0231 candidate #627, including TEST rendering

[Run 50596006548, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596006548) — source `67fec58182d360090745a283eea75e257c575ad5`, success. Creation to first recorded active job: 18 s; creation to last active job completion: 103 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 65 | success |
| ci | Set up job | Allocate runner and prepare job environment | 2 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Execute named workflow operation | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 2 | success |
| ci | Install CI runtime dependencies | Execute named workflow operation | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 47 | success |
| ci | Retain complete full development candidate evidence | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Execute named workflow operation | 2 | success |
| ci | Retain current PR verification evidence | Retain or retrieve exact run evidence or static output | 1 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 1 | success |
| ci | Upload TEST CAD candidate | Execute named workflow operation | 1 | success |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | 14 | success |
| pages-review | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages-review | Check out exact candidate renderer | Materialize exact source or selected generated inputs | 2 | success |
| pages-review | Download exact candidate CAD output | Execute named workflow operation | 1 | success |
| pages-review | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages-review | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| pages-review | Check whether previous CAD output is needed | Determine whether prior preview files are required | 0 | success |
| pages-review | Check out accepted DEV fallback | Materialize exact source or selected generated inputs | — | skipped |
| pages-review | Check out previous preview of this review only | Materialize exact source or selected generated inputs | — | skipped |
| pages-review | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages-review | Render requested TEST review | Render and verify static output from selected CAD scope | 3 | success |
| pages-review | Upload static Pages package | Execute named workflow operation | 2 | success |
| pages-review | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-review | Post Check out exact candidate renderer | Release action resources and credentials | 0 | success |
| pages-review | Complete job | Finalize runner and job result | 0 | success |

### #627 Pages check

[Run 50596006547, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596006547) — source `67fec58182d360090745a283eea75e257c575ad5`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 18 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages | **Job total** | Workflow job boundary | 11 | success |
| pages | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages | Check out pull request renderer | Materialize exact source or selected generated inputs | 1 | success |
| pages | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 2 | success |
| pages | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages | Test release navigation with Hugo | Check rendered license or release navigation | 1 | success |
| pages | Test model license presentation with Hugo | Check rendered license or release navigation | 0 | success |
| pages | Resolve Pages verification route | Resolve requested scope or evidence selection | 0 | success |
| pages | Record deferred rolling review | Execute named workflow operation | 0 | success |
| pages | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | — | skipped |
| pages | Verify matching durable scope | Render and verify static output from selected CAD scope | — | skipped |
| pages | Post Run actions/setup-python@v7 | Release action resources and credentials | 1 | success |
| pages | Post Check out pull request renderer | Release action resources and credentials | 0 | success |
| pages | Complete job | Finalize runner and job result | 0 | success |
| pages-render | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | — | skipped |

### #627 independent Pages candidate

[Run 50596006448, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596006448) — source `67fec58182d360090745a283eea75e257c575ad5`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 37 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| render | **Job total** | Workflow job boundary | 30 | success |
| render | Set up job | Allocate runner and prepare job environment | 1 | success |
| render | Check out candidate renderer | Materialize exact source or selected generated inputs | 2 | success |
| render | Check out only durable DEV scope | Materialize exact source or selected generated inputs | 13 | success |
| render | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| render | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 3 | success |
| render | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| render | Render independent DEV candidate package | Render and verify static output from selected CAD scope | 6 | success |
| render | Retain static candidate package | Retain or retrieve exact run evidence or static output | 1 | success |
| render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| render | Post Check out only durable DEV scope | Release action resources and credentials | 1 | success |
| render | Post Check out candidate renderer | Release action resources and credentials | 0 | success |
| render | Complete job | Finalize runner and job result | 0 | success |

### #627 trusted TEST publication

[Run 50596164476, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596164476) — source `e01994c5c78ce7f7e939c1a44310e5dfcfb6680b`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 30 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| publish | **Job total** | Workflow job boundary | 23 | success |
| publish | Set up job | Allocate runner and prepare job environment | 1 | success |
| publish | Check out exact trusted publisher | Materialize exact source or selected generated inputs | 2 | success |
| publish | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| publish | Configure Git for the trusted writer | Execute named workflow operation | 0 | success |
| publish | Validate and publish authorized static scope | Validate or request scoped publication | 16 | success |
| publish | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| publish | Post Check out exact trusted publisher | Release action resources and credentials | 1 | success |
| publish | Complete job | Finalize runner and job result | 0 | success |
| reconcile | **Job total** | Workflow job boundary | — | skipped |

### 0232 candidate #628

[Run 50596576831, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596576831) — source `9991f19d1a418f89284ee3a1e10622d563050a9c`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 57 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 50 | success |
| ci | Set up job | Allocate runner and prepare job environment | 1 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 1 | success |
| ci | Set up Python | Execute named workflow operation | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 1 | success |
| ci | Install CI runtime dependencies | Execute named workflow operation | 1 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 43 | success |
| ci | Retain complete full development candidate evidence | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Execute named workflow operation | — | skipped |
| ci | Retain current PR verification evidence | Retain or retrieve exact run evidence or static output | 0 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Execute named workflow operation | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 1 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### #628 Pages check

[Run 50596576842, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596576842) — source `9991f19d1a418f89284ee3a1e10622d563050a9c`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 38 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages | **Job total** | Workflow job boundary | 31 | success |
| pages | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages | Check out pull request renderer | Materialize exact source or selected generated inputs | 2 | success |
| pages | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| pages | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages | Test release navigation with Hugo | Check rendered license or release navigation | 1 | success |
| pages | Test model license presentation with Hugo | Check rendered license or release navigation | 0 | success |
| pages | Resolve Pages verification route | Resolve requested scope or evidence selection | 1 | success |
| pages | Record deferred rolling review | Execute named workflow operation | — | skipped |
| pages | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages | Verify matching durable scope | Render and verify static output from selected CAD scope | 6 | success |
| pages | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages | Post Check out pull request renderer | Release action resources and credentials | 1 | success |
| pages | Complete job | Finalize runner and job result | 0 | success |
| pages-render | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | — | skipped |

### #628 independent Pages candidate

[Run 50596576856, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596576856) — source `9991f19d1a418f89284ee3a1e10622d563050a9c`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 39 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| render | **Job total** | Workflow job boundary | 32 | success |
| render | Set up job | Allocate runner and prepare job environment | 1 | success |
| render | Check out candidate renderer | Materialize exact source or selected generated inputs | 2 | success |
| render | Check out only durable DEV scope | Materialize exact source or selected generated inputs | 13 | success |
| render | Run actions/setup-python@v7 | Select Python runtime | 1 | success |
| render | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| render | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 0 | success |
| render | Render independent DEV candidate package | Render and verify static output from selected CAD scope | 8 | success |
| render | Retain static candidate package | Retain or retrieve exact run evidence or static output | 2 | success |
| render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| render | Post Check out only durable DEV scope | Release action resources and credentials | 0 | success |
| render | Post Check out candidate renderer | Release action resources and credentials | 1 | success |
| render | Complete job | Finalize runner and job result | 0 | success |

### MAIN promotion candidate #629

[Run 50600173025, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50600173025) — source `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`, success. Creation to first recorded active job: 18 s; creation to last active job completion: 415 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 397 | success |
| ci | Set up job | Allocate runner and prepare job environment | 2 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Execute named workflow operation | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 2 | success |
| ci | Install CI runtime dependencies | Execute named workflow operation | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | 1 | success |
| ci | Run selected project items | Run selected software tests and CAD work | 372 | success |
| ci | Retain complete full development candidate evidence | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain or retrieve exact run evidence or static output | 3 | success |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Execute named workflow operation | 4 | success |
| ci | Retain current PR verification evidence | Retain or retrieve exact run evidence or static output | 3 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | — | skipped |
| ci | Upload TEST CAD candidate | Execute named workflow operation | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### #629 Pages check

[Run 50600173027, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50600173027) — source `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`, success. Creation to first recorded active job: 5 s; creation to last active job completion: 32 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages | **Job total** | Workflow job boundary | 27 | success |
| pages | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages | Check out pull request renderer | Materialize exact source or selected generated inputs | 2 | success |
| pages | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| pages | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 0 | success |
| pages | Test release navigation with Hugo | Check rendered license or release navigation | 1 | success |
| pages | Test model license presentation with Hugo | Check rendered license or release navigation | 1 | success |
| pages | Resolve Pages verification route | Resolve requested scope or evidence selection | 0 | success |
| pages | Record deferred rolling review | Execute named workflow operation | — | skipped |
| pages | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages | Verify matching durable scope | Render and verify static output from selected CAD scope | 5 | success |
| pages | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages | Post Check out pull request renderer | Release action resources and credentials | 1 | success |
| pages | Complete job | Finalize runner and job result | 0 | success |
| pages-render | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | — | skipped |

## Appendix B — Permanent DEV workflow steps

### 0230 ordinary DEV

[Run 50594625949, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594625949) — source `3b3872ff3ae1c873b04efe94e28cf999e63fef61`, success. Creation to first recorded active job: 6 s; creation to last active job completion: 219 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| schedule-qualification | **Job total** | Workflow job boundary | 7 | success |
| schedule-qualification | Set up job | Allocate runner and prepare job environment | 1 | success |
| schedule-qualification | Require exact scheduled revision | Check immutable source and workflow identity | 1 | success |
| schedule-qualification | Dispatch independent impacted catalog regression | Start independent downstream workflow | 3 | success |
| schedule-qualification | Complete job | Finalize runner and job result | 0 | success |
| build | **Job total** | Workflow job boundary | 213 | success |
| build | Set up job | Allocate runner and prepare job environment | 1 | success |
| build | Check out source | Materialize exact source or selected generated inputs | 1 | success |
| build | Set up Python | Execute named workflow operation | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Execute named workflow operation | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 183 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Execute named workflow operation | 2 | success |
| build | Retain stable publication verification decision | Retain or retrieve exact run evidence or static output | — | skipped |
| build | Publish build scope | Validate or publish the authorized scope | 18 | success |
| build | Dispatch Pages | Start independent downstream workflow | 2 | success |
| build | Post Set up Python | Release action resources and credentials | 0 | success |
| build | Post Check out source | Release action resources and credentials | 1 | success |
| build | Complete job | Finalize runner and job result | 0 | success |
| ci | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### 0230 independent full DEV

[Run 50594666924, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594666924) — source `3b3872ff3ae1c873b04efe94e28cf999e63fef61`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 428 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| catalog-qualification | **Job total** | Workflow job boundary | 421 | success |
| catalog-qualification | Set up job | Allocate runner and prepare job environment | 0 | success |
| catalog-qualification | Validate requested revision | Check immutable source and workflow identity | 0 | success |
| catalog-qualification | Check out qualified source | Materialize exact source or selected generated inputs | 1 | success |
| catalog-qualification | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| catalog-qualification | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| catalog-qualification | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| catalog-qualification | Require exact qualified DEV source | Check immutable source and workflow identity | 1 | success |
| catalog-qualification | Qualify selected active catalog owners | Run independent model verification | 409 | success |
| catalog-qualification | Retain complete independent qualification for promotion | Retain or retrieve exact run evidence or static output | 2 | success |
| catalog-qualification | Summarize qualification scope | Record verification and timing evidence | 0 | success |
| catalog-qualification | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| catalog-qualification | Retain immutable qualification evidence | Retain or retrieve exact run evidence or static output | 3 | success |
| catalog-qualification | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| catalog-qualification | Post Check out qualified source | Release action resources and credentials | 0 | success |
| catalog-qualification | Complete job | Finalize runner and job result | 0 | success |
| ci | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### 0230 DEV Pages

[Run 50594939504, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594939504) — source `3b3872ff3ae1c873b04efe94e28cf999e63fef61`, success. Creation to first recorded active job: 19 s; creation to last active job completion: 64 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages-render | **Job total** | Workflow job boundary | 35 | success |
| pages-render | Set up job | Allocate runner and prepare job environment | 2 | success |
| pages-render | Check out exact lane renderer | Materialize exact source or selected generated inputs | 2 | success |
| pages-render | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages-render | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages-render | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 4 | success |
| pages-render | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 2 | success |
| pages-render | Render independent static scope | Render and verify static output from selected CAD scope | 5 | success |
| pages-render | Upload static Pages package | Execute named workflow operation | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 1 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 3 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Execute named workflow operation | 2 | success |
| Request trusted publication | Complete job | Finalize runner and job result | 0 | success |

### 0230 final record ordinary DEV

[Run 50595513369, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50595513369) — source `9879d60abb42bf29f8e15b590c067613a1f30f0c`, success. Creation to first recorded active job: 8 s; creation to last active job completion: 29 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| schedule-qualification | **Job total** | Workflow job boundary | 6 | success |
| schedule-qualification | Set up job | Allocate runner and prepare job environment | 0 | success |
| schedule-qualification | Require exact scheduled revision | Check immutable source and workflow identity | 1 | success |
| schedule-qualification | Dispatch independent impacted catalog regression | Start independent downstream workflow | 2 | success |
| schedule-qualification | Complete job | Finalize runner and job result | 1 | success |
| build | **Job total** | Workflow job boundary | 12 | success |
| build | Set up job | Allocate runner and prepare job environment | 0 | success |
| build | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| build | Set up Python | Execute named workflow operation | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Execute named workflow operation | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 2 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Execute named workflow operation | — | skipped |
| build | Retain stable publication verification decision | Retain or retrieve exact run evidence or static output | — | skipped |
| build | Publish build scope | Validate or publish the authorized scope | 1 | success |
| build | Dispatch Pages | Start independent downstream workflow | 2 | success |
| build | Post Set up Python | Release action resources and credentials | 0 | success |
| build | Post Check out source | Release action resources and credentials | 0 | success |
| build | Complete job | Finalize runner and job result | 0 | success |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |
| ci | **Job total** | Workflow job boundary | — | skipped |

### 0230 final record independent DEV

[Run 50595554051, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50595554051) — source `9879d60abb42bf29f8e15b590c067613a1f30f0c`, success. Creation to first recorded active job: 9 s; creation to last active job completion: 19 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| catalog-qualification | **Job total** | Workflow job boundary | 10 | success |
| catalog-qualification | Set up job | Allocate runner and prepare job environment | 1 | success |
| catalog-qualification | Validate requested revision | Check immutable source and workflow identity | 0 | success |
| catalog-qualification | Check out qualified source | Materialize exact source or selected generated inputs | 1 | success |
| catalog-qualification | Run actions/setup-python@v7 | Select Python runtime | 1 | success |
| catalog-qualification | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| catalog-qualification | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| catalog-qualification | Require exact qualified DEV source | Check immutable source and workflow identity | 1 | success |
| catalog-qualification | Qualify selected active catalog owners | Run independent model verification | 2 | success |
| catalog-qualification | Retain complete independent qualification for promotion | Retain or retrieve exact run evidence or static output | — | skipped |
| catalog-qualification | Summarize qualification scope | Record verification and timing evidence | 0 | success |
| catalog-qualification | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| catalog-qualification | Retain immutable qualification evidence | Retain or retrieve exact run evidence or static output | 1 | success |
| catalog-qualification | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| catalog-qualification | Post Check out qualified source | Release action resources and credentials | 0 | success |
| catalog-qualification | Complete job | Finalize runner and job result | 0 | success |
| ci | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |

### 0230 final record DEV Pages

[Run 50595539217, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50595539217) — source `9879d60abb42bf29f8e15b590c067613a1f30f0c`, success. Creation to first recorded active job: 6 s; creation to last active job completion: 44 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages-render | **Job total** | Workflow job boundary | 29 | success |
| pages-render | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages-render | Check out exact lane renderer | Materialize exact source or selected generated inputs | 1 | success |
| pages-render | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 14 | success |
| pages-render | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages-render | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 2 | success |
| pages-render | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages-render | Render independent static scope | Render and verify static output from selected CAD scope | 5 | success |
| pages-render | Upload static Pages package | Execute named workflow operation | 1 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 4 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Execute named workflow operation | 1 | success |
| Request trusted publication | Complete job | Finalize runner and job result | 0 | success |

### 0231 ordinary DEV

[Run 50596284683, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596284683) — source `f676d0af307055a59a8a5a27bd042897a564a078`, success. Creation to first recorded active job: 8 s; creation to last active job completion: 328 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| schedule-qualification | **Job total** | Workflow job boundary | 4 | success |
| schedule-qualification | Set up job | Allocate runner and prepare job environment | 0 | success |
| schedule-qualification | Require exact scheduled revision | Check immutable source and workflow identity | 0 | success |
| schedule-qualification | Dispatch independent impacted catalog regression | Start independent downstream workflow | 2 | success |
| schedule-qualification | Complete job | Finalize runner and job result | 0 | success |
| build | **Job total** | Workflow job boundary | 320 | success |
| build | Set up job | Allocate runner and prepare job environment | 1 | success |
| build | Check out source | Materialize exact source or selected generated inputs | 1 | success |
| build | Set up Python | Execute named workflow operation | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Execute named workflow operation | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 2 | success |
| build | Run selected project items | Run selected software tests and CAD work | 287 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 1 | success |
| build | Upload current performance evidence | Execute named workflow operation | 1 | success |
| build | Retain stable publication verification decision | Retain or retrieve exact run evidence or static output | — | skipped |
| build | Publish build scope | Validate or publish the authorized scope | 21 | success |
| build | Dispatch Pages | Start independent downstream workflow | 2 | success |
| build | Post Set up Python | Release action resources and credentials | 1 | success |
| build | Post Check out source | Release action resources and credentials | 0 | success |
| build | Complete job | Finalize runner and job result | 0 | success |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| ci | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### 0231 independent full DEV

[Run 50596299633, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596299633) — source `f676d0af307055a59a8a5a27bd042897a564a078`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 344 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| catalog-qualification | **Job total** | Workflow job boundary | 337 | success |
| catalog-qualification | Set up job | Allocate runner and prepare job environment | 1 | success |
| catalog-qualification | Validate requested revision | Check immutable source and workflow identity | 0 | success |
| catalog-qualification | Check out qualified source | Materialize exact source or selected generated inputs | 2 | success |
| catalog-qualification | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| catalog-qualification | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| catalog-qualification | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| catalog-qualification | Require exact qualified DEV source | Check immutable source and workflow identity | 1 | success |
| catalog-qualification | Qualify selected active catalog owners | Run independent model verification | 326 | success |
| catalog-qualification | Retain complete independent qualification for promotion | Retain or retrieve exact run evidence or static output | 1 | success |
| catalog-qualification | Summarize qualification scope | Record verification and timing evidence | 0 | success |
| catalog-qualification | Summarize CAD verification and performance | Record verification and timing evidence | 1 | success |
| catalog-qualification | Retain immutable qualification evidence | Retain or retrieve exact run evidence or static output | 2 | success |
| catalog-qualification | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| catalog-qualification | Post Check out qualified source | Release action resources and credentials | 0 | success |
| catalog-qualification | Complete job | Finalize runner and job result | 0 | success |
| ci | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### 0231 DEV Pages

[Run 50596745232, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596745232) — source `f676d0af307055a59a8a5a27bd042897a564a078`, success. Creation to first recorded active job: 21 s; creation to last active job completion: 60 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages-render | **Job total** | Workflow job boundary | 29 | success |
| pages-render | Set up job | Allocate runner and prepare job environment | 2 | success |
| pages-render | Check out exact lane renderer | Materialize exact source or selected generated inputs | 1 | success |
| pages-render | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages-render | Run actions/setup-python@v7 | Select Python runtime | 1 | success |
| pages-render | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 4 | success |
| pages-render | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages-render | Render independent static scope | Render and verify static output from selected CAD scope | 5 | success |
| pages-render | Upload static Pages package | Execute named workflow operation | 1 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 4 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Execute named workflow operation | 2 | success |
| Request trusted publication | Complete job | Finalize runner and job result | 0 | success |

### 0232 ordinary DEV, Pages only

[Run 50596956717, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596956717) — source `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 26 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| schedule-qualification | **Job total** | Workflow job boundary | 5 | success |
| schedule-qualification | Set up job | Allocate runner and prepare job environment | 0 | success |
| schedule-qualification | Require exact scheduled revision | Check immutable source and workflow identity | 0 | success |
| schedule-qualification | Dispatch independent impacted catalog regression | Start independent downstream workflow | 2 | success |
| schedule-qualification | Complete job | Finalize runner and job result | 0 | success |
| build | **Job total** | Workflow job boundary | 19 | success |
| build | Set up job | Allocate runner and prepare job environment | 0 | success |
| build | Check out source | Materialize exact source or selected generated inputs | 1 | success |
| build | Set up Python | Execute named workflow operation | 1 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Execute named workflow operation | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 11 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Execute named workflow operation | — | skipped |
| build | Retain stable publication verification decision | Retain or retrieve exact run evidence or static output | — | skipped |
| build | Publish build scope | Validate or publish the authorized scope | 0 | success |
| build | Dispatch Pages | Start independent downstream workflow | 2 | success |
| build | Post Set up Python | Release action resources and credentials | 0 | success |
| build | Post Check out source | Release action resources and credentials | 0 | success |
| build | Complete job | Finalize runner and job result | 0 | success |
| ci | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### 0232 independent DEV, Pages only

[Run 50596972106, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596972106) — source `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`, success. Creation to first recorded active job: 8 s; creation to last active job completion: 33 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| catalog-qualification | **Job total** | Workflow job boundary | 25 | success |
| catalog-qualification | Set up job | Allocate runner and prepare job environment | 1 | success |
| catalog-qualification | Validate requested revision | Check immutable source and workflow identity | 0 | success |
| catalog-qualification | Check out qualified source | Materialize exact source or selected generated inputs | 1 | success |
| catalog-qualification | Run actions/setup-python@v7 | Select Python runtime | 1 | success |
| catalog-qualification | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| catalog-qualification | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| catalog-qualification | Require exact qualified DEV source | Check immutable source and workflow identity | 1 | success |
| catalog-qualification | Qualify selected active catalog owners | Run independent model verification | 17 | success |
| catalog-qualification | Retain complete independent qualification for promotion | Retain or retrieve exact run evidence or static output | — | skipped |
| catalog-qualification | Summarize qualification scope | Record verification and timing evidence | 0 | success |
| catalog-qualification | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| catalog-qualification | Retain immutable qualification evidence | Retain or retrieve exact run evidence or static output | 1 | success |
| catalog-qualification | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| catalog-qualification | Post Check out qualified source | Release action resources and credentials | 0 | success |
| catalog-qualification | Complete job | Finalize runner and job result | 0 | success |
| ci | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |

### 0232 DEV Pages

[Run 50596992661, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596992661) — source `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`, success. Creation to first recorded active job: 7 s; creation to last active job completion: 43 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages-render | **Job total** | Workflow job boundary | 27 | success |
| pages-render | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages-render | Check out exact lane renderer | Materialize exact source or selected generated inputs | 1 | success |
| pages-render | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages-render | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages-render | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| pages-render | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages-render | Render independent static scope | Render and verify static output from selected CAD scope | 5 | success |
| pages-render | Upload static Pages package | Execute named workflow operation | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 4 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Execute named workflow operation | 2 | success |
| Request trusted publication | Complete job | Finalize runner and job result | 0 | success |

### 0232 trusted DEV publication

[Run 50597054619, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50597054619) — source `e01994c5c78ce7f7e939c1a44310e5dfcfb6680b`, success. Creation to first recorded active job: 9 s; creation to last active job completion: 26 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| publish | **Job total** | Workflow job boundary | 17 | success |
| publish | Set up job | Allocate runner and prepare job environment | 1 | success |
| publish | Check out exact trusted publisher | Materialize exact source or selected generated inputs | 1 | success |
| publish | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| publish | Configure Git for the trusted writer | Configure authenticated Git access for the trusted writer | 1 | success |
| publish | Validate and publish authorized static scope | Validate or publish the authorized scope | 12 | success |
| publish | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| publish | Post Check out exact trusted publisher | Release action resources and credentials | 1 | success |
| publish | Complete job | Finalize runner and job result | 0 | success |
| reconcile | **Job total** | Workflow job boundary | — | skipped |

## Appendix C — MAIN build and publication steps

### #629 permanent MAIN build

[Run 50600990665, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50600990665) — source `a261fafb30a401b7f296d4e1f81d6432351f8d32`, success. Creation to first recorded active job: 8 s; creation to last active job completion: 278 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| build | **Job total** | Workflow job boundary | 270 | success |
| build | Set up job | Allocate runner and prepare job environment | 1 | success |
| build | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| build | Set up Python | Execute named workflow operation | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Execute named workflow operation | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 246 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Execute named workflow operation | 1 | success |
| build | Retain stable publication verification decision | Retain or retrieve exact run evidence or static output | 1 | success |
| build | Publish build scope | Validate or publish the authorized scope | 13 | success |
| build | Dispatch Pages | Start independent downstream workflow | 2 | success |
| build | Post Set up Python | Release action resources and credentials | 0 | success |
| build | Post Check out source | Release action resources and credentials | 0 | success |
| build | Complete job | Finalize runner and job result | 0 | success |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| ci | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### #629 MAIN Pages render

[Run 50601422426, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601422426) — source `a261fafb30a401b7f296d4e1f81d6432351f8d32`, success. Creation to first recorded active job: 9 s; creation to last active job completion: 54 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages-render | **Job total** | Workflow job boundary | 30 | success |
| pages-render | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages-render | Check out exact lane renderer | Materialize exact source or selected generated inputs | 2 | success |
| pages-render | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages-render | Run actions/setup-python@v7 | Select Python runtime | 1 | success |
| pages-render | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| pages-render | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 0 | success |
| pages-render | Render independent static scope | Render and verify static output from selected CAD scope | 7 | success |
| pages-render | Upload static Pages package | Execute named workflow operation | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 1 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 8 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Execute named workflow operation | 2 | success |
| Request trusted publication | Complete job | Finalize runner and job result | 0 | success |

### #629 failed trusted MAIN publication

[Run 50601497671, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601497671) — source `a261fafb30a401b7f296d4e1f81d6432351f8d32`, failure. Creation to first recorded active job: 8 s; creation to last active job completion: 14 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| publish | **Job total** | Workflow job boundary | 6 | failure |
| publish | Set up job | Allocate runner and prepare job environment | 1 | success |
| publish | Check out exact trusted publisher | Materialize exact source or selected generated inputs | 1 | success |
| publish | Run actions/setup-python@v7 | Select Python runtime | 1 | success |
| publish | Configure Git for the trusted writer | Configure authenticated Git access for the trusted writer | 0 | success |
| publish | Validate and publish authorized static scope | Validate or publish the authorized scope | 0 | failure |
| publish | Post Run actions/setup-python@v7 | Release action resources and credentials | — | skipped |
| publish | Post Check out exact trusted publisher | Release action resources and credentials | 0 | success |
| publish | Complete job | Finalize runner and job result | 0 | success |
| reconcile | **Job total** | Workflow job boundary | — | skipped |

