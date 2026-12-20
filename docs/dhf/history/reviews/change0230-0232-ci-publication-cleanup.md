# Delivery review — Changes 0230–0232: CI selection and publication cleanup

Status: accepted on MAIN on 2026-12-20, including corrective Change 0234. Actual website publication and deployment passed. No new milestone is assigned by this review.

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

## 5. Verification results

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
| #629 trusted MAIN publication | — | none | — | — | Failed at writer startup; old root site retained |
| #631 corrective candidate | 401 | none | — | — | Passed; isolated writer startup and existing refusal tests |
| #631 permanent ordinary / independent DEV | 146 each | none | — | — | Passed; Pages only, old MAIN writer still failed |
| #632 corrective promotion candidate | 804 | 84 full | 472.35 | 487.06 | Passed; no complete exact DEV proof |
| #632 permanent MAIN | 804 | none | — | — | Passed; reused complete unchanged MAIN CAD output |
| #632 MAIN renderer / writer / deployment | — | none | — | — | Passed; exact publication receipt verified |

Counts are the reported unittest methods, not all executed assertions. The Pages suite includes four Hugo-dependent skips in normal CI; the separate Pages workflow runs its Hugo-specific checks. The permanent #626 record update required no CAD work. The exact TEST publication of #627 produced a receipt and model page at Pages commit `f9648f526357e8c4409635f4e1980389bde6c7b1`. Its candidate and separate Pages checks passed.

## 6. Deviations and limitations

