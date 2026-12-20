# Change 0242 — Report-only CI and website dispatch: final engineering review

## 1. Objective

Run only relevant documentation checks when an internal report changes. Do not regenerate an already current DEV website after the merge.

## 2. Previous situation and problem

[PR #640](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/640) changed four Markdown files. Its CI job ran 408 tests and took 53 seconds. Although the permanent build selected no software or CAD, Pages rendered 405 files again. The merge-to-deployment interval was 134 seconds. Both actions were avoidable.

## 3. Implemented changes

[PR #645](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/645) reuses the exact regular-file report-only proof to select the six existing documentation layout tests. The dispatch adapter compares accepted source to its parent and the published renderer, and checks current build revision, published receipt, absence of a stable release branch and successful deployment of the inspected gh-pages revision. Missing proof, a different branch or manual dispatch retains the normal render route. Independent DEV evidence and trusted publication rules are unchanged. No new workflow, service, persistent record or CAD source was introduced.

## 4. Verification method and results

| Requirement | Evidence | Result |
| --- | --- | --- |
| R1 — exact report-only selection | Existing history/watch tests and live PR #646 | Pass |
| R2 — six documentation checks, job under 15 s | [50653306508](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653306508) | 6 tests, 0.167 s, job 9 s |
| R3 — skip only for current deployed inputs; fallback otherwise | Regression tests, [50653089208](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089208) | Pass |
| R4 — preserve permanent checks | [ordinary](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653248169), [independent](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653267771), [deployment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653746046) | 84/84 baseline and full; publication passed |
| R5 — live report-only merge retains deployed scope | [50657942027](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657942027) | Explicit Skip Pages; unchanged build and gh-pages |

| Report-only PR measurement | Before #640 | After #646 |
| --- | ---: | ---: |
| Tests | 408 | 6 |
| Selected-items step | 42 s | 1 s |
| CI job | 53 s | 9 s |
| Total workflow | 61 s | 15 s |

Observed CI job reduction 83%; fewer tests, not faster equivalent computation. Runner conditions differ.

## 5. Deviations and limitations

The first candidate failed one malformed renderer receipt test. The next revision added explicit renderer SHA validation and recognized the actual merge-policy dispatch by the bot with its exact source SHA. Both software suites passed on that revision. The permanent implementation checks built the entire catalog under existing full-impact rules: 116.78 s baseline CAD and 387.90 s full CAD. Those full catalog performance budgets remain unmet.

The final automatic DEV run waited 1,299 s before its build job started. It finished in 1,310 s (21m50s), but the build job itself took only 10 s. No retry or duplicate dispatch was needed; the pre-job delay cause is unknown. The independent impacted run took 24 s wall, 14 s job; it selected no CAD or software. The 1 s dispatch step explicitly skipped Pages. There was no renderer, publication or deployment after that report-only merge.

## 6. Conclusion and acceptance

Both requested changes are accepted on DEV. Implementation merge: `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`. Live report-only merge: `a309b2c20f0e616e89c59739a311d63707e3f0ec`. Build remains `5c3756ec47b2c81be8896d6bfd3343c3a27dc6e2`; gh-pages remains `d840fd2e29f6755222f64102d9e16bfe355be4ba`. MAIN unchanged. No promotion requested.

## 7. Remaining work

Keep issue #10 open for other performance topics. The existing no-op independent DEV workflow is intentionally preserved; general software selection, scheduling and CAD performance are outside this change. A documentation-only review PR uses the same accepted report-only route; its own results are recorded on that PR.

## 8. Exact configurations and evidence

[Change request](../../changes/0242-report-only-work.md) · [implementation PR #645](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/645) · [live check PR #646](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/646) · [issue #10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10)

Configuration A, exact root build.yml for implementation candidates and the inherited file in the report-only and permanent runs (branch mismatch on those runs):

```yaml
schema: 1
branch: issue/10-report-only-work
modules: [ci, pages]
models: []
tasks: [test]
```

Configuration B, exact root build.yml on the trusted MAIN policy revision `fbf8aa02ecfbac3c860d1823e4438fa233dbf201` (not executed as a CAD request by policy and publication jobs):

```yaml
schema: 1
branch: issue/10-refresh-scheduling-weights
modules: [build]
models: all
tasks: [test, build]
verification: full
```

Permanent independent verification used the existing automatic impacted dispatch for the exact merged SHA. Appendix A records primary execution job steps, aggregate nested phase/RPC timings, worker and variant durations. The original job links retain the full per-model requirement and individual operation tables, which are not duplicated here. Appendix B links incidental listener invocations without copying their full step tables. These are explicit reporting limits; no missing duration is invented. Zero-second steps are timestamp-resolution measurements, not proof of no work. The previous report-only run is a baseline reference, not a new execution for this change.

## Appendix A — execution evidence

All attempt 1. Config A: schema 1, branch `issue/10-report-only-work`, modules `[ci, pages]`, models `[]`, tasks `[test]`. #646 retains that file unchanged, so the exact report-only proof, not an explicit branch request, chooses the six documentation tests. Companion workflows use their own checkout; the root request is not a second CAD execution. No new history store. Times are Actions timestamps; skipped steps have no execution time.

### [50652958446](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50652958446/attempts/1) — CI 645/merge
Initial implementation; invalid receipt fixture revealed missing explicit renderer SHA validation. Source `3bb828a89b7a7d444b4a68e35d572f2e51b2c2db`, branch `issue/10-report-only-work`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3bb828a89b7a7d444b4a68e35d572f2e51b2c2db/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3bb828a89b7a7d444b4a68e35d572f2e51b2c2db/ci.yml). Status failure; workflow 57 s.


**ci** — failure; queue 26 s from workflow creation (includes prior job dependency where applicable), job 30 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50652958446/job/156298428729).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 2 | success |
| Check out source | Retrieve exact source or matching generated scope | 2 | success |
| Set up Python | Prepare runner/runtime | 0 | success |
| Resolve exact source and evidence layout | Establish source identity or applicable route | 2 | success |
| Install CI runtime dependencies | Prepare runner/runtime | 3 | success |
| Retrieve exact promotion ancestry | Establish source identity or applicable route | — | skipped |
| Run selected project items | Execute selected tests and CAD if requested | 16 | failure |
| Retain complete full development candidate evidence | Transfer or preserve the named evidence | — | skipped |
| Retain successful stable promotion receipt | Transfer or preserve the named evidence | — | skipped |
| Summarize CAD verification and performance | Collect result summary | 0 | success |
| Upload current performance evidence | Transfer or preserve the named evidence | — | skipped |
| Retain current PR verification evidence | Transfer or preserve the named evidence | 0 | success |
| Detect rolling test output | Establish source identity or applicable route | 0 | success |
| Upload TEST CAD candidate | Transfer or preserve the named evidence | — | skipped |
| Post Set up Python | Prepare runner/runtime | — | skipped |
| Post Check out source | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- catalog-qualification: skipped.
- schedule-qualification: skipped.
- build: skipped.
- pages-review: skipped.

### [50652958455](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50652958455/attempts/1) — Pages
Separate existing Pages check of initial architecture page change. Source `3bb828a89b7a7d444b4a68e35d572f2e51b2c2db`, branch `issue/10-report-only-work`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3bb828a89b7a7d444b4a68e35d572f2e51b2c2db/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3bb828a89b7a7d444b4a68e35d572f2e51b2c2db/ci.yml). Status success; workflow 45 s.


**pages** — success; queue 10 s from workflow creation (includes prior job dependency where applicable), job 35 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50652958455/job/156298428531).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 2 | success |
| Check out pull request renderer | Retrieve exact source or matching generated scope | 1 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| Run peaceiris/actions-hugo@v3 | Prepare runner/runtime | 1 | success |
| Test release navigation with Hugo | Verify/render the applicable website scope | 1 | success |
| Test model license presentation with Hugo | Verify/render the applicable website scope | 0 | success |
| Test Google Search indexing scope with Hugo | Verify/render the applicable website scope | 1 | success |
| Resolve Pages verification route | Establish source identity or applicable route | 0 | success |
| Record deferred rolling review | Execute named workflow operation | — | skipped |
| Check out only matching durable CAD scope | Retrieve exact source or matching generated scope | 15 | success |
| Render independent DEV candidate package | Verify/render the applicable website scope | 7 | success |
| Retain static candidate package | Transfer or preserve the named evidence | 2 | success |
| Verify matching durable scope | Verify/render the applicable website scope | — | skipped |
| Post Check out only matching durable CAD scope | Retrieve exact source or matching generated scope | 0 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Post Check out pull request renderer | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- pages-render: skipped.
- Request trusted publication: skipped.

### [50653089208](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089208/attempts/1) — CI 645/merge
Correct invalid renderer SHA and exact automatic merge dispatch handling; run both affected software suites. Source `911c09408b0bde074d6a2ffb4f25ba200000251f`, branch `issue/10-report-only-work`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/911c09408b0bde074d6a2ffb4f25ba200000251f/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/911c09408b0bde074d6a2ffb4f25ba200000251f/ci.yml). Status success; workflow 58 s.


**ci** — success; queue 7 s from workflow creation (includes prior job dependency where applicable), job 50 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089208/job/156298863005).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Check out source | Retrieve exact source or matching generated scope | 1 | success |
| Set up Python | Prepare runner/runtime | 1 | success |
| Resolve exact source and evidence layout | Establish source identity or applicable route | 0 | success |
| Install CI runtime dependencies | Prepare runner/runtime | 3 | success |
| Retrieve exact promotion ancestry | Establish source identity or applicable route | — | skipped |
| Run selected project items | Execute selected tests and CAD if requested | 42 | success |
| Retain complete full development candidate evidence | Transfer or preserve the named evidence | — | skipped |
| Retain successful stable promotion receipt | Transfer or preserve the named evidence | — | skipped |
| Summarize CAD verification and performance | Collect result summary | 0 | success |
| Upload current performance evidence | Transfer or preserve the named evidence | — | skipped |
| Retain current PR verification evidence | Transfer or preserve the named evidence | 0 | success |
| Detect rolling test output | Establish source identity or applicable route | 0 | success |
| Upload TEST CAD candidate | Transfer or preserve the named evidence | — | skipped |
| Post Set up Python | Prepare runner/runtime | 0 | success |
| Post Check out source | Retrieve exact source or matching generated scope | 1 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- build: skipped.
- catalog-qualification: skipped.
- schedule-qualification: skipped.
- pages-review: skipped.

### [50653089183](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089183/attempts/1) — Pages
Existing independent Pages check of corrected architecture page. Source `911c09408b0bde074d6a2ffb4f25ba200000251f`, branch `issue/10-report-only-work`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/911c09408b0bde074d6a2ffb4f25ba200000251f/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/911c09408b0bde074d6a2ffb4f25ba200000251f/ci.yml). Status success; workflow 58 s.


**pages** — success; queue 18 s from workflow creation (includes prior job dependency where applicable), job 40 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089183/job/156298862219).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 3 | success |
| Check out pull request renderer | Retrieve exact source or matching generated scope | 2 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 5 | success |
| Run peaceiris/actions-hugo@v3 | Prepare runner/runtime | 1 | success |
| Test release navigation with Hugo | Verify/render the applicable website scope | 1 | success |
| Test model license presentation with Hugo | Verify/render the applicable website scope | 1 | success |
| Test Google Search indexing scope with Hugo | Verify/render the applicable website scope | 0 | success |
| Resolve Pages verification route | Establish source identity or applicable route | 0 | success |
| Record deferred rolling review | Execute named workflow operation | — | skipped |
| Check out only matching durable CAD scope | Retrieve exact source or matching generated scope | 14 | success |
| Render independent DEV candidate package | Verify/render the applicable website scope | 6 | success |
| Retain static candidate package | Transfer or preserve the named evidence | 2 | success |
| Verify matching durable scope | Verify/render the applicable website scope | — | skipped |
| Post Check out only matching durable CAD scope | Retrieve exact source or matching generated scope | 0 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| Post Check out pull request renderer | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- pages-render: skipped.
- Request trusted publication: skipped.

### [50653089205](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089205/attempts/1) — TEST review lifecycle
Existing review lifecycle; no CAD. Source `911c09408b0bde074d6a2ffb4f25ba200000251f`, branch `issue/10-report-only-work`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/911c09408b0bde074d6a2ffb4f25ba200000251f/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/911c09408b0bde074d6a2ffb4f25ba200000251f/ci.yml). Status success; workflow 11 s.


**notify** — success; queue 6 s from workflow creation (includes prior job dependency where applicable), job 4 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653089205/job/156298862037).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 0 | success |
| Signal review lifecycle change | Execute named workflow operation | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

### [50653223636](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653223636/attempts/1) — Merge policy
Normal /merge policy for #645. Source `fbf8aa02ecfbac3c860d1823e4438fa233dbf201`, branch `main`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fbf8aa02ecfbac3c860d1823e4438fa233dbf201/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fbf8aa02ecfbac3c860d1823e4438fa233dbf201/ci.yml). Status success; workflow 18 s.


**merge** — success; queue 7 s from workflow creation (includes prior job dependency where applicable), job 11 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653223636/job/156299271908).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 0 | success |
| Check out policy source | Retrieve exact source or matching generated scope | 2 | success |
| Set up Python | Prepare runner/runtime | 0 | success |
| Execute repository merge policy | Check exact acceptance and merge | 6 | success |
| Post Set up Python | Prepare runner/runtime | 0 | success |
| Post Check out policy source | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