The same CI workflow interval fell from 223 s (#621) to 55 s (#626), a 75.3% reduction for these observed documentation candidates. The 161.84 s figure measures the old CAD pipeline, a different timing boundary. The reduction from 84 CAD cases to zero is proved; an equivalent-work system-wide speedup is not.

The two DEV full-profile samples used different runner CPU types. They have the same model inventory, toolchain and observed runtime image digest. The remaining 90 s baseline and 240 s full CAD targets have not been consistently met. Seven current variants lack scheduling weights. They are a separate performance investigation, not justification to remove required verification. Private external callers of retired internal CLIs cannot be exhaustively verified; Git history preserves them.

The final #628 permanent DEV runs intentionally selected only Pages. The promotion therefore ran all 84 full cases rather than assume that this source had complete full DEV proof. The actual promotion check passed. The first trusted MAIN writer failed before staging or pushing. The new clean-input check imported the read-only renderer, which imports PyYAML. The write job installs Python only. Unit tests had PyYAML available and therefore missed this runtime dependency. The failure is recorded in run 50601497671. The correction moves the same Git check to the standard-library history module and adds an isolated-interpreter CLI startup test (Change 0234). The actual corrected MAIN publisher then ran successfully without installing PyYAML. The permanent MAIN build used a complete unchanged CAD output under the existing exact-promotion receipt, rather than performing another CAD build. The publication receipt distinguishes the earlier CAD source `a261fafb` from renderer `75845c08`.

## 7. Conclusion and acceptance

DEV changes 0230–0232 are integrated and their required permanent checks passed. MAIN promotion #629 merged at `a261fafb30a401b7f296d4e1f81d6432351f8d32`. The permanent MAIN build and read-only Pages renderer passed. The trusted writer failed at startup; Change 0234 repaired the dependency. Corrective promotion #632 merged at `75845c08f360902e0b130b3c4b1ab6ff5f04bf3c`. The actual writer and deployment passed, and the root receipt identifies the corrected renderer. The delivery is accepted. Issue #259 is closed.

## 8. Remaining work

- A3: consolidate overlapping read-only PR render routes with equivalent checks.
- A4: improve impact selection only for proved input boundaries.
- A5: Change 0233 is a separate delivery; follow its own permanent verification and promotion.
- #10: refresh missing scheduling weights from exact profile evidence and measure comparable actual workloads.
- #348: durable latest-attempt and latest-full reporting off the PR critical path.

## 9. Exact evidence

Repository: [CBPF Catalog](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog). Accepted DEV revisions: 0230 `3b3872ff3ae1c873b04efe94e28cf999e63fef61` and evidence update `9879d60abb42bf29f8e15b590c067613a1f30f0c`; 0231 `f676d0af307055a59a8a5a27bd042897a564a078`; 0232 `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`. Promotion PR [#629](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/629).

The following appendices record actual Actions job/step metadata. Job times overlap. A skipped step or missing timestamp is not measured as a completed operation. Nested worker phases and RPC times overlap and must not be added to wall time.

## Appendix A — Candidate workflow steps

<details>
<summary>Exact run steps and measured evidence</summary>

### Earlier report-only candidate #621

[Run 50527381736, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50527381736) — source `951305958225dcc30f05f29a2ae7b448c86102c3`, success. Creation to first recorded active job: 6 s; creation to last active job completion: 223 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 217 | success |
| ci | Set up job | Allocate runner and prepare job environment | 1 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Provision the Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 205 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 1 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | 1 | success |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 2 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | — | skipped |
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
| ci | Set up Python | Provision the Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 1 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 41 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 1 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | — | skipped |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 0 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | — | skipped |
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
| pages | Record deferred rolling review | Record that exact PR CI owns the TEST preview | — | skipped |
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
| ci | Set up Python | Provision the Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 1 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 4 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 38 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | — | skipped |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 0 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | — | skipped |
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
| ci | Set up Python | Provision the Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 45 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | — | skipped |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 1 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | — | skipped |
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
| ci | Set up Python | Provision the Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 2 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 47 | success |
| ci | Retain complete full development candidate evidence | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | 2 | success |
| ci | Retain current PR verification evidence | Retain or retrieve exact run evidence or static output | 1 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 1 | success |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | 1 | success |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize runner and job result | 0 | success |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | 14 | success |
| pages-review | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages-review | Check out exact candidate renderer | Materialize exact source or selected generated inputs | 2 | success |
| pages-review | Download exact candidate CAD output | Retrieve the exact run's TEST CAD candidate | 1 | success |
| pages-review | Run actions/setup-python@v7 | Select Python runtime | 0 | success |
| pages-review | Run python -m pip install PyYAML==6.0.2 | Install declared Python dependency | 1 | success |
| pages-review | Check whether previous CAD output is needed | Determine whether prior preview files are required | 0 | success |
| pages-review | Check out accepted DEV fallback | Materialize exact source or selected generated inputs | — | skipped |
| pages-review | Check out previous preview of this review only | Materialize exact source or selected generated inputs | — | skipped |
| pages-review | Run peaceiris/actions-hugo@v3 | Install pinned static-site renderer | 1 | success |
| pages-review | Render requested TEST review | Render and verify static output from selected CAD scope | 3 | success |
| pages-review | Upload static Pages package | Retain the rendered static package for the trusted writer | 2 | success |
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
| pages | Record deferred rolling review | Record that exact PR CI owns the TEST preview | 0 | success |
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
| publish | Configure Git for the trusted writer | Configure authenticated Git access | 0 | success |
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
| ci | Set up Python | Provision the Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 1 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | — | skipped |
| ci | Run selected project items | Run selected software tests and CAD work | 43 | success |
| ci | Retain complete full development candidate evidence | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | — | skipped |
| ci | Retain current PR verification evidence | Retain or retrieve exact run evidence or static output | 0 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | — | skipped |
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
| pages | Record deferred rolling review | Record that exact PR CI owns the TEST preview | — | skipped |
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
| ci | Set up Python | Provision the Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 2 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 3 | success |
| ci | Retrieve exact promotion ancestry | Restore and validate required Git history | 1 | success |
| ci | Run selected project items | Run selected software tests and CAD work | 372 | success |
| ci | Retain complete full development candidate evidence | Retain or retrieve exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain or retrieve exact run evidence or static output | 3 | success |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | 4 | success |
| ci | Retain current PR verification evidence | Retain or retrieve exact run evidence or static output | 3 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | — | skipped |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | — | skipped |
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
| pages | Record deferred rolling review | Record that exact PR CI owns the TEST preview | — | skipped |
| pages | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages | Verify matching durable scope | Render and verify static output from selected CAD scope | 5 | success |
| pages | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages | Post Check out pull request renderer | Release action resources and credentials | 1 | success |
| pages | Complete job | Finalize runner and job result | 0 | success |
| pages-render | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | — | skipped |

</details>

## Appendix B — Permanent DEV workflow steps

<details>
<summary>Exact run steps and measured evidence</summary>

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
| build | Set up Python | Provision the Python interpreter | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 183 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Retain current host and model timing artifacts | 2 | success |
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
| pages-render | Upload static Pages package | Retain the rendered static package for the trusted writer | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 1 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 3 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Request publication of the exact render run and attempt | 2 | success |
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
| build | Set up Python | Provision the Python interpreter | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 2 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Retain current host and model timing artifacts | — | skipped |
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
| pages-render | Upload static Pages package | Retain the rendered static package for the trusted writer | 1 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 4 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Request publication of the exact render run and attempt | 1 | success |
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
| build | Set up Python | Provision the Python interpreter | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 2 | success |
| build | Run selected project items | Run selected software tests and CAD work | 287 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 1 | success |
| build | Upload current performance evidence | Retain current host and model timing artifacts | 1 | success |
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
| pages-render | Upload static Pages package | Retain the rendered static package for the trusted writer | 1 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 4 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Request publication of the exact render run and attempt | 2 | success |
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
| build | Set up Python | Provision the Python interpreter | 1 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 11 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Retain current host and model timing artifacts | — | skipped |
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
| pages-render | Upload static Pages package | Retain the rendered static package for the trusted writer | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 4 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Request publication of the exact render run and attempt | 2 | success |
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

</details>

## Appendix C — MAIN build and publication steps

<details>
<summary>Exact run steps and measured evidence</summary>

### #629 permanent MAIN build

[Run 50600990665, attempt 1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50600990665) — source `a261fafb30a401b7f296d4e1f81d6432351f8d32`, success. Creation to first recorded active job: 8 s; creation to last active job completion: 278 s (includes queue and inter-job delays).

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| build | **Job total** | Workflow job boundary | 270 | success |
| build | Set up job | Allocate runner and prepare job environment | 1 | success |
| build | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| build | Set up Python | Provision the Python interpreter | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| build | Require exact permanent source | Check immutable source and workflow identity | 1 | success |
| build | Run selected project items | Run selected software tests and CAD work | 246 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Retain current host and model timing artifacts | 1 | success |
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
| pages-render | Upload static Pages package | Retain the rendered static package for the trusted writer | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 1 | success |
| pages-render | Complete job | Finalize runner and job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 8 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Request publication of the exact render run and attempt | 2 | success |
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

</details>

## Appendix D — Measured CAD pipeline, workers, variant and operation timings

<details>
<summary>Exact run steps and measured evidence</summary>

These are the existing structured performance summaries from the exact successful CAD jobs. They contain the measured host phases, worker assignment, every variant total and the aggregate operation counts. Inclusive worker/RPC timings overlap. Per-variant detailed phases, independent expected/observed values, save/reopen and parameter edit records remain in each linked run's verification and performance artifacts.

### Before correction: #621 baseline

[Exact job 155905956628](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50527381736/job/155905956628)

Total build pipeline time: **161.84 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 10.09 |
| docker_pull | 9.56 |
| forge_wheel | 10.09 |
| docker_inspect | 0.04 |
| docker_run | 151.74 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **144.49 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `951305958225dcc30f05f29a2ae7b448c86102c3`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 131.44 | passed |
| 2 | 31 | 132.54 | 144.18 | passed |
| 3 | 26 | 132.20 | 132.01 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 37.90 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 28.55 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 26.28 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 17.69 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 17.41 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube | 17.29 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 15.43 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 12.22 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 11.63 | 0 | 0 | 0 | 8 |
| guide-rail-square | 10.87 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 10.85 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 10.10 | 0 | 0 | 0 | 0 |
| latch | 8.80 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 8.68 | 0 | 0 | 0 | 0 |
| hub75-screen | 8.66 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 8.36 | 0 | 0 | 0 | 0 |
| hub75-panel | 7.97 | 0 | 1 | 6 | 1 |
| mft-work-surface-assembly | 6.76 | 0 | 0 | 0 | 0 |
| simple-mft | 6.52 | 0 | 1 | 92 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 6.39 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 6.03 | 0 | 0 | 0 | 0 |
| wall-hook | 5.45 | 0 | 1 | 4 | 1 |
| mft-worktop-805 | 4.44 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 4.42 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 4.32 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 4.26 | 0 | 0 | 0 | 8 |
| hub75-frame-coupler-edge-tube | 4.20 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 3.89 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 3.78 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 3.44 | 0 | 1 | 12 | 1 |
| mft-rail-corner-bracket | 3.13 | 0 | 1 | 10 | 1 |
| star-knob | 2.98 | 0 | 1 | 1 | 1 |
| hub75-frame-coupler-edge | 2.84 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 2.75 | 0 | 1 | 12 | 1 |
| guide-rail-makita | 2.63 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp | 2.61 | 0 | 1 | 2 | 1 |
| wood-leddisplay-v2 | 2.47 | 0 | 0 | 0 | 11 |
| corner-bracket-chamfer | 2.42 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-center | 2.41 | 0 | 0 | 0 | 0 |
| busprint-mount | 2.32 | 0 | 1 | 12 | 1 |
| busprint-drill-template | 2.30 | 0 | 1 | 24 | 1 |
| hub75-frame-coupler-corner-right-tube | 2.29 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.25 | 0 | 1 | 8 | 1 |
| benchdog-clamp | 2.11 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 2.08 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.05 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 2.04 | 0 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 2.00 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-front | 1.96 | 0 | 1 | 6 | 1 |
| bolted-flange | 1.88 | 0 | 1 | 14 | 1 |
| hub75-frame-coupler-corner-right | 1.83 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.83 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 1.78 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 1.78 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 1.78 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.70 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 1.64 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 1.62 | 0 | 1 | 8 | 1 |
| hub75-tube-clamp-male | 1.54 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left | 1.50 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.45 | 0 | 1 | 6 | 1 |
| bracket | 1.44 | 0 | 1 | 4 | 1 |
| mft-bench-dog-installed | 1.24 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.22 | 0 | 1 | 6 | 1 |
| hinge | 1.15 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.13 | 0 | 0 | 0 | 0 |
| guide-rail | 1.08 | 0 | 0 | 0 | 0 |
| csg-cube | 0.98 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 0.91 | 0 | 0 | 0 | 1 |
| mft-rail-straight-coupler | 0.90 | 0 | 0 | 0 | 0 |
| latch-hook | 0.89 | 0 | 0 | 0 | 1 |
| mft-fence-stop-assembly | 0.87 | 0 | 0 | 0 | 0 |
| sample-plate | 0.87 | 0 | 1 | 6 | 1 |
| mft-rail-corner-insert | 0.84 | 0 | 0 | 0 | 1 |
| mft-fence-stop | 0.66 | 0 | 0 | 0 | 0 |
| vent-plate | 0.66 | 0 | 0 | 0 | 1 |
| mft-wood-rear-strip | 0.63 | 0 | 0 | 0 | 0 |
| plate | 0.62 | 0 | 1 | 8 | 1 |
| hub75-panel-basic | 0.57 | 0 | 0 | 0 | 1 |
| mft-wood-front-strip | 0.51 | 0 | 0 | 0 | 0 |
| simple-box | 0.49 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.47 | 0 | 1 | 2 | 1 |
| mft-fence-stop-screw | 0.40 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.32 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 232.85 |
| snapshot | 202 | 0 | 58.25 |
| measure_save | 84 | 0 | 42.76 |
| export_stl | 36 | 0 | 20.15 |
| drawing_artifacts | 4 | 0 | 8.75 |
| baseline_parameter_verification | 81 | 0 | 6.16 |
| load_model | 84 | 0 | 5.61 |
| build_document_reset | 84 | 0 | 2.00 |
| export_step | 84 | 0 | 0.58 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 24.28 |
| file.export | 120 | 20.70 |
| model.faces | 67 | 6.00 |
| file.new | 84 | 1.39 |
| view.pick | 24 | 0.52 |
| appearance.list | 375 | 0.36 |
| parameters.list | 246 | 0.33 |
| document.revision | 168 | 0.32 |
| component.list | 108 | 0.12 |
| assembly.mass_properties | 45 | 0.10 |
| document.inspect | 84 | 0.07 |
| config.activate | 4 | 0.04 |
| explode.show | 24 | 0.03 |
| material.inspect | 22 | 0.02 |
| explode.list | 12 | 0.01 |
| sheet.flat_pattern | 4 | 0.01 |
| config.table | 2 | 0.00 |
| joint.inspect | 1 | 0.00 |

CPU: AMD EPYC 9V74 80-Core Processor; affinity: 4; CPU limit: max 100000.

### 0230 ordinary DEV baseline

[Exact job 156115803690](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594625949/job/156115803690)

Total build pipeline time: **137.50 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 8.94 |
| docker_pull | 7.97 |
| forge_wheel | 8.93 |
| docker_inspect | 0.03 |
| docker_run | 128.56 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **121.86 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `3b3872ff3ae1c873b04efe94e28cf999e63fef61`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 106.81 | passed |
| 2 | 31 | 132.54 | 121.58 | passed |
| 3 | 26 | 132.20 | 109.36 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 30.11 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 25.54 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 22.63 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 15.47 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 14.71 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 12.90 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 12.25 | 0 | 1 | 1 | 1 |
| wood-leddisplay-v2-detailed | 11.00 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 9.77 | 0 | 0 | 0 | 8 |
| guide-rail-square | 9.52 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 8.22 | 0 | 0 | 0 | 0 |
| hub75-screen | 8.10 | 0 | 0 | 0 | 0 |
| latch | 7.36 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 7.26 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 6.90 | 0 | 0 | 0 | 0 |
| hub75-panel | 6.53 | 0 | 1 | 6 | 1 |
| mft-work-surface-assembly | 5.98 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 5.72 | 0 | 0 | 0 | 0 |
| simple-mft | 5.66 | 0 | 1 | 92 | 1 |
| guide-rail-square-base | 5.22 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 4.29 | 0 | 0 | 0 | 0 |
| wall-hook | 4.01 | 0 | 1 | 4 | 1 |
| hub75-frame-coupler-edge-tube | 3.92 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 3.77 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 3.68 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 3.42 | 0 | 0 | 0 | 0 |
| star-knob | 3.14 | 0 | 1 | 1 | 1 |
| busprint-mount-assembly | 3.03 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 2.93 | 0 | 1 | 12 | 1 |
| mft-cross-rail-259-5 | 2.92 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 2.84 | 0 | 0 | 0 | 8 |
| mft-rail-corner-assembly | 2.60 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 2.43 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 2.42 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 2.23 | 0 | 1 | 24 | 1 |
| mounting-rail-m8 | 2.21 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 2.16 | 0 | 1 | 10 | 1 |
| busprint-drill-template-left | 2.15 | 0 | 1 | 12 | 1 |
| hub75-tube-clamp | 2.12 | 0 | 1 | 2 | 1 |
| wood-leddisplay-v2 | 2.07 | 0 | 0 | 0 | 11 |
| corner-bracket | 1.96 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-corner-right-tube | 1.92 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.75 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.69 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 1.68 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 1.68 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 1.68 | 0 | 1 | 8 | 1 |
| guide-rail-makita | 1.67 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 1.67 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 1.60 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 1.57 | 0 | 1 | 8 | 1 |
| benchdog-clamp | 1.56 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.54 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left-tube | 1.54 | 0 | 0 | 0 | 0 |
| bolted-flange | 1.52 | 0 | 1 | 14 | 1 |
| mft-rail-support-bracket | 1.34 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.33 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 1.32 | 0 | 0 | 0 | 0 |
| bracket | 1.31 | 0 | 1 | 4 | 1 |
| mft-bench-dog-installed | 1.27 | 0 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 1.23 | 0 | 1 | 6 | 1 |
| guide-rail | 1.22 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.15 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-rear | 1.02 | 0 | 1 | 6 | 1 |
| busprint-mount | 0.98 | 0 | 1 | 12 | 1 |
| sheet-metal-bracket | 0.96 | 0 | 0 | 0 | 0 |
| hinge | 0.96 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.85 | 0 | 0 | 0 | 0 |
| csg-cube | 0.83 | 0 | 0 | 0 | 0 |
| sample-plate | 0.72 | 0 | 1 | 6 | 1 |
| mft-rail-corner-insert | 0.72 | 0 | 0 | 0 | 1 |
| plastic-enclosure | 0.68 | 0 | 0 | 0 | 1 |
| latch-hook | 0.63 | 0 | 0 | 0 | 1 |
| simple-box | 0.61 | 0 | 0 | 0 | 0 |
| plate | 0.54 | 0 | 1 | 8 | 1 |
| mft-rail-straight-coupler | 0.49 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.45 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.43 | 0 | 0 | 0 | 0 |
| vent-plate | 0.43 | 0 | 0 | 0 | 1 |
| mft-wood-front-strip | 0.40 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.39 | 0 | 1 | 2 | 1 |
| mft-fence-stop-assembly | 0.37 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.34 | 0 | 0 | 0 | 1 |
| mft-fence-stop-screw | 0.29 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 195.61 |
| snapshot | 202 | 0 | 47.57 |
| measure_save | 84 | 0 | 35.55 |
| export_stl | 36 | 0 | 16.17 |
| drawing_artifacts | 4 | 0 | 5.86 |
| baseline_parameter_verification | 81 | 0 | 4.69 |
| load_model | 84 | 0 | 4.22 |
| build_document_reset | 84 | 0 | 1.84 |
| export_step | 84 | 0 | 0.56 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 20.38 |
| file.export | 120 | 16.71 |
| model.faces | 67 | 4.47 |
| file.new | 84 | 1.32 |
| view.pick | 24 | 0.38 |
| document.revision | 168 | 0.29 |
| parameters.list | 246 | 0.29 |
| appearance.list | 375 | 0.29 |
| assembly.mass_properties | 45 | 0.13 |
| component.list | 108 | 0.11 |
| document.inspect | 84 | 0.05 |
| config.activate | 4 | 0.04 |
| explode.show | 24 | 0.02 |
| material.inspect | 22 | 0.01 |
| explode.list | 12 | 0.01 |
| sheet.flat_pattern | 4 | 0.00 |
| config.table | 2 | 0.00 |
| joint.inspect | 1 | 0.00 |

CPU: AMD EPYC 9V45 96-Core Processor; affinity: 4; CPU limit: max 100000.

### 0230 independent full DEV

[Exact job 156115930255](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594666924/job/156115930255)

Total build pipeline time: **364.87 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.93 |
| docker_pull | 7.96 |
| forge_wheel | 9.93 |
| docker_inspect | 0.03 |
| docker_run | 354.93 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **348.38 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **84**.

Source: `3b3872ff3ae1c873b04efe94e28cf999e63fef61`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.32 | 266.36 | passed |
| 2 | 28 | 432.60 | 301.62 | passed |
| 3 | 30 | 432.34 | 348.05 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 77.60 | 5 | 3 | 195 | 39 |
| wood-leddisplay-v1-detailed | 66.04 | 24 | 0 | 0 | 80 |
| guide-rail-square | 43.52 | 5 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 39.20 | 28 | 0 | 0 | 211 |
| mft-rail-corner-assembly | 38.25 | 3 | 0 | 0 | 13 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 32.44 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 30.90 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 28.72 | 28 | 0 | 0 | 248 |
| hub75-display-frame-2panel-tube | 25.46 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 23.74 | 24 | 0 | 0 | 111 |
| mounting-rail-m8 | 22.76 | 28 | 0 | 0 | 34 |
| hub75-display-frame-2panel-tube-dovetail | 20.77 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 18.74 | 3 | 0 | 0 | 0 |
| star-knob-luxury | 18.50 | 0 | 1 | 1 | 1 |
| wall-hook | 18.47 | 11 | 11 | 44 | 13 |
| corner-bracket | 17.71 | 14 | 20 | 140 | 16 |
| plastic-enclosure-pi | 17.67 | 7 | 0 | 0 | 0 |
| mft-fence-assembly | 15.39 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 14.50 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 13.54 | 9 | 0 | 0 | 19 |
| latch | 12.49 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 11.95 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 11.94 | 14 | 20 | 140 | 16 |
| hub75-screen-2panel | 11.92 | 0 | 0 | 0 | 0 |
| star-knob | 11.59 | 12 | 13 | 13 | 25 |
| mft-rail-corner-bracket | 11.57 | 9 | 10 | 100 | 19 |
| hub75-panel | 10.44 | 0 | 2 | 12 | 2 |
| benchdog-clamp | 10.37 | 8 | 0 | 0 | 2 |
| hub75-screen | 10.29 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 10.28 | 13 | 18 | 129 | 15 |
| hub75-frame-coupler-edge-tube-receiver | 10.16 | 3 | 0 | 0 | 0 |
| simple-mft | 10.14 | 0 | 2 | 184 | 5 |
| flex-bench-dog | 9.57 | 15 | 12 | 116 | 0 |
| sheet-metal-bracket | 9.11 | 20 | 0 | 0 | 1 |
| mft-rail-support-bracket | 8.96 | 14 | 0 | 0 | 0 |
| guide-rail-square-jaw | 8.86 | 2 | 0 | 0 | 0 |
| busprint-mount-assembly | 8.62 | 0 | 0 | 0 | 0 |
| sample-plate | 8.44 | 5 | 6 | 36 | 6 |
| hub75-frame-coupler-edge-tube | 7.99 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 7.78 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 7.64 | 3 | 0 | 0 | 0 |
| bolted-flange | 7.57 | 16 | 17 | 266 | 17 |
| mft-worktop-805 | 7.56 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 7.48 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 5.39 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-corner-right-tube-receiver | 5.22 | 3 | 0 | 0 | 0 |
| busprint-drill-template | 5.11 | 2 | 7 | 144 | 4 |
| hub75-frame-coupler-center | 4.79 | 3 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 4.66 | 4 | 11 | 46 | 6 |
| busprint-drill-template-left | 4.19 | 2 | 7 | 72 | 4 |
| hub75-tube-clamp | 4.17 | 4 | 5 | 10 | 5 |
| hub75-frame-coupler-corner-left-tube-receiver | 3.80 | 3 | 0 | 0 | 0 |
| mft-support-rail-1000 | 3.68 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube | 3.66 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 3.58 | 3 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 3.34 | 2 | 0 | 0 | 5 |
| mft-wood-guide-stop-front | 3.32 | 0 | 1 | 6 | 1 |
| vent-plate | 3.29 | 16 | 0 | 0 | 33 |
| mft-rail-corner-insert | 3.27 | 8 | 0 | 0 | 17 |
| hub75-frame-coupler-corner-left | 3.12 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 2.92 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 2.84 | 4 | 5 | 10 | 5 |
| plate | 2.76 | 10 | 11 | 88 | 11 |
| csg-cube | 2.66 | 2 | 0 | 0 | 0 |
| guide-rail-makita | 2.55 | 3 | 0 | 0 | 3 |
| bracket | 2.51 | 9 | 10 | 40 | 10 |
| mft-cross-rail-259-5 | 2.26 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.76 | 4 | 11 | 46 | 6 |
| guide-rail | 1.66 | 3 | 0 | 0 | 3 |
| mft-wood-guide-stop-rear | 1.64 | 0 | 1 | 6 | 1 |
| busprint-mount | 1.62 | 0 | 2 | 24 | 2 |
| mft-bench-dog-installed | 1.60 | 0 | 0 | 0 | 0 |
| hinge | 1.15 | 0 | 0 | 0 | 0 |
| latch-hook | 1.01 | 0 | 0 | 0 | 1 |
| mft-wood-rear-strip | 0.81 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.72 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.71 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.63 | 3 | 4 | 8 | 4 |
| mft-fence-stop | 0.61 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.51 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.42 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.28 | 0 | 0 | 0 | 0 |
| simple-box | 0.23 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.23 | 0 | 0 | 0 | 1 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 252.66 |
| parameter_verification | 81 | 0 | 244.47 |
| focused_model_checks | 35 | 0 | 219.84 |
| parameter_edit | 416 | 0 | 146.42 |
| reference_verification | 24 | 0 | 75.44 |
| edited_assembly_save_reopen | 33 | 0 | 74.59 |
| reference_compare | 35 | 0 | 64.84 |
| measure_save | 84 | 0 | 45.97 |
| export_stl | 36 | 0 | 19.95 |
| verify_document_reset_open | 160 | 0 | 17.65 |
| drawing_artifacts | 4 | 0 | 8.55 |
| load_model | 84 | 0 | 5.43 |
| snapshot | 16 | 0 | 5.19 |
| reference_import | 25 | 0 | 3.62 |
| build_document_reset | 84 | 0 | 2.24 |
| reference_document_reset_open | 24 | 0 | 1.41 |
| export_step | 84 | 0 | 0.88 |
| reference_profile | 4 | 0 | 0.61 |
| joint_motion | 1 | 0 | 0.26 |
| reference_profile_correction | 2 | 0 | 0.04 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 416 | 146.41 |
| inspect.interference | 211 | 126.43 |
| inspect.compare | 37 | 84.72 |
| model.faces | 1019 | 33.90 |
| doc.open | 237 | 30.50 |
| file.insert_step | 29 | 22.43 |
| file.export | 120 | 20.82 |
| appearance.list | 4224 | 5.01 |
| file.new | 321 | 4.66 |
| view.pick | 217 | 4.52 |
| parameters.list | 1554 | 2.81 |
| document.revision | 642 | 1.49 |
| config.rule | 4 | 1.23 |
| model.edges | 94 | 1.02 |
| assembly.mass_properties | 281 | 0.98 |
| component.list | 546 | 0.89 |
| document.inspect | 321 | 0.32 |
| sheet.flat_pattern | 47 | 0.22 |
| config.table | 53 | 0.14 |
| config.activate | 8 | 0.07 |
| material.inspect | 70 | 0.06 |
| timeline.inspect | 42 | 0.06 |
| explode.show | 36 | 0.05 |
| explode.list | 18 | 0.02 |
| assembly.bom | 15 | 0.02 |
| solid.move | 1 | 0.01 |
| joint.inspect | 9 | 0.01 |
| joint.drive | 6 | 0.01 |
| sheet.rules | 2 | 0.00 |

CPU: Intel(R) Xeon(R) 6973P-C; affinity: 4; CPU limit: max 100000.

### 0231 candidate: one Simple Box

[Exact job 156120079488](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596006548/job/156120079488)

Total build pipeline time: **15.62 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 11.85 |
| docker_pull | 8.66 |
| forge_wheel | 11.85 |
| docker_inspect | 0.03 |
| docker_run | 3.78 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **0.98 s**; status: **passed**; workers: **1**; SolidCraft process starts: **1**; variants: **1**.

Source: `67fec58182d360090745a283eea75e257c575ad5`

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-box | 0.98 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| snapshot | 2 | 0 | 0.27 |
| measure_save | 1 | 0 | 0.10 |
| load_model | 1 | 0 | 0.08 |
| execute_model | 1 | 0 | 0.02 |
| build_document_reset | 1 | 0 | 0.00 |
| export_stl | 1 | 0 | 0.00 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| file.export | 2 | 0.00 |
| document.revision | 2 | 0.00 |
| file.new | 1 | 0.00 |
| parameters.list | 1 | 0.00 |
| document.inspect | 1 | 0.00 |
| component.list | 1 | 0.00 |

CPU: Intel(R) Xeon(R) 6975P-C; affinity: 4; CPU limit: max 100000.

</details>

## Additional full-catalog performance evidence

<details>
<summary>Exact run steps and measured evidence</summary>

All elapsed times below are measured by the existing build instrumentation; summed model durations are not wall-clock durations.

### Change 0231 DEV baseline

[Exact job 156120954210](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596284683/job/156120954210)

Total build pipeline time: **211.45 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 12.07 |
| docker_pull | 10.05 |
| forge_wheel | 12.07 |
| docker_inspect | 0.05 |
| docker_run | 199.37 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **193.37 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `f676d0af307055a59a8a5a27bd042897a564a078`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 173.60 | passed |
| 2 | 31 | 132.54 | 193.00 | passed |
| 3 | 26 | 132.20 | 178.18 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 49.75 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 38.69 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 33.93 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 24.45 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 23.86 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube | 22.56 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 20.00 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1-detailed | 15.66 | 0 | 0 | 0 | 8 |
| wood-leddisplay-v2-detailed | 15.50 | 0 | 0 | 0 | 11 |
| guide-rail-square | 15.17 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 13.68 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 13.64 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 13.01 | 0 | 0 | 0 | 0 |
| latch | 12.17 | 0 | 0 | 0 | 0 |
| hub75-screen | 11.63 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 11.33 | 0 | 0 | 0 | 0 |
| hub75-panel | 10.56 | 0 | 1 | 6 | 1 |
| mft-work-surface-assembly | 8.88 | 0 | 0 | 0 | 0 |
| simple-mft | 8.79 | 0 | 1 | 92 | 1 |
| wall-hook | 8.02 | 0 | 1 | 4 | 1 |
| guide-rail-square-base | 7.94 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 7.83 | 0 | 0 | 0 | 0 |
| star-knob | 6.21 | 0 | 1 | 1 | 1 |
| mft-worktop-805 | 6.09 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 5.91 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 5.81 | 0 | 0 | 0 | 8 |
| guide-rail-square-jaw | 5.68 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 5.37 | 0 | 1 | 12 | 1 |
| hub75-frame-coupler-edge-tube | 5.13 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 5.03 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.39 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 3.99 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 3.87 | 0 | 1 | 10 | 1 |
| hub75-frame-coupler-corner-right-tube | 3.38 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 3.33 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 3.28 | 0 | 1 | 12 | 1 |
| wood-leddisplay-v2 | 3.27 | 0 | 0 | 0 | 11 |
| busprint-drill-template | 3.18 | 0 | 1 | 24 | 1 |
| hub75-tube-clamp | 3.11 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-center | 3.08 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 3.03 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 3.02 | 0 | 1 | 8 | 1 |
| guide-rail-makita | 2.85 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 2.84 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.83 | 0 | 1 | 8 | 1 |
| plastic-enclosure-pi | 2.81 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 2.66 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 2.54 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 2.53 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-right-tube-receiver | 2.43 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 2.34 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 2.32 | 0 | 1 | 8 | 1 |
| mounting-rail-m8-short-length-driven-qualification | 2.29 | 0 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 2.28 | 0 | 1 | 6 | 1 |
| mft-rail-support-bracket | 2.18 | 0 | 0 | 0 | 0 |
| bolted-flange | 2.14 | 0 | 1 | 14 | 1 |
| hub75-frame-coupler-corner-left-tube-receiver | 2.10 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 2.07 | 0 | 1 | 6 | 1 |
| bracket | 2.04 | 0 | 1 | 4 | 1 |
| hinge | 1.96 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.92 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left | 1.90 | 0 | 0 | 0 | 0 |
| csg-cube | 1.86 | 0 | 0 | 0 | 0 |
| busprint-mount | 1.81 | 0 | 1 | 12 | 1 |
| sheet-metal-bracket | 1.67 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.64 | 0 | 1 | 6 | 1 |
| mft-bench-dog-installed | 1.63 | 0 | 0 | 0 | 0 |
| guide-rail | 1.51 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 1.45 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 1.18 | 0 | 0 | 0 | 1 |
| sample-plate | 1.16 | 0 | 1 | 6 | 1 |
| mft-rail-straight-coupler | 1.09 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 1.07 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 1.04 | 0 | 0 | 0 | 1 |
| latch-hook | 0.96 | 0 | 0 | 0 | 1 |
| mft-fence-stop-assembly | 0.89 | 0 | 0 | 0 | 0 |
| plate | 0.82 | 0 | 1 | 8 | 1 |
| simple-box | 0.79 | 0 | 0 | 0 | 0 |
| vent-plate | 0.78 | 0 | 0 | 0 | 1 |
| hub75-frame-tube-10mm | 0.76 | 0 | 1 | 2 | 1 |
| mft-wood-front-strip | 0.61 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.56 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.49 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.48 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 304.22 |
| snapshot | 202 | 0 | 78.25 |
| measure_save | 84 | 0 | 58.07 |
| export_stl | 36 | 0 | 29.42 |
| drawing_artifacts | 4 | 0 | 12.70 |
| baseline_parameter_verification | 81 | 0 | 8.73 |
| load_model | 84 | 0 | 7.31 |
| build_document_reset | 84 | 0 | 2.59 |
| export_step | 84 | 0 | 0.84 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 33.65 |
| file.export | 120 | 30.23 |
| model.faces | 67 | 8.83 |
| file.new | 84 | 1.85 |
| view.pick | 24 | 0.73 |
| appearance.list | 375 | 0.46 |
| parameters.list | 246 | 0.43 |
| document.revision | 168 | 0.40 |
| component.list | 108 | 0.15 |
| assembly.mass_properties | 45 | 0.13 |
| document.inspect | 84 | 0.08 |
| config.activate | 4 | 0.04 |
| explode.show | 24 | 0.03 |
| material.inspect | 22 | 0.02 |
| explode.list | 12 | 0.02 |
| sheet.flat_pattern | 4 | 0.01 |
| config.table | 2 | 0.00 |
| joint.inspect | 1 | 0.00 |

CPU: AMD EPYC 9V74 80-Core Processor; affinity: 4; CPU limit: max 100000.

### Change 0231 DEV independent full

[Exact job 156121000307](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50596299633/job/156121000307)

Total build pipeline time: **278.02 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 8.88 |
| docker_pull | 7.89 |
| forge_wheel | 8.88 |
| docker_inspect | 0.03 |
| docker_run | 269.13 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **262.43 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **84**.

Source: `f676d0af307055a59a8a5a27bd042897a564a078`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.32 | 202.92 | passed |
| 2 | 28 | 432.60 | 227.40 | passed |
| 3 | 30 | 432.34 | 262.17 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 59.77 | 5 | 3 | 195 | 39 |
| wood-leddisplay-v1-detailed | 51.49 | 24 | 0 | 0 | 80 |
| guide-rail-square | 32.26 | 5 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 29.18 | 28 | 0 | 0 | 211 |
| mft-rail-corner-assembly | 28.11 | 3 | 0 | 0 | 13 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 24.42 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 23.03 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 21.17 | 28 | 0 | 0 | 248 |
| wood-leddisplay-v1 | 17.81 | 24 | 0 | 0 | 111 |
| hub75-display-frame-2panel-tube | 17.26 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 16.66 | 28 | 0 | 0 | 34 |
| hub75-display-frame-2panel-tube-dovetail | 15.93 | 0 | 0 | 0 | 0 |
| wall-hook | 14.80 | 11 | 11 | 44 | 13 |
| star-knob-luxury | 14.64 | 0 | 1 | 1 | 1 |
| plastic-enclosure-pi | 13.69 | 7 | 0 | 0 | 0 |
| guide-rail-square-base | 13.37 | 3 | 0 | 0 | 0 |
| corner-bracket | 13.10 | 14 | 20 | 140 | 16 |
| mft-fence-assembly | 12.21 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 10.66 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 10.61 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 10.33 | 9 | 0 | 0 | 19 |
| star-knob | 9.96 | 12 | 13 | 13 | 25 |
| hub75-screen-2panel | 9.39 | 0 | 0 | 0 | 0 |
| latch | 9.23 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 8.99 | 9 | 10 | 100 | 19 |
| corner-bracket-chamfer | 8.69 | 14 | 20 | 140 | 16 |
| corner-bracket-sharp | 8.38 | 13 | 18 | 129 | 15 |
| simple-mft | 8.03 | 0 | 2 | 184 | 5 |
| sheet-metal-bracket | 7.93 | 20 | 0 | 0 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 7.88 | 3 | 0 | 0 | 0 |
| hub75-screen | 7.69 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 7.60 | 8 | 0 | 0 | 2 |
| mft-rail-support-bracket | 7.13 | 14 | 0 | 0 | 0 |
| hub75-panel | 7.08 | 0 | 2 | 12 | 2 |
| busprint-mount-assembly | 6.91 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 6.65 | 2 | 0 | 0 | 0 |
| flex-bench-dog | 6.38 | 15 | 12 | 116 | 0 |
| hub75-frame-coupler-edge-tube | 6.02 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 5.79 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 5.67 | 0 | 0 | 0 | 0 |
| sample-plate | 5.22 | 5 | 6 | 36 | 6 |
| bolted-flange | 5.21 | 16 | 17 | 266 | 17 |
| hub75-frame-coupler-edge | 5.09 | 3 | 0 | 0 | 0 |
| mft-work-surface-assembly | 4.34 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 4.22 | 2 | 7 | 72 | 4 |
| busprint-mount-right-clamp | 3.85 | 4 | 11 | 46 | 6 |
| hub75-frame-coupler-corner-right-tube-receiver | 3.85 | 3 | 0 | 0 | 0 |
| busprint-drill-template | 3.61 | 2 | 7 | 144 | 4 |
| hub75-tube-clamp | 3.58 | 4 | 5 | 10 | 5 |
| busprint-drill-template-left | 3.43 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-center | 3.35 | 3 | 0 | 0 | 0 |
| vent-plate | 3.26 | 16 | 0 | 0 | 33 |
| hub75-frame-coupler-corner-left | 3.12 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 3.03 | 3 | 0 | 0 | 0 |
| mft-support-rail-1000 | 2.91 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 2.73 | 2 | 0 | 0 | 5 |
| hub75-frame-coupler-corner-right-tube | 2.72 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 2.68 | 3 | 0 | 0 | 0 |
| mft-rail-corner-insert | 2.37 | 8 | 0 | 0 | 17 |
| hub75-frame-coupler-corner-left-tube | 2.16 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 1.98 | 3 | 0 | 0 | 3 |
| bracket | 1.89 | 9 | 10 | 40 | 10 |
| csg-cube | 1.81 | 2 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 1.75 | 0 | 0 | 0 | 0 |
| plate | 1.75 | 10 | 11 | 88 | 11 |
| mft-wood-guide-stop-front | 1.60 | 0 | 1 | 6 | 1 |
| hub75-tube-clamp-male | 1.59 | 4 | 5 | 10 | 5 |
| busprint-mount-left-clamp | 1.59 | 4 | 11 | 46 | 6 |
| guide-rail | 1.23 | 3 | 0 | 0 | 3 |
| mft-wood-guide-stop-rear | 1.05 | 0 | 1 | 6 | 1 |
| mft-fence-stop-assembly | 1.05 | 0 | 0 | 0 | 0 |
| hinge | 1.00 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 0.97 | 0 | 0 | 0 | 0 |
| latch-hook | 0.85 | 0 | 0 | 0 | 1 |
| busprint-mount | 0.85 | 0 | 2 | 24 | 2 |
| mft-wood-rear-strip | 0.66 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.64 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.54 | 3 | 4 | 8 | 4 |
| mft-rail-straight-coupler | 0.50 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.49 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.48 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.24 | 0 | 0 | 0 | 0 |
| simple-box | 0.19 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.14 | 0 | 0 | 0 | 1 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 188.16 |
| parameter_verification | 81 | 0 | 186.42 |
| focused_model_checks | 35 | 0 | 166.07 |
| parameter_edit | 416 | 0 | 106.60 |
| edited_assembly_save_reopen | 33 | 0 | 60.30 |
| reference_verification | 24 | 0 | 56.38 |
| reference_compare | 35 | 0 | 48.68 |
| measure_save | 84 | 0 | 36.33 |
| export_stl | 36 | 0 | 14.75 |
| verify_document_reset_open | 160 | 0 | 14.42 |
| drawing_artifacts | 4 | 0 | 6.22 |
| load_model | 84 | 0 | 4.90 |
| snapshot | 16 | 0 | 3.70 |
| reference_import | 25 | 0 | 2.59 |
| build_document_reset | 84 | 0 | 1.98 |
| reference_document_reset_open | 24 | 0 | 0.92 |
| export_step | 84 | 0 | 0.82 |
| reference_profile | 4 | 0 | 0.33 |
| joint_motion | 1 | 0 | 0.24 |
| reference_profile_correction | 2 | 0 | 0.02 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 416 | 106.60 |
| inspect.interference | 211 | 95.35 |
| inspect.compare | 37 | 63.20 |
| model.faces | 1019 | 25.55 |
| doc.open | 237 | 24.72 |
| file.insert_step | 29 | 16.77 |
| file.export | 120 | 15.54 |
| file.new | 321 | 4.19 |
| view.pick | 217 | 3.08 |
| appearance.list | 4224 | 3.03 |
| parameters.list | 1554 | 2.05 |
| document.revision | 642 | 1.13 |
| assembly.mass_properties | 281 | 0.77 |
| model.edges | 94 | 0.70 |
| config.rule | 4 | 0.67 |
| component.list | 546 | 0.59 |
| document.inspect | 321 | 0.24 |
| sheet.flat_pattern | 47 | 0.14 |
| config.table | 53 | 0.09 |
| material.inspect | 70 | 0.06 |
| config.activate | 8 | 0.04 |
| timeline.inspect | 42 | 0.03 |
| explode.show | 36 | 0.03 |
| assembly.bom | 15 | 0.02 |
| explode.list | 18 | 0.01 |
| joint.inspect | 9 | 0.01 |
| joint.drive | 6 | 0.00 |
| solid.move | 1 | 0.00 |
| sheet.rules | 2 | 0.00 |

CPU: AMD EPYC 9V45 96-Core Processor; affinity: 4; CPU limit: max 100000.

### Promotion #629 full

[Exact job 156133089704](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50600173025/job/156133089704)

Total build pipeline time: **334.35 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 12.24 |
| docker_pull | 9.04 |
| forge_wheel | 12.24 |
| docker_inspect | 0.03 |
| docker_run | 322.10 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **319.11 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **84**.

Source: `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.32 | 256.46 | passed |
| 2 | 28 | 432.60 | 278.92 | passed |
| 3 | 30 | 432.34 | 318.81 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 80.40 | 5 | 3 | 195 | 39 |
| wood-leddisplay-v1-detailed | 59.51 | 24 | 0 | 0 | 80 |
| guide-rail-square | 37.72 | 5 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 34.71 | 3 | 0 | 0 | 13 |
| wood-leddisplay-v2-detailed | 34.24 | 28 | 0 | 0 | 211 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 28.66 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 28.28 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 26.83 | 28 | 0 | 0 | 248 |
| hub75-display-frame-2panel-tube | 23.35 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 21.57 | 24 | 0 | 0 | 111 |
| mounting-rail-m8 | 20.58 | 28 | 0 | 0 | 34 |
| hub75-display-frame-2panel-tube-dovetail | 19.63 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 18.72 | 0 | 1 | 1 | 1 |
| wall-hook | 18.23 | 11 | 11 | 44 | 13 |
| plastic-enclosure-pi | 17.10 | 7 | 0 | 0 | 0 |
| guide-rail-square-base | 16.50 | 3 | 0 | 0 | 0 |
| corner-bracket | 15.71 | 14 | 20 | 140 | 16 |
| mft-fence-assembly | 14.83 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 13.94 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 13.08 | 0 | 0 | 0 | 0 |
| star-knob | 12.39 | 12 | 13 | 13 | 25 |
| plastic-enclosure | 11.60 | 9 | 0 | 0 | 19 |
| latch | 11.41 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 11.10 | 14 | 20 | 140 | 16 |
| mft-rail-corner-bracket | 10.91 | 9 | 10 | 100 | 19 |
| hub75-screen-2panel | 10.68 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 9.89 | 13 | 18 | 129 | 15 |
| sheet-metal-bracket | 9.78 | 20 | 0 | 0 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 9.72 | 3 | 0 | 0 | 0 |
| benchdog-clamp | 9.17 | 8 | 0 | 0 | 2 |
| simple-mft | 9.09 | 0 | 2 | 184 | 5 |
| hub75-panel | 9.06 | 0 | 2 | 12 | 2 |
| hub75-screen | 8.77 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 8.52 | 15 | 12 | 116 | 0 |
| mft-rail-support-bracket | 8.49 | 14 | 0 | 0 | 0 |
| guide-rail-square-jaw | 8.29 | 2 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 7.97 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 7.90 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 7.40 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 6.75 | 3 | 0 | 0 | 0 |
| mft-worktop-805 | 6.74 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 6.05 | 0 | 0 | 0 | 0 |
| sample-plate | 5.83 | 5 | 6 | 36 | 6 |
| bolted-flange | 5.12 | 16 | 17 | 266 | 17 |
| hub75-frame-coupler-corner-right-tube-receiver | 5.09 | 3 | 0 | 0 | 0 |
| hub75-tube-clamp | 4.88 | 4 | 5 | 10 | 5 |
| busprint-drill-template | 4.60 | 2 | 7 | 144 | 4 |
| busprint-drill-template-right | 4.51 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-center | 4.50 | 3 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 4.49 | 4 | 11 | 46 | 6 |
| hub75-frame-coupler-corner-right | 3.86 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube | 3.82 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 3.78 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 3.74 | 3 | 0 | 0 | 0 |
| mft-rail-corner-insert | 3.68 | 8 | 0 | 0 | 17 |
| mft-support-rail-1000 | 3.44 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 3.41 | 2 | 7 | 72 | 4 |
| mounting-rail-m8-short-length-driven-qualification | 3.33 | 2 | 0 | 0 | 5 |
| vent-plate | 3.28 | 16 | 0 | 0 | 33 |
| hub75-frame-coupler-corner-left-tube | 3.03 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 2.69 | 4 | 5 | 10 | 5 |
| guide-rail-makita | 2.50 | 3 | 0 | 0 | 3 |
| bracket | 2.26 | 9 | 10 | 40 | 10 |
| mft-wood-guide-stop-front | 2.23 | 0 | 1 | 6 | 1 |
| csg-cube | 2.22 | 2 | 0 | 0 | 0 |
| plate | 2.19 | 10 | 11 | 88 | 11 |
| mft-cross-rail-259-5 | 2.05 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 2.04 | 4 | 11 | 46 | 6 |
| busprint-mount | 1.79 | 0 | 2 | 24 | 2 |
| hinge | 1.74 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.62 | 0 | 1 | 6 | 1 |
| guide-rail | 1.53 | 3 | 0 | 0 | 3 |
| latch-hook | 1.26 | 0 | 0 | 0 | 1 |
| mft-bench-dog-installed | 1.20 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 1.16 | 3 | 4 | 8 | 4 |
| mft-fence-stop-assembly | 0.90 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.87 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.76 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.64 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.62 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.59 | 0 | 0 | 0 | 0 |
| simple-box | 0.56 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.35 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.33 | 0 | 0 | 0 | 1 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 218.41 |
| parameter_verification | 81 | 0 | 215.62 |
| focused_model_checks | 35 | 0 | 192.64 |
| parameter_edit | 416 | 0 | 126.28 |
| reference_verification | 24 | 0 | 66.26 |
| edited_assembly_save_reopen | 33 | 0 | 63.89 |
| reference_compare | 35 | 0 | 57.54 |
| snapshot | 202 | 0 | 56.80 |
| measure_save | 84 | 0 | 40.22 |
| export_stl | 36 | 0 | 17.08 |
| verify_document_reset_open | 160 | 0 | 14.69 |
| drawing_artifacts | 4 | 0 | 7.60 |
| load_model | 84 | 0 | 4.80 |
| reference_import | 25 | 0 | 2.80 |
| build_document_reset | 84 | 0 | 2.00 |
| reference_document_reset_open | 24 | 0 | 1.01 |
| export_step | 84 | 0 | 0.73 |
| reference_profile | 4 | 0 | 0.41 |
| joint_motion | 1 | 0 | 0.28 |
| reference_profile_correction | 2 | 0 | 0.06 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 416 | 126.27 |
| inspect.interference | 211 | 114.27 |
| inspect.compare | 37 | 75.84 |
| model.faces | 1019 | 29.54 |
| doc.open | 237 | 23.31 |
| file.insert_step | 29 | 19.74 |
| file.export | 120 | 17.79 |
| appearance.list | 4224 | 4.53 |
| file.new | 321 | 4.07 |
| view.pick | 217 | 3.58 |
| parameters.list | 1554 | 2.33 |
| document.revision | 642 | 1.21 |
| model.edges | 94 | 1.16 |
| assembly.mass_properties | 281 | 0.86 |
| config.rule | 4 | 0.80 |
| component.list | 546 | 0.74 |
| document.inspect | 321 | 0.29 |
| sheet.flat_pattern | 47 | 0.16 |
| config.table | 53 | 0.10 |
| material.inspect | 70 | 0.06 |
| config.activate | 8 | 0.06 |
| timeline.inspect | 42 | 0.05 |
| explode.show | 36 | 0.05 |
| assembly.bom | 15 | 0.03 |
| explode.list | 18 | 0.03 |
| joint.inspect | 9 | 0.01 |
| joint.drive | 6 | 0.01 |
| solid.move | 1 | 0.00 |
| sheet.rules | 2 | 0.00 |

CPU: Intel(R) Xeon(R) 6975P-C; affinity: 4; CPU limit: max 100000.

### MAIN after #629 baseline

[Exact job 156135647499](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50600990665/job/156135647499)

Total build pipeline time: **164.50 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.68 |
| docker_pull | 7.18 |
| forge_wheel | 9.68 |
| docker_inspect | 0.04 |
| docker_run | 154.81 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **148.48 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `a261fafb30a401b7f296d4e1f81d6432351f8d32`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 134.25 | passed |
| 2 | 31 | 132.54 | 148.15 | passed |
| 3 | 26 | 132.20 | 135.44 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 38.60 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 29.56 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 26.95 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 19.03 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 18.05 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 16.27 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel | 15.00 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 12.64 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 12.29 | 0 | 0 | 0 | 8 |
| guide-rail-square | 11.23 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 10.52 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 10.45 | 0 | 0 | 0 | 0 |
| hub75-screen | 9.18 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 9.11 | 0 | 0 | 0 | 0 |
| latch | 8.68 | 0 | 0 | 0 | 0 |
| hub75-panel | 8.20 | 0 | 1 | 6 | 1 |
| mft-guide-rail-800 | 8.04 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 6.89 | 0 | 0 | 0 | 0 |
| simple-mft | 6.83 | 0 | 1 | 92 | 1 |
| guide-rail-square-base | 6.17 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 5.67 | 0 | 0 | 0 | 0 |
| wall-hook | 4.90 | 0 | 1 | 4 | 1 |
| mft-worktop-805 | 4.84 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 4.43 | 0 | 0 | 0 | 8 |
| hub75-frame-coupler-edge-tube | 4.43 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 4.26 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 4.20 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.05 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 3.83 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 3.67 | 0 | 1 | 12 | 1 |
| star-knob | 3.61 | 0 | 1 | 1 | 1 |
| hub75-frame-coupler-edge | 3.30 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 3.25 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 3.14 | 0 | 1 | 10 | 1 |
| hub75-tube-clamp | 2.72 | 0 | 1 | 2 | 1 |
| busprint-drill-template-left | 2.65 | 0 | 1 | 12 | 1 |
| wood-leddisplay-v2 | 2.60 | 0 | 0 | 0 | 11 |
| hub75-frame-coupler-corner-right-tube | 2.55 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.54 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 2.53 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.49 | 0 | 1 | 8 | 1 |
| flex-bench-dog | 2.43 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 2.38 | 0 | 1 | 24 | 1 |
| corner-bracket-chamfer | 2.27 | 0 | 1 | 8 | 1 |
| mounting-rail-m8 | 2.17 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 2.08 | 0 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 2.07 | 0 | 1 | 6 | 1 |
| corner-bracket-sharp | 2.07 | 0 | 1 | 8 | 1 |
| mft-wood-guide-stop-front | 1.98 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.97 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 1.94 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 1.89 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.84 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left-tube | 1.79 | 0 | 0 | 0 | 0 |
| busprint-mount | 1.74 | 0 | 1 | 12 | 1 |
| hub75-frame-coupler-corner-right | 1.72 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 1.70 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.62 | 0 | 0 | 0 | 0 |
| hinge | 1.57 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.52 | 0 | 1 | 6 | 1 |
| bracket | 1.51 | 0 | 1 | 4 | 1 |
| bolted-flange | 1.44 | 0 | 1 | 14 | 1 |
| hub75-frame-coupler-corner-left | 1.35 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.32 | 0 | 1 | 6 | 1 |
| mft-bench-dog-installed | 1.21 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.12 | 0 | 0 | 0 | 0 |
| guide-rail | 1.06 | 0 | 0 | 0 | 0 |
| csg-cube | 1.01 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 1.00 | 0 | 0 | 0 | 0 |
| simple-box | 0.97 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 0.93 | 0 | 0 | 0 | 1 |
| mft-rail-straight-coupler | 0.90 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 0.88 | 0 | 0 | 0 | 1 |
| sample-plate | 0.85 | 0 | 1 | 6 | 1 |
| latch-hook | 0.82 | 0 | 0 | 0 | 1 |
| mft-wood-rear-strip | 0.80 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.74 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.67 | 0 | 0 | 0 | 0 |
| plate | 0.64 | 0 | 1 | 8 | 1 |
| vent-plate | 0.58 | 0 | 0 | 0 | 1 |
| hub75-frame-tube-10mm | 0.50 | 0 | 1 | 2 | 1 |
| mft-wood-front-strip | 0.46 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.43 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.28 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 236.89 |
| snapshot | 202 | 0 | 59.57 |
| measure_save | 84 | 0 | 46.49 |
| export_stl | 36 | 0 | 20.14 |
| drawing_artifacts | 4 | 0 | 8.21 |
| baseline_parameter_verification | 81 | 0 | 5.83 |
| load_model | 84 | 0 | 5.50 |
| build_document_reset | 84 | 0 | 1.87 |
| export_step | 84 | 0 | 0.72 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 26.16 |
| file.export | 120 | 20.84 |
| model.faces | 67 | 5.57 |
| file.new | 84 | 1.29 |
| view.pick | 24 | 0.51 |
| appearance.list | 375 | 0.38 |
| parameters.list | 246 | 0.35 |
| document.revision | 168 | 0.31 |
| component.list | 108 | 0.13 |
| assembly.mass_properties | 45 | 0.13 |
| document.inspect | 84 | 0.06 |
| config.activate | 4 | 0.04 |
| explode.show | 24 | 0.03 |
| material.inspect | 22 | 0.02 |
| explode.list | 12 | 0.02 |
| sheet.flat_pattern | 4 | 0.00 |
| config.table | 2 | 0.00 |
| joint.inspect | 1 | 0.00 |

CPU: AMD EPYC 9V74 80-Core Processor; affinity: 4; CPU limit: max 100000.

</details>

## Appendix — Change 0234 correction candidate and permanent DEV checks

<details>
<summary>Exact run steps and measured evidence</summary>

#631 merged at `5c1b4f54118018e7572de324fb3fb0064c982899`. The actual isolated Python CLI startup test passed without third-party packages (`python -I -S`). All candidate and DEV software/read-only checks passed; the writer running on the earlier MAIN is still broken. Its failed requests do not invalidate the read-only render output, and do not constitute a successful publication.

### Corrective PR CI

[Run 50601759209](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601759209) — source `a16ac13b`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 39 | success |
| ci | Set up job | Allocate runner and prepare job environment | 2 | success |
| ci | Check out source | Materialize exact source or selected generated inputs | 2 | success |
| ci | Set up Python | Provision Python interpreter | 0 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 2 | success |
| ci | Install CI runtime dependencies | Install dependencies for read-only rendering or CI | 4 | success |
| ci | Retrieve exact promotion ancestry | Validate immutable source identity or ancestry | — | skipped |
| ci | Run selected project items | Execute selected test and CAD workloads | 23 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | — | skipped |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 0 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | 0 | success |
| ci | Upload TEST CAD candidate | Retain exact run evidence or static output | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize job result | 0 | success |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### Corrective PR Pages

[Run 50601759178](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601759178) — source `a16ac13b`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages | **Job total** | Workflow job boundary | 27 | success |
| pages | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages | Check out pull request renderer | Materialize exact source or selected generated inputs | 1 | success |
| pages | Run actions/setup-python@v7 | Provision Python interpreter | 0 | success |
| pages | Run python -m pip install PyYAML==6.0.2 | Install dependencies for read-only rendering or CI | 1 | success |
| pages | Run peaceiris/actions-hugo@v3 | Provision Hugo | 1 | success |
| pages | Test release navigation with Hugo | Verify release navigation in rendered HTML | 1 | success |
| pages | Test model license presentation with Hugo | Verify license presentation in rendered HTML | 1 | success |
| pages | Resolve Pages verification route | Resolve requested scope or evidence selection | 0 | success |
| pages | Record deferred rolling review | Record that exact PR CI owns the TEST preview | — | skipped |
| pages | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 12 | success |
| pages | Verify matching durable scope | Verify or render durable static scope | 6 | success |
| pages | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages | Post Run actions/setup-python@v7 | Release action resources and credentials | 1 | success |
| pages | Post Check out pull request renderer | Release action resources and credentials | 0 | success |
| pages | Complete job | Finalize job result | 0 | success |
| pages-render | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | — | skipped |

### Corrective independent candidate

[Run 50601759097](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601759097) — source `a16ac13b`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| render | **Job total** | Workflow job boundary | 34 | success |
| render | Set up job | Allocate runner and prepare job environment | 2 | success |
| render | Check out candidate renderer | Materialize exact source or selected generated inputs | 2 | success |
| render | Check out only durable DEV scope | Materialize exact source or selected generated inputs | 14 | success |
| render | Run actions/setup-python@v7 | Provision Python interpreter | 0 | success |
| render | Run python -m pip install PyYAML==6.0.2 | Install dependencies for read-only rendering or CI | 1 | success |
| render | Run peaceiris/actions-hugo@v3 | Provision Hugo | 1 | success |
| render | Render independent DEV candidate package | Verify or render durable static scope | 7 | success |
| render | Retain static candidate package | Retain exact run evidence or static output | 3 | success |
| render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| render | Post Check out only durable DEV scope | Release action resources and credentials | 0 | success |
| render | Post Check out candidate renderer | Release action resources and credentials | 0 | success |
| render | Complete job | Finalize job result | 0 | success |

### Corrected DEV ordinary

[Run 50601926205](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601926205) — source `5c1b4f54`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| schedule-qualification | **Job total** | Workflow job boundary | 5 | success |
| schedule-qualification | Set up job | Allocate runner and prepare job environment | 0 | success |
| schedule-qualification | Require exact scheduled revision | Validate immutable source identity or ancestry | 0 | success |
| schedule-qualification | Dispatch independent impacted catalog regression | Request next independent workflow | 2 | success |
| schedule-qualification | Complete job | Finalize job result | 0 | success |
| build | **Job total** | Workflow job boundary | 25 | success |
| build | Set up job | Allocate runner and prepare job environment | 1 | success |
| build | Check out source | Materialize exact source or selected generated inputs | 1 | success |
| build | Set up Python | Provision Python interpreter | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Install dependencies for read-only rendering or CI | 1 | success |
| build | Require exact permanent source | Validate immutable source identity or ancestry | 2 | success |
| build | Run selected project items | Execute selected test and CAD workloads | 13 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Retain exact run evidence or static output | — | skipped |
| build | Retain stable publication verification decision | Retain exact run evidence or static output | — | skipped |
| build | Publish build scope | Publish authorized scope | 0 | success |
| build | Dispatch Pages | Request next independent workflow | 3 | success |
| build | Post Set up Python | Release action resources and credentials | 0 | success |
| build | Post Check out source | Release action resources and credentials | 0 | success |
| build | Complete job | Finalize job result | 0 | success |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |
| ci | **Job total** | Workflow job boundary | — | skipped |

### Corrected DEV independent

[Run 50601943243](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601943243) — source `5c1b4f54`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| catalog-qualification | **Job total** | Workflow job boundary | 26 | success |
| catalog-qualification | Set up job | Allocate runner and prepare job environment | 2 | success |
| catalog-qualification | Validate requested revision | Validate immutable source identity or ancestry | 0 | success |
| catalog-qualification | Check out qualified source | Materialize exact source or selected generated inputs | 2 | success |
| catalog-qualification | Run actions/setup-python@v7 | Provision Python interpreter | 0 | success |
| catalog-qualification | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 2 | success |
| catalog-qualification | Run python -m pip install PyYAML==6.0.2 | Install dependencies for read-only rendering or CI | 3 | success |
| catalog-qualification | Require exact qualified DEV source | Validate immutable source identity or ancestry | 1 | success |
| catalog-qualification | Qualify selected active catalog owners | Execute selected test and CAD workloads | 10 | success |
| catalog-qualification | Retain complete independent qualification for promotion | Retain exact run evidence or static output | — | skipped |
| catalog-qualification | Summarize qualification scope | Record verification and timing evidence | 0 | success |
| catalog-qualification | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| catalog-qualification | Retain immutable qualification evidence | Retain exact run evidence or static output | 2 | success |
| catalog-qualification | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| catalog-qualification | Post Check out qualified source | Release action resources and credentials | 0 | success |
| catalog-qualification | Complete job | Finalize job result | 0 | success |
| build | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |
| ci | **Job total** | Workflow job boundary | — | skipped |

### Corrected DEV read-only Pages

[Run 50601970538](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601970538) — source `5c1b4f54`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages-render | **Job total** | Workflow job boundary | 27 | success |
| pages-render | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages-render | Check out exact lane renderer | Materialize exact source or selected generated inputs | 1 | success |
| pages-render | Check out only matching durable CAD scope | Materialize exact source or selected generated inputs | 13 | success |
| pages-render | Run actions/setup-python@v7 | Provision Python interpreter | 0 | success |
| pages-render | Run python -m pip install PyYAML==6.0.2 | Install dependencies for read-only rendering or CI | 1 | success |
| pages-render | Run peaceiris/actions-hugo@v3 | Provision Hugo | 1 | success |
| pages-render | Render independent static scope | Verify or render durable static scope | 4 | success |
| pages-render | Upload static Pages package | Retain exact run evidence or static output | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 0 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 1 | success |
| pages-render | Complete job | Finalize job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 4 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Request next independent workflow | 2 | success |
| Request trusted publication | Complete job | Finalize job result | 0 | success |

### Old MAIN publication request after correction candidate

[Run 50601852597](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601852597) — source `a261fafb`, failure.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| publish | **Job total** | Workflow job boundary | 6 | failure |
| publish | Set up job | Allocate runner and prepare job environment | 0 | success |
| publish | Check out exact trusted publisher | Materialize exact source or selected generated inputs | 2 | success |
| publish | Run actions/setup-python@v7 | Provision Python interpreter | 0 | success |
| publish | Configure Git for the trusted writer | Configure authenticated Git writer | 0 | success |
| publish | Validate and publish authorized static scope | Publish authorized scope | 1 | failure |
| publish | Post Run actions/setup-python@v7 | Release action resources and credentials | — | skipped |
| publish | Post Check out exact trusted publisher | Release action resources and credentials | 0 | success |
| publish | Complete job | Finalize job result | 0 | success |
| reconcile | **Job total** | Workflow job boundary | — | skipped |

### Old MAIN publication request for corrected DEV

[Run 50602032504](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50602032504) — source `a261fafb`, failure.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| publish | **Job total** | Workflow job boundary | 5 | failure |
| publish | Set up job | Allocate runner and prepare job environment | 1 | success |
| publish | Check out exact trusted publisher | Materialize exact source or selected generated inputs | 1 | success |
| publish | Run actions/setup-python@v7 | Provision Python interpreter | 0 | success |
| publish | Configure Git for the trusted writer | Configure authenticated Git writer | 1 | success |
| publish | Validate and publish authorized static scope | Publish authorized scope | 0 | failure |
| publish | Post Run actions/setup-python@v7 | Release action resources and credentials | — | skipped |
| publish | Post Check out exact trusted publisher | Release action resources and credentials | 0 | success |
| publish | Complete job | Finalize job result | 0 | success |
| reconcile | **Job total** | Workflow job boundary | — | skipped |

</details>

## Appendix E — Corrective MAIN promotion and publication

<details>
<summary>Exact run steps and measured evidence</summary>

### Corrective promotion PR #632

[Run 50602157051](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50602157051) — source `5c1b4f54`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| ci | **Job total** | Workflow job boundary | 564 | success |
| ci | Set up job | Allocate runner and prepare job environment | 1 | success |
| ci | Check out source | Materialize exact source or generated inputs | 1 | success |
| ci | Set up Python | Provision the Python interpreter | 1 | success |
| ci | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| ci | Install CI runtime dependencies | Install the declared CI Python dependencies | 2 | success |
| ci | Retrieve exact promotion ancestry | Validate immutable source and ancestry | 1 | success |
| ci | Run selected project items | Execute selected test and CAD workloads | 549 | success |
| ci | Retain complete full development candidate evidence | Retain exact run evidence or static output | — | skipped |
| ci | Retain successful stable promotion receipt | Retain exact run evidence or static output | 2 | success |
| ci | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| ci | Upload current performance evidence | Retain current host and model timing artifacts | 3 | success |
| ci | Retain current PR verification evidence | Retain exact run evidence or static output | 3 | success |
| ci | Detect rolling test output | Resolve requested scope or evidence selection | — | skipped |
| ci | Upload TEST CAD candidate | Retain the exact selected TEST CAD output | — | skipped |
| ci | Post Set up Python | Release action resources and credentials | 0 | success |
| ci | Post Check out source | Release action resources and credentials | 0 | success |
| ci | Complete job | Finalize job result | 0 | success |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| build | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### Corrective promotion Pages

[Run 50602156767](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50602156767) — source `5c1b4f54`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages | **Job total** | Workflow job boundary | 29 | success |
| pages | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages | Check out pull request renderer | Materialize exact source or generated inputs | 1 | success |
| pages | Run actions/setup-python@v7 | Provision Python | 1 | success |
| pages | Run python -m pip install PyYAML==6.0.2 | Install renderer dependencies | 1 | success |
| pages | Run peaceiris/actions-hugo@v3 | Provision Hugo | 1 | success |
| pages | Test release navigation with Hugo | Verify release navigation in rendered HTML | 1 | success |
| pages | Test model license presentation with Hugo | Verify license presentation in rendered HTML | 0 | success |
| pages | Resolve Pages verification route | Resolve requested scope or evidence selection | 1 | success |
| pages | Record deferred rolling review | Record that exact PR CI owns the TEST preview | — | skipped |
| pages | Check out only matching durable CAD scope | Materialize exact source or generated inputs | 14 | success |
| pages | Verify matching durable scope | Verify or render durable static scope | 5 | success |
| pages | Post Check out only matching durable CAD scope | Release action resources and credentials | 1 | success |
| pages | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages | Post Check out pull request renderer | Release action resources and credentials | 0 | success |
| pages | Complete job | Finalize job result | 0 | success |
| Request trusted publication | **Job total** | Workflow job boundary | — | skipped |
| pages-render | **Job total** | Workflow job boundary | — | skipped |

### Corrected permanent MAIN build

[Run 50603835881](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50603835881) — source `75845c08`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| build | **Job total** | Workflow job boundary | 105 | success |
| build | Set up job | Allocate runner and prepare job environment | 1 | success |
| build | Check out source | Materialize exact source or generated inputs | 1 | success |
| build | Set up Python | Provision the Python interpreter | 0 | success |
| build | Resolve exact source and evidence layout | Resolve requested scope or evidence selection | 0 | success |
| build | Install CI runtime dependencies | Install the declared CI Python dependencies | 1 | success |
| build | Require exact permanent source | Validate immutable source and ancestry | 1 | success |
| build | Run selected project items | Execute selected test and CAD workloads | 93 | success |
| build | Summarize CAD verification and performance | Record verification and timing evidence | 0 | success |
| build | Upload current performance evidence | Retain current host and model timing artifacts | — | skipped |
| build | Retain stable publication verification decision | Retain exact run evidence or static output | 3 | success |
| build | Publish build scope | Publish authorized scope | 0 | success |
| build | Dispatch Pages | Request independent downstream workflow | 1 | success |
| build | Post Set up Python | Release action resources and credentials | 1 | success |
| build | Post Check out source | Release action resources and credentials | 0 | success |
| build | Complete job | Finalize job result | 0 | success |
| ci | **Job total** | Workflow job boundary | — | skipped |
| schedule-qualification | **Job total** | Workflow job boundary | — | skipped |
| catalog-qualification | **Job total** | Workflow job boundary | — | skipped |
| pages-review | **Job total** | Workflow job boundary | — | skipped |

### Corrected MAIN render

[Run 50604001295](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50604001295) — source `75845c08`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| pages-render | **Job total** | Workflow job boundary | 34 | success |
| pages-render | Set up job | Allocate runner and prepare job environment | 1 | success |
| pages-render | Check out exact lane renderer | Materialize exact source or generated inputs | 2 | success |
| pages-render | Check out only matching durable CAD scope | Materialize exact source or generated inputs | 15 | success |
| pages-render | Run actions/setup-python@v7 | Provision Python | 0 | success |
| pages-render | Run python -m pip install PyYAML==6.0.2 | Install renderer dependencies | 3 | success |
| pages-render | Run peaceiris/actions-hugo@v3 | Provision Hugo | 1 | success |
| pages-render | Render independent static scope | Verify or render durable static scope | 6 | success |
| pages-render | Upload static Pages package | Retain the rendered static package for the trusted writer | 2 | success |
| pages-render | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| pages-render | Post Check out only matching durable CAD scope | Release action resources and credentials | 1 | success |
| pages-render | Post Check out exact lane renderer | Release action resources and credentials | 0 | success |
| pages-render | Complete job | Finalize job result | 0 | success |
| pages | **Job total** | Workflow job boundary | — | skipped |
| Request trusted publication | **Job total** | Workflow job boundary | 5 | success |
| Request trusted publication | Set up job | Allocate runner and prepare job environment | 0 | success |
| Request trusted publication | Send exact completed-run request to MAIN | Request publication of the exact render run and attempt | 2 | success |
| Request trusted publication | Complete job | Finalize job result | 0 | success |

### Corrected trusted MAIN publication

[Run 50604082411](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50604082411) — source `75845c08`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| publish | **Job total** | Workflow job boundary | 26 | success |
| publish | Set up job | Allocate runner and prepare job environment | 1 | success |
| publish | Check out exact trusted publisher | Materialize exact source or generated inputs | 2 | success |
| publish | Run actions/setup-python@v7 | Provision Python | 0 | success |
| publish | Configure Git for the trusted writer | Configure authenticated Git access | 1 | success |
| publish | Validate and publish authorized static scope | Publish authorized scope | 18 | success |
| publish | Post Run actions/setup-python@v7 | Release action resources and credentials | 0 | success |
| publish | Post Check out exact trusted publisher | Release action resources and credentials | 1 | success |
| publish | Complete job | Finalize job result | 0 | success |
| reconcile | **Job total** | Workflow job boundary | — | skipped |

### Actual site deployment

[Run 50604131461](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50604131461) — source `88e0de09`, success.

| Job | Step | Purpose | Seconds | Result |
| --- | --- | --- | ---: | --- |
| build | **Job total** | Workflow job boundary | 10 | success |
| build | Set up job | Allocate runner and prepare job environment | 2 | success |
| build | Checkout | Materialize exact source or generated inputs | 2 | success |
| build | Upload artifact | Retain exact run evidence or static output | 3 | success |
| build | Post Checkout | Release action resources and credentials | 0 | success |
| build | Complete job | Finalize job result | 0 | success |
| report-build-status | **Job total** | Workflow job boundary | 3 | success |
| report-build-status | Set up job | Allocate runner and prepare job environment | 1 | success |
| report-build-status | Report Build Status | Report Pages build status | 0 | success |
| report-build-status | Complete job | Finalize job result | 1 | success |
| deploy | **Job total** | Workflow job boundary | 9 | success |
| deploy | Set up job | Allocate runner and prepare job environment | 1 | success |
| deploy | Deploy to GitHub Pages | Deploy the built static site | 5 | success |
| deploy | Complete job | Finalize job result | 0 | success |

### Corrective promotion full-catalog performance

[Exact job 156139371616](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50602157051/job/156139371616)

Total build pipeline time: **487.06 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 11.35 |
| docker_pull | 9.08 |
| forge_wheel | 11.34 |
| docker_inspect | 0.07 |
| docker_run | 475.70 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **472.35 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **84**.

Source: `5c1b4f54118018e7572de324fb3fb0064c982899`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.32 | 383.49 | passed |
| 2 | 28 | 432.60 | 413.94 | passed |
| 3 | 30 | 432.34 | 471.90 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 120.42 | 5 | 3 | 195 | 39 |
| wood-leddisplay-v1-detailed | 89.40 | 24 | 0 | 0 | 80 |
| guide-rail-square | 56.74 | 5 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 49.41 | 3 | 0 | 0 | 13 |
| wood-leddisplay-v2-detailed | 47.58 | 28 | 0 | 0 | 211 |
| hub75-display-frame-2panel-tube-qualification-patterned | 42.80 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 42.47 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 38.56 | 28 | 0 | 0 | 248 |
| mounting-rail-m8 | 33.50 | 28 | 0 | 0 | 34 |
| hub75-display-frame-2panel-tube | 33.24 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 29.58 | 24 | 0 | 0 | 111 |
| hub75-display-frame-2panel-tube-dovetail | 29.10 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 28.51 | 0 | 1 | 1 | 1 |
| wall-hook | 27.37 | 11 | 11 | 44 | 13 |
| corner-bracket | 25.56 | 14 | 20 | 140 | 16 |
| plastic-enclosure-pi | 24.45 | 7 | 0 | 0 | 0 |
| mft-fence-assembly | 24.42 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 24.23 | 3 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 20.69 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 19.39 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 18.18 | 9 | 0 | 0 | 19 |
| star-knob | 17.81 | 12 | 13 | 13 | 25 |
| latch | 17.37 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 16.78 | 9 | 10 | 100 | 19 |
| corner-bracket-chamfer | 16.67 | 14 | 20 | 140 | 16 |
| hub75-screen-2panel | 15.72 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 14.85 | 13 | 18 | 129 | 15 |
| hub75-frame-coupler-edge-tube-receiver | 14.62 | 3 | 0 | 0 | 0 |
| simple-mft | 14.53 | 0 | 2 | 184 | 5 |
| benchdog-clamp | 14.16 | 8 | 0 | 0 | 2 |
| sheet-metal-bracket | 13.29 | 20 | 0 | 0 | 1 |
| mft-rail-support-bracket | 13.15 | 14 | 0 | 0 | 0 |
| hub75-screen | 13.08 | 0 | 0 | 0 | 0 |
| hub75-panel | 12.62 | 0 | 2 | 12 | 2 |
| guide-rail-square-jaw | 11.75 | 2 | 0 | 0 | 0 |
| flex-bench-dog | 11.71 | 15 | 12 | 116 | 0 |
| hub75-frame-coupler-edge-tube | 11.56 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 11.42 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 10.53 | 3 | 0 | 0 | 0 |
| mft-guide-rail-800 | 10.30 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 10.04 | 0 | 0 | 0 | 0 |
| sample-plate | 9.48 | 5 | 6 | 36 | 6 |
| bolted-flange | 9.12 | 16 | 17 | 266 | 17 |
| hub75-frame-coupler-corner-right-tube-receiver | 7.94 | 3 | 0 | 0 | 0 |
| mft-work-surface-assembly | 7.73 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 7.65 | 3 | 0 | 0 | 0 |
| busprint-drill-template-right | 7.65 | 2 | 7 | 72 | 4 |
| hub75-tube-clamp | 7.46 | 4 | 5 | 10 | 5 |
| busprint-mount-right-clamp | 6.45 | 4 | 11 | 46 | 6 |
| busprint-drill-template | 6.24 | 2 | 7 | 144 | 4 |
| hub75-frame-coupler-corner-left | 6.07 | 3 | 0 | 0 | 0 |
| mft-rail-corner-insert | 5.85 | 8 | 0 | 0 | 17 |
| hub75-frame-coupler-corner-left-tube-receiver | 5.84 | 3 | 0 | 0 | 0 |
| mft-support-rail-1000 | 5.80 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 5.59 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube | 5.52 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 5.22 | 2 | 7 | 72 | 4 |
| vent-plate | 4.44 | 16 | 0 | 0 | 33 |
| hub75-frame-coupler-corner-left-tube | 4.29 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 3.91 | 2 | 0 | 0 | 5 |
| hub75-tube-clamp-male | 3.66 | 4 | 5 | 10 | 5 |
| guide-rail-makita | 3.54 | 3 | 0 | 0 | 3 |
| bracket | 3.50 | 9 | 10 | 40 | 10 |
| plate | 3.44 | 10 | 11 | 88 | 11 |
| csg-cube | 3.39 | 2 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 3.32 | 0 | 0 | 0 | 0 |
| busprint-mount | 2.46 | 0 | 2 | 24 | 2 |
| guide-rail | 2.42 | 3 | 0 | 0 | 3 |
| mft-wood-guide-stop-front | 2.40 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-rear | 2.32 | 0 | 1 | 6 | 1 |
| busprint-mount-left-clamp | 2.23 | 4 | 11 | 46 | 6 |
| mft-fence-stop | 1.98 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 1.93 | 0 | 0 | 0 | 0 |
| hinge | 1.73 | 0 | 0 | 0 | 0 |
| latch-hook | 1.62 | 0 | 0 | 0 | 1 |
| hub75-frame-tube-10mm | 1.47 | 3 | 4 | 8 | 4 |
| mft-fence-stop-assembly | 1.45 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 1.09 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 1.09 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 1.05 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.88 | 0 | 0 | 0 | 0 |
| simple-box | 0.81 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.56 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.45 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 321.58 |
| parameter_verification | 81 | 0 | 317.68 |
| focused_model_checks | 35 | 0 | 295.85 |
| parameter_edit | 416 | 0 | 188.80 |
| edited_assembly_save_reopen | 33 | 0 | 98.35 |
| reference_verification | 24 | 0 | 96.41 |
| reference_compare | 35 | 0 | 82.25 |
| snapshot | 202 | 0 | 77.63 |
| measure_save | 84 | 0 | 61.32 |
| export_stl | 36 | 0 | 25.21 |
| verify_document_reset_open | 160 | 0 | 18.91 |
| drawing_artifacts | 4 | 0 | 12.00 |
| load_model | 84 | 0 | 8.22 |
| reference_import | 25 | 0 | 4.53 |
| build_document_reset | 84 | 0 | 2.45 |
| reference_document_reset_open | 24 | 0 | 1.28 |
| export_step | 84 | 0 | 1.23 |
| reference_profile | 4 | 0 | 0.74 |
| joint_motion | 1 | 0 | 0.26 |
| reference_profile_correction | 2 | 0 | 0.05 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 416 | 188.80 |
| inspect.interference | 211 | 171.37 |
| inspect.compare | 37 | 107.69 |
| model.faces | 1019 | 46.93 |
| doc.open | 237 | 34.21 |
| file.insert_step | 29 | 29.22 |
| file.export | 120 | 26.41 |
| view.pick | 217 | 5.18 |
| appearance.list | 4224 | 5.05 |
| file.new | 321 | 4.71 |
| parameters.list | 1554 | 2.88 |
| model.edges | 94 | 1.49 |
| document.revision | 642 | 1.31 |
| config.rule | 4 | 1.19 |
| assembly.mass_properties | 281 | 1.04 |
| component.list | 546 | 0.88 |
| document.inspect | 321 | 0.37 |
| sheet.flat_pattern | 47 | 0.22 |
| config.table | 53 | 0.10 |
| material.inspect | 70 | 0.07 |
| config.activate | 8 | 0.07 |
| timeline.inspect | 42 | 0.05 |
| explode.show | 36 | 0.05 |
| explode.list | 18 | 0.02 |
| assembly.bom | 15 | 0.02 |
| joint.inspect | 9 | 0.01 |
| joint.drive | 6 | 0.01 |
| sheet.rules | 2 | 0.00 |
| solid.move | 1 | 0.00 |

CPU: AMD EPYC 7763 64-Core Processor; affinity: 4; CPU limit: max 100000.

### Accepted publication identity

The root [publication receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/88e0de09/publication-receipt.json) binds the renderer `75845c08f360902e0b130b3c4b1ab6ff5f04bf3c`, CAD source `a261fafb30a401b7f296d4e1f81d6432351f8d32`, generated build `798afae61b9cd26aa43041b7945219561fb831c0` and artifact 17356912967. The trusted writer took 18 s in its publication step (26 s job); the actual deployment step took 5 s. These are separate jobs, not additive CAD timings.

</details>