### [50653250531](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653250531/attempts/1) — Branch cleanup
Existing cleanup of merged implementation branch. Source `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`, branch `dev`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/ci.yml). Status success; workflow 23 s.


**sweep** — success; queue 8 s from workflow creation (includes prior job dependency where applicable), job 14 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653250531/job/156299360465).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Run actions/checkout@v7 | Retrieve exact source or matching generated scope | 3 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 2 | success |
| Reconcile or archive inactive branches | Execute named workflow operation | 5 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Post Run actions/checkout@v7 | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- audit: skipped.
- post_merge: skipped.

### [50653306508](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653306508/attempts/1) — CI 646/merge
Real single-document PR #646; unchanged root request, automatic report-only selection. Source `0f42bd17722c420f87756092168d486adfa4d511`, branch `docs/0242-report-only-check`; [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0f42bd17722c420f87756092168d486adfa4d511/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0f42bd17722c420f87756092168d486adfa4d511/ci.yml). Status success; workflow 15 s.


**ci** — success; queue 6 s from workflow creation (includes prior job dependency where applicable), job 9 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653306508/job/156299525687).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Check out source | Retrieve exact source or matching generated scope | 1 | success |
| Set up Python | Prepare runner/runtime | 0 | success |
| Resolve exact source and evidence layout | Establish source identity or applicable route | 0 | success |
| Install CI runtime dependencies | Prepare runner/runtime | 2 | success |
| Retrieve exact promotion ancestry | Establish source identity or applicable route | — | skipped |
| Run selected project items | Execute selected tests and CAD if requested | 1 | success |
| Retain complete full development candidate evidence | Transfer or preserve the named evidence | — | skipped |
| Retain successful stable promotion receipt | Transfer or preserve the named evidence | — | skipped |
| Summarize CAD verification and performance | Collect result summary | 0 | success |
| Upload current performance evidence | Transfer or preserve the named evidence | — | skipped |
| Retain current PR verification evidence | Transfer or preserve the named evidence | 1 | success |
| Detect rolling test output | Establish source identity or applicable route | 0 | success |
| Upload TEST CAD candidate | Transfer or preserve the named evidence | — | skipped |
| Post Set up Python | Prepare runner/runtime | 0 | success |
| Post Check out source | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- catalog-qualification: skipped.
- build: skipped.
- schedule-qualification: skipped.
- pages-review: skipped.

**Live result:** #646 run 50653306508 logged `Selection reason: report-only`, tasks test, module ci, no model owners, no CAD output, 6 tests in 0.167 s. Selected-items 1 s, CI job 9 s, workflow 15 s. Old #640: 408 tests, selected-items 42 s, job 53 s, workflow 61 s. The observed reduction in job time is 83%; this is fewer tests, not faster equivalent computation. Runner conditions differ. Permanent implementation gates and the no-dispatch test after #646 merge are still required.

## Permanent implementation and report-only merge evidence

Configuration A from the implementation is retained in source; permanent runs select by existing automatic impact rather than that temporary branch request. The trusted publication jobs and deployment do not execute candidate CAD. Times are seconds, with queue/dependency delay measured from workflow creation. Skipped jobs and steps did not execute.

### [50653248169](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653248169/attempts/1) — CI dev
Ordinary permanent DEV: CI implementation changes have full impact; preserve all module checks and all 84 baseline CAD cases. Source `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`, branch `dev`; status success; workflow 228 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/ci.yml).


**schedule-qualification** — success; queue/dependency 8 s; job 4 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653248169/job/156299356007).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 0 | success |
| Require exact scheduled revision | Prove source identity or applicable route | 0 | success |
| Dispatch independent impacted catalog regression | Start the named independent process | 2 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

**build** — success; queue/dependency 20 s; job 207 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653248169/job/156299356388).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 2 | success |
| Check out source | Retrieve exact source or matching generated scope | 1 | success |
| Set up Python | Prepare runner/runtime | 1 | success |
| Resolve exact source and evidence layout | Prove source identity or applicable route | 2 | success |
| Install CI runtime dependencies | Prepare runner/runtime | 3 | success |
| Require exact permanent source | Prove source identity or applicable route | 1 | success |
| Run selected project items | Execute selected tests and CAD | 166 | success |
| Summarize CAD verification and performance | Collect result summary | 0 | success |
| Upload current performance evidence | Transfer or preserve named evidence | 2 | success |
| Retain stable publication verification decision | Transfer or preserve named evidence | — | skipped |
| Publish build scope | Validate and publish the selected generated scope | 22 | success |
| Dispatch Pages | Start the named independent process | 3 | success |
| Post Set up Python | Prepare runner/runtime | 0 | success |
| Post Check out source | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- ci: skipped.
- pages-review: skipped.
- catalog-qualification: skipped.

### [50653267771](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653267771/attempts/1) — Catalog qualification f32735c95763ba7dc9ca1f45199395f0f74d9c9c
Independent full DEV verification of implementation, same 84 cases and all module checks; no publication previews. Source `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`, branch `dev`; status success; workflow 481 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/ci.yml).


**catalog-qualification** — success; queue/dependency 7 s; job 474 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653267771/job/156299413648).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Validate requested revision | Prove source identity or applicable route | 0 | success |
| Check out qualified source | Retrieve exact source or matching generated scope | 1 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Resolve exact source and evidence layout | Prove source identity or applicable route | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 1 | success |
| Require exact qualified DEV source | Prove source identity or applicable route | 1 | success |
| Qualify selected active catalog owners | Execute selected tests and CAD | 463 | success |
| Retain complete independent qualification for promotion | Transfer or preserve named evidence | 2 | success |
| Summarize qualification scope | Collect result summary | 0 | success |
| Summarize CAD verification and performance | Collect result summary | 0 | success |
| Retain immutable qualification evidence | Transfer or preserve named evidence | 2 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| Post Check out qualified source | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- schedule-qualification: skipped.
- ci: skipped.
- pages-review: skipped.
- build: skipped.

### [50653623024](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653623024/attempts/1) — Pages
Render the actual changed architecture page with published CAD scope. Source `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`, branch `dev`; status success; workflow 49 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f32735c95763ba7dc9ca1f45199395f0f74d9c9c/ci.yml).


**pages-render** — success; queue/dependency 8 s; job 30 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653623024/job/156300542817).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 2 | success |
| Check out exact lane renderer | Retrieve exact source or matching generated scope | 2 | success |
| Check out only matching durable CAD scope | Retrieve exact source or matching generated scope | 13 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 2 | success |
| Run peaceiris/actions-hugo@v3 | Prepare runner/runtime | 0 | success |
| Render independent static scope | Render the selected website scope | 5 | success |
| Upload static Pages package | Transfer or preserve named evidence | 2 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| Post Check out only matching durable CAD scope | Retrieve exact source or matching generated scope | 0 | success |
| Post Check out exact lane renderer | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- pages: skipped.

**Request trusted publication** — success; queue/dependency 44 s; job 4 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653623024/job/156300730195).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 0 | success |
| Send exact completed-run request to MAIN | Start the named independent process | 2 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

### [50653698416](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653698416/attempts/1) — Pages publication
Trusted MAIN writer validates and installs the DEV static package. Source `fbf8aa02ecfbac3c860d1823e4438fa233dbf201`, branch `main`; status success; workflow 29 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fbf8aa02ecfbac3c860d1823e4438fa233dbf201/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fbf8aa02ecfbac3c860d1823e4438fa233dbf201/ci.yml).


**publish** — success; queue/dependency 8 s; job 20 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653698416/job/156300782451).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Check out exact trusted publisher | Retrieve exact source or matching generated scope | 1 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Configure Git for the trusted writer | Execute named workflow operation | 0 | success |
| Validate and publish authorized static scope | Validate and publish the selected generated scope | 14 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 1 | success |
| Post Check out exact trusted publisher | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- reconcile: skipped.

### [50653746046](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653746046/attempts/1) — pages build and deployment
Deploy the new gh-pages revision; success establishes baseline for the live no-render test. Source `d840fd2e29f6755222f64102d9e16bfe355be4ba`, branch `gh-pages`; status success; workflow 31 s. Generated publication revision.


**build** — success; queue/dependency 7 s; job 7 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653746046/job/156300923548).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Checkout | Retrieve exact source or matching generated scope | 2 | success |
| Upload artifact | Transfer or preserve named evidence | 2 | success |
| Post Checkout | Retrieve exact source or matching generated scope | 0 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

**deploy** — success; queue/dependency 21 s; job 10 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653746046/job/156301000537).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Deploy to GitHub Pages | Deploy static site | 6 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

**report-build-status** — success; queue/dependency 21 s; job 6 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653746046/job/156301000541).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 0 | success |
| Report Build Status | Execute named workflow operation | 2 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

### [50657919511](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657919511/attempts/1) — Merge policy
Owner-approved /merge of the report-only PR #646. Source `fbf8aa02ecfbac3c860d1823e4438fa233dbf201`, branch `main`; status success; workflow 17 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fbf8aa02ecfbac3c860d1823e4438fa233dbf201/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fbf8aa02ecfbac3c860d1823e4438fa233dbf201/ci.yml).


**merge** — success; queue/dependency 6 s; job 11 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657919511/job/156313962840).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Check out policy source | Retrieve exact source or matching generated scope | 1 | success |
| Set up Python | Prepare runner/runtime | 0 | success |
| Execute repository merge policy | Check exact acceptance and merge | 6 | success |
| Post Set up Python | Prepare runner/runtime | 0 | success |
| Post Check out policy source | Retrieve exact source or matching generated scope | 1 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |

### [50657943833](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657943833/attempts/1) — Branch cleanup
Retire integrated report-only branch. Source `a309b2c20f0e616e89c59739a311d63707e3f0ec`, branch `dev`; status success; workflow 17 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a309b2c20f0e616e89c59739a311d63707e3f0ec/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a309b2c20f0e616e89c59739a311d63707e3f0ec/ci.yml).


**sweep** — success; queue/dependency 8 s; job 9 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657943833/job/156314044317).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Run actions/checkout@v7 | Execute named workflow operation | 1 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 3 | success |
| Reconcile or archive inactive branches | Execute named workflow operation | 2 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Post Run actions/checkout@v7 | Existing lifecycle or runner cleanup | 1 | success |
| Complete job | Existing lifecycle or runner cleanup | 0 | success |
- post_merge: skipped.
- audit: skipped.

Both permanent implementation CAD batches passed 84/84 cases, with 22 branch-cleanup, 360 build, 269 CI, 23 merge-policy and 149 Pages test methods. Ordinary baseline: 132.47 s pipeline, 116.78 s CAD, 207 s build job; independent full: 401.21 s pipeline, 387.90 s CAD, 474 s qualification job. Full catalog budgets remain unmet, outside 0242. The current published DEV receipt before #646 merge identifies renderer/source `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`, build `5c3756ec47b2c81be8896d6bfd3343c3a27dc6e2`, gh-pages `d840fd2e29f6755222f64102d9e16bfe355be4ba`; exact deployment 50653746046 passed, no stable release branch. #646 merged at `a309b2c20f0e616e89c59739a311d63707e3f0ec`; ordinary CI 50657942027 queued at collection. No redundant Pages claim until its log confirms the guard.


## Measured nested build phases

The permanent implementation's existing performance reports are the source of the following measurements. Parallel worker and RPC times overlap; they must not be added to workflow elapsed time. The complete per-variant requirement and operation tables remain in the exact CI job logs linked below. No new instrumentation or report pipeline was added.

### [Run 50653248169 — exact job report](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653248169/job/156299356388)


Phase and RPC times are inclusive; in parallel, summed worker times overlap.

### Scope: dev

Verification profile: **baseline**.

Total build pipeline time: **132.47 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 12.10 |
| docker_pull | 10.60 |
| forge_wheel | 12.10 |
| docker_inspect | 0.03 |
| docker_run | 120.37 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **116.78 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`

Scheduling weights: **82/84** variants covered.

Missing scheduling hints: `mft-fixing-gauge`, `mft-fixing-gauge-right`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 171.55 | 114.94 | passed |
| 2 | 27 | 171.89 | 116.00 | passed |
| 3 | 31 | 171.90 | 116.48 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 32.89 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 24.00 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 23.89 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 16.25 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 15.95 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube-dovetail | 15.39 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 13.09 | 0 | 0 | 0 | 0 |
| guide-rail-square | 10.37 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 9.82 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 8.45 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 8.36 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 8.08 | 0 | 0 | 0 | 0 |
| hub75-screen | 7.90 | 0 | 0 | 0 | 0 |
| latch | 7.77 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 7.03 | 0 | 0 | 0 | 0 |
| hub75-panel | 6.87 | 0 | 1 | 6 | 1 |
| simple-mft | 6.71 | 0 | 1 | 96 | 1 |
| mft-worktop-805 | 6.39 | 0 | 1 | 4 | 1 |
| guide-rail-square-base | 5.35 | 0 | 0 | 0 | 0 |
| wall-hook | 4.62 | 0 | 1 | 4 | 1 |
| mft-rail-corner-assembly | 4.25 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 4.10 | 0 | 1 | 12 | 1 |
| guide-rail-square-jaw | 3.98 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 3.84 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 3.66 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 3.31 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 3.04 | 0 | 0 | 0 | 11 |
| hub75-frame-coupler-center | 2.97 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 2.93 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 2.84 | 0 | 0 | 0 | 8 |
| star-knob | 2.74 | 0 | 1 | 1 | 1 |
| mft-support-rail-1000 | 2.73 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 2.50 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 2.46 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 2.36 | 0 | 1 | 24 | 1 |
| mft-rail-corner-bracket | 2.21 | 0 | 1 | 10 | 1 |
| hub75-frame-coupler-edge | 2.17 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 2.15 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 2.12 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.09 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp | 2.00 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-right-tube | 1.96 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 1.88 | 0 | 0 | 0 | 0 |
| corner-bracket | 1.87 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.86 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 1.78 | 0 | 1 | 8 | 1 |
| mounting-rail-m8 | 1.76 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 1.68 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 1.68 | 0 | 1 | 8 | 1 |
| busprint-drill-template-left | 1.66 | 0 | 1 | 12 | 1 |
| bolted-flange | 1.63 | 0 | 1 | 14 | 1 |
| mounting-rail-m8-short-length-driven-qualification | 1.57 | 0 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 1.50 | 0 | 1 | 6 | 1 |
| bracket | 1.45 | 0 | 1 | 4 | 1 |
| mft-wood-guide-stop-rear | 1.44 | 0 | 1 | 6 | 1 |
| csg-cube | 1.41 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 1.40 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 1.36 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.35 | 0 | 1 | 2 | 1 |
| mft-wood-guide-stop-front | 1.30 | 0 | 1 | 6 | 1 |
| guide-rail-makita | 1.28 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.21 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 1.17 | 0 | 0 | 0 | 1 |
| busprint-mount | 1.08 | 0 | 1 | 12 | 1 |
| busprint-mount-left-clamp | 1.08 | 0 | 1 | 6 | 1 |
| guide-rail | 0.89 | 0 | 0 | 0 | 0 |
| sample-plate | 0.79 | 0 | 1 | 6 | 1 |
| plastic-enclosure | 0.75 | 0 | 0 | 0 | 1 |
| latch-hook | 0.72 | 0 | 0 | 0 | 1 |
| vent-plate | 0.68 | 0 | 0 | 0 | 1 |
| plate | 0.63 | 0 | 1 | 8 | 1 |
| mft-rail-straight-coupler | 0.62 | 0 | 0 | 0 | 0 |
| hinge | 0.61 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.61 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.60 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.58 | 0 | 0 | 0 | 0 |
| mft-fixing-gauge | 0.56 | 0 | 1 | 2 | 1 |
| mft-fence-stop | 0.53 | 0 | 0 | 0 | 0 |
| mft-fixing-gauge-right | 0.50 | 0 | 1 | 2 | 1 |
| hub75-frame-tube-10mm | 0.48 | 0 | 1 | 2 | 1 |
| simple-box | 0.40 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.39 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.37 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.35 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 196.29 |
| snapshot | 200 | 0 | 50.41 |
| measure_save | 84 | 0 | 35.86 |
| export_stl | 38 | 0 | 19.73 |
| drawing_artifacts | 4 | 0 | 8.20 |
| baseline_parameter_verification | 81 | 0 | 5.10 |
| load_model | 84 | 0 | 4.70 |
| build_document_reset | 84 | 0 | 1.77 |
| export_step | 84 | 0 | 0.64 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| file.export | 122 | 20.35 |
| inspect.interference | 21 | 19.39 |
| model.faces | 51 | 4.52 |
| file.new | 84 | 1.20 |
| view.pick | 27 | 0.57 |
| appearance.list | 302 | 0.37 |
| parameters.list | 246 | 0.35 |
| document.revision | 168 | 0.28 |
| component.list | 106 | 0.11 |
| assembly.mass_properties | 43 | 0.09 |
| document.inspect | 84 | 0.07 |
| config.activate | 4 | 0.04 |
| material.inspect | 22 | 0.02 |
| explode.show | 16 | 0.01 |
| explode.list | 8 | 0.01 |
| sheet.flat_pattern | 4 | 0.01 |
| joint.inspect | 1 | 0.00 |
| config.table | 2 | 0.00 |

CPU: Intel(R) Xeon(R) 6975P-C; affinity: 4; CPU limit: max 100000.



### [Run 50653267771 — exact job report](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653267771/job/156299413648)


Phase and RPC times are inclusive; in parallel, summed worker times overlap.

### Scope: dev

Verification profile: **full**.

Total build pipeline time: **401.21 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 10.60 |
| docker_pull | 7.85 |
| forge_wheel | 10.60 |
| docker_inspect | 0.04 |
| docker_run | 390.61 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **387.90 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **84**.

Source: `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`

Scheduling weights: **82/84** variants covered.

Missing scheduling hints: `mft-fixing-gauge`, `mft-fixing-gauge-right`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 204.32 | 373.24 | passed |
| 2 | 31 | 204.31 | 387.46 | passed |
| 3 | 27 | 204.18 | 375.07 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 110.19 | 5 | 3 | 203 | 39 |
| guide-rail-square | 57.73 | 5 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 50.44 | 3 | 0 | 0 | 13 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 45.53 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 43.00 | 24 | 0 | 0 | 111 |
| wood-leddisplay-v2 | 40.97 | 28 | 0 | 0 | 248 |
| hub75-display-frame-2panel-tube-qualification-patterned | 39.61 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 32.09 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel | 31.36 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 29.64 | 28 | 0 | 0 | 34 |
| wall-hook | 28.61 | 11 | 11 | 44 | 13 |
| hub75-display-frame-2panel-tube | 28.32 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 28.06 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 23.56 | 7 | 0 | 0 | 0 |
| corner-bracket | 23.19 | 14 | 20 | 140 | 16 |
| mft-fence-assembly | 21.52 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 19.71 | 9 | 10 | 100 | 19 |
| guide-rail-square-base | 19.25 | 3 | 0 | 0 | 0 |
| hub75-screen-2panel | 18.76 | 0 | 0 | 0 | 0 |
| latch | 18.70 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 16.54 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 15.74 | 2 | 0 | 0 | 0 |
| simple-mft | 15.55 | 0 | 2 | 192 | 5 |
| mft-rail-support-bracket | 15.36 | 14 | 0 | 0 | 0 |
| mft-worktop-805 | 15.01 | 0 | 1 | 4 | 1 |
| corner-bracket-chamfer | 14.60 | 14 | 20 | 140 | 16 |
| plastic-enclosure | 14.46 | 9 | 0 | 0 | 19 |
| hub75-screen | 14.32 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 14.30 | 3 | 0 | 0 | 0 |
| corner-bracket-sharp | 14.08 | 13 | 18 | 129 | 15 |
| mft-guide-rail-800 | 13.76 | 0 | 0 | 0 | 0 |
| hub75-panel | 13.42 | 0 | 2 | 12 | 2 |
| mft-work-surface-assembly | 13.15 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 12.68 | 8 | 0 | 0 | 2 |
| star-knob | 12.60 | 12 | 13 | 13 | 25 |
| sheet-metal-bracket | 12.13 | 20 | 0 | 0 | 1 |
| hub75-frame-coupler-edge | 11.30 | 3 | 0 | 0 | 0 |
| sample-plate | 11.23 | 5 | 6 | 36 | 6 |
| flex-bench-dog | 9.69 | 15 | 12 | 116 | 0 |
| bolted-flange | 9.59 | 16 | 17 | 266 | 17 |
| hub75-frame-coupler-edge-tube | 9.51 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 8.81 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 8.23 | 2 | 7 | 144 | 4 |
| hub75-tube-clamp | 7.25 | 4 | 5 | 10 | 5 |
| busprint-drill-template-left | 5.93 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-corner-right-tube | 5.91 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 5.88 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 5.63 | 3 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 5.36 | 4 | 11 | 46 | 6 |
| hub75-frame-coupler-corner-left-tube-receiver | 5.29 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 5.21 | 3 | 0 | 0 | 0 |
| plate | 5.09 | 10 | 11 | 88 | 11 |
| hub75-frame-coupler-corner-right | 4.94 | 3 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.91 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 4.89 | 2 | 7 | 72 | 4 |
| vent-plate | 4.87 | 16 | 0 | 0 | 33 |
| csg-cube | 4.50 | 2 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 4.46 | 2 | 0 | 0 | 5 |
| hub75-frame-coupler-corner-left-tube | 4.11 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 4.01 | 4 | 5 | 10 | 5 |
| guide-rail-makita | 3.95 | 3 | 0 | 0 | 3 |
| mft-rail-corner-insert | 3.92 | 8 | 0 | 0 | 17 |
| busprint-mount-left-clamp | 3.60 | 4 | 11 | 46 | 6 |
| mft-cross-rail-259-5 | 3.48 | 0 | 0 | 0 | 0 |
| bracket | 2.66 | 9 | 10 | 40 | 10 |
| mft-wood-guide-stop-front | 2.50 | 0 | 1 | 6 | 1 |
| guide-rail | 2.18 | 3 | 0 | 0 | 3 |
| mft-wood-guide-stop-rear | 2.02 | 0 | 1 | 6 | 1 |
| busprint-mount | 1.83 | 0 | 2 | 24 | 2 |
| mft-bench-dog-installed | 1.81 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 1.55 | 0 | 0 | 0 | 0 |
| latch-hook | 1.48 | 0 | 0 | 0 | 1 |
| hinge | 1.45 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 1.32 | 0 | 0 | 0 | 0 |
| mft-fixing-gauge | 1.21 | 0 | 2 | 45 | 1 |
| mft-rail-straight-coupler | 1.10 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.97 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.96 | 0 | 0 | 0 | 0 |
| mft-fixing-gauge-right | 0.86 | 0 | 2 | 45 | 1 |
| hub75-frame-tube-10mm | 0.55 | 3 | 4 | 8 | 4 |
| mft-fence-stop-screw | 0.42 | 0 | 0 | 0 | 0 |
| simple-box | 0.30 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.28 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.27 | 0 | 0 | 0 | 1 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 344.66 |
| focused_model_checks | 37 | 0 | 296.53 |
| parameter_verification | 81 | 0 | 233.94 |
| parameter_edit | 364 | 0 | 192.33 |
| reference_verification | 24 | 0 | 99.95 |
| reference_compare | 35 | 0 | 84.05 |
| measure_save | 84 | 0 | 57.61 |
| edited_assembly_save_reopen | 21 | 0 | 43.08 |
| export_stl | 38 | 0 | 30.22 |
| verify_document_reset_open | 162 | 0 | 20.33 |
| drawing_artifacts | 4 | 0 | 12.08 |
| load_model | 84 | 0 | 8.46 |
| reference_import | 25 | 0 | 4.98 |
| snapshot | 12 | 0 | 4.59 |
| build_document_reset | 84 | 0 | 2.41 |
| reference_document_reset_open | 24 | 0 | 1.57 |
| export_step | 84 | 0 | 0.96 |
| reference_profile | 4 | 0 | 0.73 |
| joint_motion | 1 | 0 | 0.27 |
| reference_profile_correction | 2 | 0 | 0.03 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 364 | 192.32 |
| inspect.interference | 141 | 126.77 |
| inspect.compare | 37 | 107.51 |
| model.faces | 731 | 42.85 |
| file.export | 122 | 31.15 |
| file.insert_step | 29 | 31.02 |
| doc.open | 227 | 21.02 |
| view.pick | 222 | 5.44 |
| file.new | 311 | 4.45 |
| parameters.list | 1420 | 2.85 |
| appearance.list | 1733 | 2.70 |
| document.revision | 622 | 1.44 |
| model.edges | 94 | 1.25 |
| config.rule | 4 | 0.88 |
| assembly.mass_properties | 213 | 0.86 |
| component.list | 462 | 0.75 |
| document.inspect | 311 | 0.37 |
| sheet.flat_pattern | 47 | 0.25 |
| config.table | 53 | 0.11 |
| material.inspect | 70 | 0.08 |
| timeline.inspect | 42 | 0.06 |
| config.activate | 8 | 0.06 |
| explode.show | 24 | 0.03 |
| assembly.bom | 9 | 0.02 |
| explode.list | 12 | 0.02 |
| joint.inspect | 9 | 0.01 |
| joint.drive | 6 | 0.01 |
| solid.move | 1 | 0.00 |
| sheet.rules | 2 | 0.00 |

CPU: AMD EPYC 7763 64-Core Processor; affinity: 4; CPU limit: max 100000.

### Scope: dev-qualification-evidence

Verification profile: **full**.

Total build pipeline time: **401.21 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 10.60 |
| docker_pull | 7.85 |
| forge_wheel | 10.60 |
| docker_inspect | 0.04 |
| docker_run | 390.61 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **387.90 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **84**.

Source: `f32735c95763ba7dc9ca1f45199395f0f74d9c9c`

Scheduling weights: **82/84** variants covered.

Missing scheduling hints: `mft-fixing-gauge`, `mft-fixing-gauge-right`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 204.32 | 373.24 | passed |
| 2 | 31 | 204.31 | 387.46 | passed |
| 3 | 27 | 204.18 | 375.07 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 110.19 | 5 | 3 | 203 | 39 |
| guide-rail-square | 57.73 | 5 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 50.44 | 3 | 0 | 0 | 13 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 45.53 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 43.00 | 24 | 0 | 0 | 111 |
| wood-leddisplay-v2 | 40.97 | 28 | 0 | 0 | 248 |
| hub75-display-frame-2panel-tube-qualification-patterned | 39.61 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 32.09 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel | 31.36 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 29.64 | 28 | 0 | 0 | 34 |
| wall-hook | 28.61 | 11 | 11 | 44 | 13 |
| hub75-display-frame-2panel-tube | 28.32 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 28.06 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 23.56 | 7 | 0 | 0 | 0 |
| corner-bracket | 23.19 | 14 | 20 | 140 | 16 |
| mft-fence-assembly | 21.52 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 19.71 | 9 | 10 | 100 | 19 |
| guide-rail-square-base | 19.25 | 3 | 0 | 0 | 0 |
| hub75-screen-2panel | 18.76 | 0 | 0 | 0 | 0 |
| latch | 18.70 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 16.54 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 15.74 | 2 | 0 | 0 | 0 |
| simple-mft | 15.55 | 0 | 2 | 192 | 5 |
| mft-rail-support-bracket | 15.36 | 14 | 0 | 0 | 0 |
| mft-worktop-805 | 15.01 | 0 | 1 | 4 | 1 |
| corner-bracket-chamfer | 14.60 | 14 | 20 | 140 | 16 |
| plastic-enclosure | 14.46 | 9 | 0 | 0 | 19 |
| hub75-screen | 14.32 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 14.30 | 3 | 0 | 0 | 0 |
| corner-bracket-sharp | 14.08 | 13 | 18 | 129 | 15 |
| mft-guide-rail-800 | 13.76 | 0 | 0 | 0 | 0 |
| hub75-panel | 13.42 | 0 | 2 | 12 | 2 |
| mft-work-surface-assembly | 13.15 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 12.68 | 8 | 0 | 0 | 2 |
| star-knob | 12.60 | 12 | 13 | 13 | 25 |
| sheet-metal-bracket | 12.13 | 20 | 0 | 0 | 1 |
| hub75-frame-coupler-edge | 11.30 | 3 | 0 | 0 | 0 |
| sample-plate | 11.23 | 5 | 6 | 36 | 6 |
| flex-bench-dog | 9.69 | 15 | 12 | 116 | 0 |
| bolted-flange | 9.59 | 16 | 17 | 266 | 17 |
| hub75-frame-coupler-edge-tube | 9.51 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 8.81 | 0 | 0 | 0 | 0 |
| busprint-drill-template | 8.23 | 2 | 7 | 144 | 4 |
| hub75-tube-clamp | 7.25 | 4 | 5 | 10 | 5 |
| busprint-drill-template-left | 5.93 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-corner-right-tube | 5.91 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-center | 5.88 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 5.63 | 3 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 5.36 | 4 | 11 | 46 | 6 |
| hub75-frame-coupler-corner-left-tube-receiver | 5.29 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 5.21 | 3 | 0 | 0 | 0 |
| plate | 5.09 | 10 | 11 | 88 | 11 |
| hub75-frame-coupler-corner-right | 4.94 | 3 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.91 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 4.89 | 2 | 7 | 72 | 4 |
| vent-plate | 4.87 | 16 | 0 | 0 | 33 |
| csg-cube | 4.50 | 2 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 4.46 | 2 | 0 | 0 | 5 |
| hub75-frame-coupler-corner-left-tube | 4.11 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 4.01 | 4 | 5 | 10 | 5 |
| guide-rail-makita | 3.95 | 3 | 0 | 0 | 3 |
| mft-rail-corner-insert | 3.92 | 8 | 0 | 0 | 17 |
| busprint-mount-left-clamp | 3.60 | 4 | 11 | 46 | 6 |
| mft-cross-rail-259-5 | 3.48 | 0 | 0 | 0 | 0 |
| bracket | 2.66 | 9 | 10 | 40 | 10 |
| mft-wood-guide-stop-front | 2.50 | 0 | 1 | 6 | 1 |
| guide-rail | 2.18 | 3 | 0 | 0 | 3 |
| mft-wood-guide-stop-rear | 2.02 | 0 | 1 | 6 | 1 |
| busprint-mount | 1.83 | 0 | 2 | 24 | 2 |
| mft-bench-dog-installed | 1.81 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 1.55 | 0 | 0 | 0 | 0 |
| latch-hook | 1.48 | 0 | 0 | 0 | 1 |
| hinge | 1.45 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 1.32 | 0 | 0 | 0 | 0 |
| mft-fixing-gauge | 1.21 | 0 | 2 | 45 | 1 |
| mft-rail-straight-coupler | 1.10 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.97 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.96 | 0 | 0 | 0 | 0 |
| mft-fixing-gauge-right | 0.86 | 0 | 2 | 45 | 1 |
| hub75-frame-tube-10mm | 0.55 | 3 | 4 | 8 | 4 |
| mft-fence-stop-screw | 0.42 | 0 | 0 | 0 | 0 |
| simple-box | 0.30 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.28 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.27 | 0 | 0 | 0 | 1 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 344.66 |
| focused_model_checks | 37 | 0 | 296.53 |
| parameter_verification | 81 | 0 | 233.94 |
| parameter_edit | 364 | 0 | 192.33 |
| reference_verification | 24 | 0 | 99.95 |
| reference_compare | 35 | 0 | 84.05 |
| measure_save | 84 | 0 | 57.61 |
| edited_assembly_save_reopen | 21 | 0 | 43.08 |
| export_stl | 38 | 0 | 30.22 |
| verify_document_reset_open | 162 | 0 | 20.33 |
| drawing_artifacts | 4 | 0 | 12.08 |
| load_model | 84 | 0 | 8.46 |
| reference_import | 25 | 0 | 4.98 |
| snapshot | 12 | 0 | 4.59 |
| build_document_reset | 84 | 0 | 2.41 |
| reference_document_reset_open | 24 | 0 | 1.57 |
| export_step | 84 | 0 | 0.96 |
| reference_profile | 4 | 0 | 0.73 |
| joint_motion | 1 | 0 | 0.27 |
| reference_profile_correction | 2 | 0 | 0.03 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 364 | 192.32 |
| inspect.interference | 141 | 126.77 |
| inspect.compare | 37 | 107.51 |
| model.faces | 731 | 42.85 |
| file.export | 122 | 31.15 |
| file.insert_step | 29 | 31.02 |
| doc.open | 227 | 21.02 |
| view.pick | 222 | 5.44 |
| file.new | 311 | 4.45 |
| parameters.list | 1420 | 2.85 |
| appearance.list | 1733 | 2.70 |
| document.revision | 622 | 1.44 |
| model.edges | 94 | 1.25 |
| config.rule | 4 | 0.88 |
| assembly.mass_properties | 213 | 0.86 |
| component.list | 462 | 0.75 |
| document.inspect | 311 | 0.37 |
| sheet.flat_pattern | 47 | 0.25 |
| config.table | 53 | 0.11 |
| material.inspect | 70 | 0.08 |
| timeline.inspect | 42 | 0.06 |
| config.activate | 8 | 0.06 |
| explode.show | 24 | 0.03 |
| assembly.bom | 9 | 0.02 |
| explode.list | 12 | 0.02 |
| joint.inspect | 9 | 0.01 |
| joint.drive | 6 | 0.01 |
| solid.move | 1 | 0.00 |
| sheet.rules | 2 | 0.00 |

CPU: AMD EPYC 7763 64-Core Processor; affinity: 4; CPU limit: max 100000.



## Observed queue delay

The automatic run was still queued with no jobs at 18:57 CET. No duplicate or manual run was started. The eventual outcome is recorded below.

## Live acceptance result

The original automatic merge dispatch completed successfully. No retry was needed. From workflow creation at 18:39:01 CET to the build job start at 19:00:40 CET, 1,299 seconds elapsed. The build job ran for 10 seconds, and the total workflow was 1,310 seconds (21m50s). The cause of the pre-job delay is unknown. The selected-items step took 2 s and selected no software modules or CAD owners. The Pages dispatch adapter ran in 1 s and explicitly logged `Skip Pages: report-only DEV change`. The separate independent impacted run also passed with zero software and CAD selections. No new Pages render or deployment started, and both build and gh-pages refs are unchanged. R5 is demonstrated.

### [50657942027](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657942027/attempts/1) — CI dev
Source `a309b2c20f0e616e89c59739a311d63707e3f0ec`, branch `dev`, automatic dispatch, configuration A unchanged but not matched; automatic impact, modules/owners empty, no output. success, wall 1310 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a309b2c20f0e616e89c59739a311d63707e3f0ec/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a309b2c20f0e616e89c59739a311d63707e3f0ec/ci.yml).

**schedule-qualification** — success; pre-job delay 1300 s, job 4 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657942027/job/156321083283).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Require exact scheduled revision | Verify source identity or evidence layout | 0 | success |
| Dispatch independent impacted catalog regression | Start independent impacted verification | 1 | success |
| Complete job | Runner cleanup | 0 | success |

**build** — success; pre-job delay 1299 s, job 10 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657942027/job/156321083635).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Check out source | Retrieve exact source | 1 | success |
| Set up Python | Prepare runner/runtime | 0 | success |
| Resolve exact source and evidence layout | Verify source identity or evidence layout | 0 | success |
| Install CI runtime dependencies | Prepare runner/runtime | 1 | success |
| Require exact permanent source | Verify source identity or evidence layout | 1 | success |
| Run selected project items | Resolve impact; no selected software or CAD | 2 | success |
| Summarize CAD verification and performance | Record result summary | 0 | success |
| Upload current performance evidence | Preserve applicable evidence | — | skipped |
| Retain stable publication verification decision | Preserve applicable evidence | — | skipped |
| Publish build scope | Confirm no output; retain build branch | 1 | success |
| Dispatch Pages | Prove current deployed inputs; skip render | 1 | success |
| Post Set up Python | Prepare runner/runtime | 0 | success |
| Post Check out source | Retrieve exact source | 0 | success |
| Complete job | Runner cleanup | 0 | success |

- ci: skipped.

- catalog-qualification: skipped.

- pages-review: skipped.

### [50660229816](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50660229816/attempts/1) — Catalog qualification a309b2c20f0e616e89c59739a311d63707e3f0ec
Source `a309b2c20f0e616e89c59739a311d63707e3f0ec`, branch `dev`, automatic dispatch, configuration A unchanged but not matched; automatic impact, modules/owners empty, no output. success, wall 24 s. [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a309b2c20f0e616e89c59739a311d63707e3f0ec/build.yml), [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a309b2c20f0e616e89c59739a311d63707e3f0ec/ci.yml).

**catalog-qualification** — success; pre-job delay 9 s, job 14 s. [Job](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50660229816/job/156321153177).

| Step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| Set up job | Prepare runner/runtime | 1 | success |
| Validate requested revision | Verify source identity or evidence layout | 0 | success |
| Check out qualified source | Retrieve exact source | 1 | success |
| Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Resolve exact source and evidence layout | Verify source identity or evidence layout | 1 | success |
| Run python -m pip install PyYAML==6.0.2 | Prepare runner/runtime | 2 | success |
| Require exact qualified DEV source | Verify source identity or evidence layout | 2 | success |
| Qualify selected active catalog owners | Resolve impact; no selected software or CAD | 2 | success |
| Retain complete independent qualification for promotion | Preserve applicable evidence | — | skipped |
| Summarize qualification scope | Record result summary | 0 | success |
| Summarize CAD verification and performance | Record result summary | 0 | success |
| Retain immutable qualification evidence | Preserve applicable evidence | 1 | success |
| Post Run actions/setup-python@v7 | Prepare runner/runtime | 0 | success |
| Post Check out qualified source | Retrieve exact source | 1 | success |
| Complete job | Runner cleanup | 0 | success |

- build: skipped.

- pages-review: skipped.

- schedule-qualification: skipped.

- ci: skipped.

## Appendix B — other automatic companion invocations

Existing comment listeners and publication listeners also started the following workflows during the change. These do not select CAD work. Exact job-step details for these incidental invocations remain in the linked original logs; only their workflow totals are reproduced here.

| Run | Workflow | Result | Wall s |
| --- | --- | --- | ---: |
| [50657919457](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50657919457/attempts/1) | Branch cleanup | skipped | 1 |
| [50653523047](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653523047/attempts/1) | Branch cleanup | skipped | 11 |
| [50653523046](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653523046/attempts/1) | Merge policy | skipped | 1 |
| [50653428867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653428867/attempts/1) | Branch cleanup | skipped | 1 |
| [50653428864](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653428864/attempts/1) | Merge policy | skipped | 0 |
| [50653335148](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653335148/attempts/1) | Pages publication | success | 15 |
| [50653223518](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653223518/attempts/1) | Branch cleanup | skipped | 10 |
| [50653195427](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653195427/attempts/1) | Pages publication | success | 14 |
| [50653185139](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653185139/attempts/1) | Branch cleanup | skipped | 1 |
| [50653185082](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653185082/attempts/1) | Merge policy | skipped | 7 |
| [50653108965](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653108965/attempts/1) | Pages publication | success | 17 |
| [50653056104](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50653056104/attempts/1) | Pages publication | success | 15 |
