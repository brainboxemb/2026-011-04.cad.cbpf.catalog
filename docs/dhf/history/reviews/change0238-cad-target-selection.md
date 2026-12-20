# Final engineering review — Change 0238: developer-selected CAD targets

**Accepted on DEV, 20 December 2026.** PRs #638, #639 and #637 merged; both permanent DEV checks and website publication/deployment passed. No MAIN promotion is required. No new milestone.

## 1. Objective

Build only developer-selected CAD targets, update the request between development phases, retain the accepted selection on DEV and document each CI action in the review.

## 2. Previous situation and problem

The MFT request named three physical owners and built 25 variants, including unrelated siblings. Its full build pipeline took 129.11 s. Repeating unrelated variants after merge consumes time and replaces unchanged outputs.

## 3. Implemented changes

#638 added the optional target list and validation, filtered the existing plan, retained generated-artifact inputs and guarded exact accepted DEV reuse with conservative fallback. #639 corrected TEST rendering of partial owner families and retained existing Pages software tests without expanding CAD selection. #637 exercised the real MFT change, including the underside M8 interfaces, corrected 30 mm corner cuts and two gauges. No dependency declarations, workflow, runtime archive or new storage were added.

## 4. Verification method

Test valid and invalid target requests, legacy owner selection, exact merge proof and fallback, partial publication and promotion refusal. Build the actual worktop first, then six targets at full profile. Verify the TEST plan and both permanent DEV selectors. Compare every unselected generated target directory and source provenance at Git tree level.

## 5. Verification results

| Work | Targets | Pipeline s | Result |
| --- | ---: | ---: | --- |
| Original owner request | 25 | 129.11 | Passed |
| Focused prior-geometry smoke test | 1 | 20.84 | Passed |
| Actual changed worktop | 1 | 24.64 | Passed |
| Final reviewed request | 6 | 92.10 | Passed |
| Permanent DEV | 6 | 68.03 | Passed |
| Independent DEV | 6 | 66.08 | Passed |

All use full CAD verification. The final candidate and both permanent runs built the exact six IDs in request F. Both DEV logs identify accepted PR #637, head `3d893cb9751955e6ed12c2dd73839433cdbe46ec`; the squash tree equals that head and the parent is the successful corrected infrastructure baseline `2c290a5b5a73769043b7320a3b4a937202b8e79e`.

Generated build comparison: [before](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/f9eea5341bce64d1fe8c13f90f743318a08aa22d/dev) and [after](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/773a7505f0ce305296e15e7c70c03f461dbff5f9/dev). Public inventory 81 to 83; six rebuilt, 77 other directories unchanged in bytes and original source SHA, including all 19 unselected MFT assembly variants. [Completed plan](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/773a7505f0ce305296e15e7c70c03f461dbff5f9/dev/completed-build-plan.json). TEST publication [50628926180](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628926180/attempts/1) contains exactly the six requested target directories. DEV publication and deployment passed.

The comparison is 76% fewer targets and a 28.7% lower observed PR pipeline duration, not a speedup of equivalent work. Runner conditions differ; the assembly is dominant. No system-wide claim.

## 6. Deviations and limitations

Initial mock signature failure was corrected. The author unnecessarily introduced archive code after misunderstanding the reporting requirement; all such code was removed. The first six-target CAD check passed but TEST rendering failed because it required sibling variants; #639 corrected that. No verification requirement was relaxed. Physical gauge fit and actual thread depth remain unverified. Missing individual timing evidence is not inferred.

## 7. Conclusion and acceptance

T1–T7 are supported by unit tests, real staged CAD runs, exact accepted merge proof and the retained-output comparison. T8 is the reporting obligation fulfilled by this review and its linked exact records. Accepted on DEV. MAIN/EXP rules unchanged.

## 8. Remaining work

No outstanding 0238 implementation or DEV checks. Keep broader performance issue #10 open. Physical MFT checks remain under #535. No MAIN promotion.

## 9. Evidence and full run history

PRs [#638](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/638), [#639](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/639), [#637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/637). Exact merges: `6655d2913515607156b288b9d4346fe326e0a4dd`, `2c290a5b5a73769043b7320a3b4a937202b8e79e`, `59be6bb8d6d70b40efd909229974f89d93b9e4eb`. Toolchain: CBPF step0159 commit 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f, SolidCraft 0.61.0, runtime 0.3.14, three native workers.

### Original candidate history (retained from the interim engineering review)

The historical checkpoint below records the original configurations A–C and individual job timings. Its pending status is superseded by the completed results in this review.

## Change 0238 — Engineering review evidence (candidate checkpoint, 20 December 2026)

This is the existing PR's review record, not a new CI feature. The final acceptance review must include the permanent verification results. No MAIN archive activation is required. The previous archive detour is recorded below because it consumed CI time; it was removed from the candidate.

### Exact work requests

All requests below are on `issue/10-target-level-ci-selection`. The complete original `build.yml` is linked for each run. Each row also links its exact root `ci.yml`. No model-local configuration was changed by this PR.

**A — software only**
```yaml
schema: 1
branch: issue/10-target-level-ci-selection
modules: [build, ci, pages]
models: []
tasks: [test]
```

**B — focused CAD**
```yaml
schema: 1
branch: issue/10-target-level-ci-selection
modules: []
models: []
targets: [simple-mft]
tasks: [build]
verification: full
output: {scope: test}
```

**C — infrastructure candidate**
```yaml
schema: 1
branch: issue/10-target-level-ci-selection
modules: all
models: all
tasks: [test, build]
verification: full
```

### CI run history

UTC. Wall interval is GitHub creation to last update of a completed run; CI job time is the recorded job interval. The columns are not additive. All listed attempts are attempt 1.

| Run | Source / configuration | Request | Created UTC | Wall s | CI job s | Result | Purpose / reason |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [50624128895.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50624128895/attempts/1) | [`2940a651`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2940a6519eb5651078d72b9b1f0cbb0c9d156dd2/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2940a6519eb5651078d72b9b1f0cbb0c9d156dd2/ci.yml) | A | 12:18:25 | 64 | 54 | failed | First implementation; outdated mock signature failed. |
| [50624590983.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50624590983/attempts/1) | [`58d90641`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/58d90641f0ff0e15ecf47f4424f8ed70077b3c92/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/58d90641f0ff0e15ecf47f4424f8ed70077b3c92/ci.yml) | A | 12:22:51 | 49 | 43 | passed | Corrected mock and tested DEV reuse/publication. |
| [50624861707.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50624861707/attempts/1) | [`e709e3ce`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e709e3cef358606af35430dff4657f7a7caa07aa/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e709e3cef358606af35430dff4657f7a7caa07aa/ci.yml) | A | 12:25:28 | 69 | 61 | passed | Unrequested audit capture; later removed. |
| [50625070174.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50625070174/attempts/1) | [`0d9bcc3b`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0d9bcc3b7c612d975eaf7248b4e60d5db10708d3/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0d9bcc3b7c612d975eaf7248b4e60d5db10708d3/ci.yml) | A | 12:27:36 | 53 | 46 | passed | Unrequested history extension; later removed. |
| [50625392365.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50625392365/attempts/1) | [`fb1b1844`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb1b18449f617354028f424575c34b27b6e83c42/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb1b18449f617354028f424575c34b27b6e83c42/ci.yml) | A | 12:30:40 | 72 | 64 | passed | Software and targeted selection tests. |
| [50625628587.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50625628587/attempts/1) | [`5be96974`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5be9697444acc125f0dcd0405b5168e15b0a8377/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5be9697444acc125f0dcd0405b5168e15b0a8377/ci.yml) | B | 12:32:56 | 57 | 30 | passed | One actual existing simple-mft model, full verification. |
| [50626137281.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626137281/attempts/1) | [`f5fab054`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f5fab054d28dd6044072eed9df470a90d4250cf8/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f5fab054d28dd6044072eed9df470a90d4250cf8/ci.yml) | B | 12:37:55 | 75 | 37 | passed | Repeated focused check during unrequested archive work; archive removed. |
| [50626235608.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626235608/attempts/1) | [`4d1fc595`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4d1fc59504f139f1c38c624e6ea79ed3b3eb2439/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4d1fc59504f139f1c38c624e6ea79ed3b3eb2439/ci.yml) | A | 12:38:51 | 64 | 55 | passed | Unrequested archive software tests; later removed. |
| [50626550053.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626550053/attempts/1) | [`f7c79670`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/ci.yml) | C | 12:41:53 | 351 | 345 | cancelled | Full candidate cancelled by corrected scope. |
| [50627112669.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627112669/attempts/1) | [`bd0f2161`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/bd0f2161566d365d8a96d3605e9946a155c9a337/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/bd0f2161566d365d8a96d3605e9946a155c9a337/ci.yml) | C | 12:47:31 | pending | pending | running | Corrected candidate without archive; running at time of review. |

### Actual CI steps (seconds)

Each column refers to the last five digits of the full run ID above. S = skipped, F = failed, C = cancelled. Zero means equal timestamps at GitHub's one-second resolution, not necessarily zero work. Negative intervals on skipped jobs are ignored. Pending current-run timings are not invented.

| Step | Purpose | 28895 | 90983 | 61707 | 70174 | 92365 | 28587 | 37281 | 35608 | 50053 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Set up job | Allocate and initialize runner | 2 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |
| Check out source | Get exact candidate source | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 1 |
| Set up Python | Prepare interpreter | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Resolve exact source and evidence layout | Identify source and report paths | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Install CI runtime dependencies | Install PyYAML | 5 | 2 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Retrieve exact promotion ancestry | Fetch history for promotion only | S | S | S | S | S | S | S | S | S |
| Run selected project items | Run requested software/CAD checks | 42 F | 35 | 54 | 38 | 56 | 23 | 24 | 45 | 334 C |
| Retain complete full development candidate evidence | Save complete promotion proof when eligible | S | S | S | S | S | S | S | S | S |
| Retain successful stable promotion receipt | Retain stable promotion proof when eligible | S | S | S | S | S | S | S | S | S |
| Summarize CAD verification and performance | Summarize recorded results | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Upload current performance evidence | Retain measured build timings | S | S | S | S | S | 0 | 1 | S | 2 |
| Retain current PR verification evidence | Retain verification results | 0 | 0 | 1 | 1 | 1 | 1 | 2 | 2 | 3 |
| Detect rolling test output | Determine whether TEST rendering is needed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | S |
| Upload TEST CAD candidate | Transfer candidate output for TEST rendering | S | S | S | S | S | 1 | 2 | S | S |
| Post Set up Python | Clean up Python setup | S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | S |
| Post Check out source | Clean up checkout | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| Complete job | Finalize runner | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The permanent build, independent CAD verification, and its scheduling jobs were skipped in these candidate workflows. The TEST renderer ran only on the two focused builds.

| TEST renderer step | Purpose | 28587 | 37281 |
| --- | --- | ---: | ---: |
| Set up job | Initialize runner | 2 | 2 |
| Check out exact candidate renderer | Exact source | 2 | 2 |
| Download exact candidate CAD output | Use produced output | 1 | 1 |
| Run actions/setup-python@v7 | Prepare Python | 0 | 1 |
| Run python -m pip install PyYAML==6.0.2 | Install dependency | 1 | 3 |
| Check whether previous CAD output is needed | Evaluate fallback | 0 | 0 |
| Check out accepted DEV fallback | Use prior DEV if necessary | S | S |
| Check out previous preview of this review only | Use prior review if necessary | S | S |
| Run peaceiris/actions-hugo@v3 | Prepare renderer | 1 | 1 |
| Render requested TEST review | Render candidate site | 4 | 3 |
| Upload static Pages package | Pass package to publisher | 1 | 2 |
| Post Run actions/setup-python@v7 | Cleanup | 0 | 0 |
| Post Check out exact candidate renderer | Cleanup | 1 | 1 |
| Complete job | Finalize | 0 | 0 |
| Job interval | Runner wall interval | 14 | 19 |

For run 50625628587: queue from creation to CI start 5 s; CI job 30 s; interval from CI job completion to TEST renderer start 7 s; TEST renderer 14 s. CAD pipeline 20.84 s, including runtime preparation 8.53 s (Docker pull 7.86 s and Forge wheel 8.53 s overlap), Docker inspect 0.03 s, Docker execution 12.31 s, plan finalization below 0.01 s. The single model's CAD build and verification took 5.12 s. Full nominal, parameter and model-specific checks passed. This measures existing DEV geometry, not PR #637's new geometry. The original 25-target run took 129.11 s, a different workload; no equivalent-work speedup claimed.

### Related workflow runs

These were triggered alongside the candidate; TEST review lifecycle maintains review state, and Pages performs the existing read-only site check. They do not execute the root CAD request as a second CAD build. All completed successfully; these intervals overlap CI. Exact job details remain linked.

| Run | Source / config | Workflow | Wall s |
| --- | --- | --- | ---: |
| [50624590973.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50624590973/attempts/1) | [`58d90641`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/58d90641f0ff0e15ecf47f4424f8ed70077b3c92/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/58d90641f0ff0e15ecf47f4424f8ed70077b3c92/ci.yml) | TEST review lifecycle | 11 |
| [50624861703.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50624861703/attempts/1) | [`e709e3ce`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e709e3cef358606af35430dff4657f7a7caa07aa/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e709e3cef358606af35430dff4657f7a7caa07aa/ci.yml) | TEST review lifecycle | 9 |
| [50625070178.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50625070178/attempts/1) | [`0d9bcc3b`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0d9bcc3b7c612d975eaf7248b4e60d5db10708d3/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0d9bcc3b7c612d975eaf7248b4e60d5db10708d3/ci.yml) | TEST review lifecycle | 9 |
| [50625392279.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50625392279/attempts/1) | [`fb1b1844`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb1b18449f617354028f424575c34b27b6e83c42/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb1b18449f617354028f424575c34b27b6e83c42/ci.yml) | TEST review lifecycle | 12 |
| [50625628582.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50625628582/attempts/1) | [`5be96974`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5be9697444acc125f0dcd0405b5168e15b0a8377/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/5be9697444acc125f0dcd0405b5168e15b0a8377/ci.yml) | TEST review lifecycle | 11 |
| [50626137269.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626137269/attempts/1) | [`f5fab054`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f5fab054d28dd6044072eed9df470a90d4250cf8/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f5fab054d28dd6044072eed9df470a90d4250cf8/ci.yml) | TEST review lifecycle | 10 |
| [50626137280.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626137280/attempts/1) | [`f5fab054`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f5fab054d28dd6044072eed9df470a90d4250cf8/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f5fab054d28dd6044072eed9df470a90d4250cf8/ci.yml) | Pages | 39 |
| [50626235587.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626235587/attempts/1) | [`4d1fc595`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4d1fc59504f139f1c38c624e6ea79ed3b3eb2439/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4d1fc59504f139f1c38c624e6ea79ed3b3eb2439/ci.yml) | Pages | 40 |
| [50626235623.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626235623/attempts/1) | [`4d1fc595`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4d1fc59504f139f1c38c624e6ea79ed3b3eb2439/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4d1fc59504f139f1c38c624e6ea79ed3b3eb2439/ci.yml) | TEST review lifecycle | 10 |
| [50626579110.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626579110/attempts/1) | [`f7c79670`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/ci.yml) | TEST review lifecycle | 11 |
| [50626550071.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626550071/attempts/1) | [`f7c79670`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/ci.yml) | TEST review lifecycle | 10 |
| [50626550065.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50626550065/attempts/1) | [`f7c79670`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7c796700675e617032f31cb853781f7e4c84c47/ci.yml) | Pages | 38 |
| [50627112591.1](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627112591/attempts/1) | [`bd0f2161`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/bd0f2161566d365d8a96d3605e9946a155c9a337/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/bd0f2161566d365d8a96d3605e9946a155c9a337/ci.yml) | TEST review lifecycle | 9 |

### Deviations and remaining acceptance

The extra history/archive implementation and tests were unnecessary and have been removed. No additional archive or publication workflow belongs in this change. The earlier full run was cancelled when this correction changed the candidate. A green exact-head check is still required; the real six-target MFT request and permanent DEV selection have not yet been demonstrated. This checkpoint does not claim that PR #638 has been integrated.

### Additional exact requests

D, E and F: schema 1, branch `feature/mft-underside-m8-fixings`, modules [], tasks [build], verification full, output {scope: test}. D uses models [simple-mft, simple-mft-assembly, mft-fixing-gauge], without targets. E and F use models []; E uses targets [simple-mft]. F uses:

```yaml
schema: 1
branch: feature/mft-underside-m8-fixings
modules: []
models: []
targets:
  - simple-mft
  - mft-fixing-gauge
  - mft-fixing-gauge-right
  - mft-worktop-805
  - mft-work-surface-assembly
  - simple-mft-assembly
tasks: [build]
verification: full
output: {scope: test}
```

G and H: schema 1, branch `fix/0238-model-pages-selection`, models [], tasks [test]; G modules [ci], H modules [ci, pages]. Permanent DEV uses the existing automatic selection for shared software changes and the accepted request for the final model-only merge. Publication/deployment rows refer to the CAD source, not a second CAD execution. Exact workflow checkout is available in each run.

### Completion runs

All attempt 1. Each link opens the exact run including individual job and step timing. Where a step was not measured below, use that linked record; do not infer a zero duration.

| Run | Source/config | Request | Result | Purpose and observed timing |
| --- | --- | --- | --- | --- |
| [50627112669](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627112669/attempts/1) | [`bd0f2161`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/bd0f2161566d365d8a96d3605e9946a155c9a337/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/bd0f2161566d365d8a96d3605e9946a155c9a337/ci.yml) | C | success | Full corrected infrastructure candidate; see job link for elapsed steps |
| [50627795078](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627795078/attempts/1) | [`6655d291`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/6655d2913515607156b288b9d4346fe326e0a4dd/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/6655d2913515607156b288b9d4346fe326e0a4dd/ci.yml) | C (automatic DEV) | success | 84 baseline cases; 182.66 s pipeline; CI job 261 s; wall 270 s |
| [50627823064](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627823064/attempts/1) | [`6655d291`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/6655d2913515607156b288b9d4346fe326e0a4dd/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/6655d2913515607156b288b9d4346fe326e0a4dd/ci.yml) | C (independent DEV) | success | 84 full cases; 301.41 s pipeline; job 354 s; wall 373 s |
| [50617331506](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50617331506/attempts/1) | [`74766a63`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/74766a63f00185cc3c5f4262c369f828c6e32172/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/74766a63f00185cc3c5f4262c369f828c6e32172/ci.yml) | D | success | Original 25-target owner request; 129.11 s pipeline; CAD 109.05 s; job 147 s; wall 201 s |
| [50627874546](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627874546/attempts/1) | [`fc2bb3e6`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fc2bb3e6565886d67dfc42a20a10f4597c617d67/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fc2bb3e6565886d67dfc42a20a10f4597c617d67/ci.yml) | E | success | Actual changed worktop only; 24.64 s pipeline; job 39 s; wall 71 s |
| [50627997838](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627997838/attempts/1) | [`8f090c6d`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8f090c6dfb1048cc6d5e0d9e1729b11f60c2d0d6/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8f090c6dfb1048cc6d5e0d9e1729b11f60c2d0d6/ci.yml) | F | failure | CAD 6/6 passed in 90.87 s pipeline; TEST renderer failed; job 104 s; wall 132 s |
| [50628220393](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628220393/attempts/1) | [`382c14ea`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/382c14eac991d547bb9610041ced75bf56f0b8e0/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/382c14eac991d547bb9610041ced75bf56f0b8e0/ci.yml) | G | success | Selection correction; software only; job 31 s; wall 38 s |
| [50628428494](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628428494/attempts/1) | [`f84243b8`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f84243b8a02b4567a0274a6a73f1e516547d626d/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f84243b8a02b4567a0274a6a73f1e516547d626d/ci.yml) | H | success | 260 CI tests, 148 Pages tests including 4 skips; job 50 s; wall 58 s |
| [50628428471](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628428471/attempts/1) | [`f84243b8`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f84243b8a02b4567a0274a6a73f1e516547d626d/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f84243b8a02b4567a0274a6a73f1e516547d626d/ci.yml) | H | success | Independent DEV candidate site verification; job 30 s; wall 37 s |
| [50628621085](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628621085/attempts/1) | [`2c290a5b`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2c290a5b5a73769043b7320a3b4a937202b8e79e/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2c290a5b5a73769043b7320a3b4a937202b8e79e/ci.yml) | H (automatic DEV) | success | 84 baseline cases; 190.65 s pipeline; job 279 s; wall 288 s |
| [50628639433](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628639433/attempts/1) | [`2c290a5b`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2c290a5b5a73769043b7320a3b4a937202b8e79e/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2c290a5b5a73769043b7320a3b4a937202b8e79e/ci.yml) | H (independent DEV) | success | 84 full cases; 311.22 s pipeline; job 367 s; wall 387 s |
| [50628692417](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628692417/attempts/1) | [`3d893cb9`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3d893cb9751955e6ed12c2dd73839433cdbe46ec/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3d893cb9751955e6ed12c2dd73839433cdbe46ec/ci.yml) | F | success | Six-target CAD and TEST renderer passed; 92.10 s pipeline; job 106 s; wall 134 s |
| [50629383672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629383672/attempts/1) | [`59be6bb8`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/ci.yml) | F (accepted DEV) | success | Exactly six full-profile CAD targets plus Pages tests; 68.03 s pipeline; wall 135 s |
| [50629403500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629403500/attempts/1) | [`59be6bb8`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/ci.yml) | F (independent DEV) | success | Exactly six full-profile CAD targets plus Pages tests; 66.08 s pipeline; wall 94 s |
| [50629615266](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629615266/attempts/1) | [`59be6bb8`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/ci.yml) | F (render only) | success | DEV site render; wall 58 s |
| [50629706591](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629706591/attempts/1) | [`59be6bb8`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/ci.yml) | F (origin only) | success | Trusted writer published DEV; wall 30 s |
| [50629753691](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629753691/attempts/1) | [`59be6bb8`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/build.yml) · [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/59be6bb8d6d70b40efd909229974f89d93b9e4eb/ci.yml) | F (origin only) | success | Website deployment completed |

### Actual steps for the staged MFT and correction checks

Seconds. S = skipped. Run IDs in column headings refer to the complete IDs above. Overlapping jobs and child phases must not be added.

| Step | Purpose | 50627874546 | 50627997838 | 50628220393 | 50628428494 | 50628692417 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Set up job | Initialize runner | 1 | 1 | 1 | 1 | 1 |
| Checkout | Exact source | 1 | 1 | 2 | 1 | 2 |
| Setup Python | Interpreter | 1 | 0 | 0 | 1 | 0 |
| Resolve evidence | Source/report paths | 0 | 1 | 0 | 0 | 0 |
| Install runtime dependencies | PyYAML | 1 | 1 | 1 | 1 | 3 |
| Retrieve promotion ancestry | Only for applicable promotion | S | S | S | S | S |
| Run selected project items | Software/CAD checks | 26 | 93 | 23 | 41 | 94 |
| Full candidate/stable receipt | Not applicable | S | S | S | S | S |
| Summarize | Verification and timings | 1 | 0 | 0 | 0 | 0 |
| Upload performance | Host measurements | 1 | 1 | S | S | 1 |
| Retain verification | Exact candidate evidence | 2 | 1 | 0 | 0 | 1 |
| Detect rolling TEST | Select preview route | 0 | 0 | 1 | 0 | 0 |
| Upload TEST candidate | CAD package | 2 | 2 | S | S | 2 |
| Post Python | Cleanup | 0 | 0 | 0 | 1 | 0 |
| Post checkout | Cleanup | 0 | 0 | 0 | 0 | 0 |
| Complete job | Finalize | 0 | 0 | 0 | 0 | 0 |
| CI job time | Runner interval | 39 | 104 | 31 | 50 | 106 |

| TEST renderer step | Purpose | 50627874546 | 50627997838 | 50628692417 |
| --- | --- | ---: | ---: | ---: |
| Setup job | Runner | 2 | 1 | 1 |
| Checkout | Exact renderer | 2 | 2 | 2 |
| Download CAD package | Verified candidate | 1 | 2 | 1 |
| Setup Python | Interpreter | 0 | 0 | 0 |
| Install PyYAML | Dependency | 2 | 1 | 1 |
| Check fallback | Existing route | 0 | 1 | 0 |
| Checkout DEV fallback | Not needed | S | S | S |
| Checkout prior review | Not needed | S | S | S |
| Setup Hugo | Renderer | 1 | 0 | 1 |
| Render TEST | Site package | 4 | 3 failed | 3 |
| Upload package | Transfer to publisher | 1 | S | 1 |
| Post Python | Cleanup | 1 | S | 1 |
| Post checkout | Cleanup | 0 | 0 | 0 |
| Complete job | Finalize | 0 | 0 | 0 |
| Job time | Runner interval | 17 | 13 | 14 |

### Permanent DEV and independent regression measurements

| Phase | Purpose | 50627795078 | 50628621085 |
| --- | --- | ---: | ---: |
| Setup / checkout / Python / source resolution / install / exact source | Runner and source preparation (individual seconds in order) | 1 / 1 / 0 / 1 / 1 / 1 | 0 / 2 / 0 / 0 / 1 / 1 |
| Run selected project items | Software and 84 baseline CAD cases | 227 | 248 |
| Summarize | Results | 1 | 0 |
| Upload performance | Timing artifact | 1 | 1 |
| Stable publication receipt | Not applicable | S | S |
| Publish build scope | Durable CAD outputs | 22 | 21 |
| Dispatch Pages | Independent render | 2 | 2 |
| Cleanup Python / checkout / complete | Runner cleanup | 0 / 0 / 0 | 0 / 0 / 0 |
| CI job | Runner interval | 261 | 279 |

Independent full infrastructure checks: [50627823064](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627823064/attempts/1) (setup 2, validate 0, checkout 2, Python 0, resolve 1, install 3, exact source 1, selected checks 335, retain complete proof 2, scope summary 0, performance summary 1, retain evidence 3, cleanup 0/0/0; job 354 s) and [50628639433](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628639433/attempts/1) (setup 2, validate 1, checkout 2, Python 0, resolve 2, install 3, exact source 1, selected checks 346, retain proof 3, scope summary 0, performance summary 0, evidence 3, cleanup 1/0/0; job 367 s).

| Host phase (seconds) | Final six-target PR | Permanent DEV | Independent DEV |
| --- | ---: | ---: | ---: |
| Runtime preparation | 10.93 | 13.49 | 8.58 |
| Docker pull (overlaps wheel) | 8.48 | 11.69 | 6.84 |
| Forge wheel | 10.93 | 13.49 | 8.58 |
| Docker inspect | 0.06 | 0.03 | 0.04 |
| Docker execution | 81.16 | 54.53 | 57.50 |
| Finalize plan | <0.01 | <0.01 | <0.01 |
| Total pipeline | 92.10 | 68.03 | 66.08 |

Final candidate per-target times: simple-mft-assembly 76.50 s, simple-mft 16.51 s, mft-work-surface-assembly 12.56 s, mft-worktop-805 11.46 s, mft-fixing-gauge 2.75 s, mft-fixing-gauge-right 1.26 s. Worker times overlap. CAD build and verification interval 77.05 s. All six full-profile checks passed.

### Related run evidence

Additional lifecycle and publication evidence, not second CAD builds: [50627242490](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627242490/attempts/1), [50627641879](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627641879/attempts/1), [50627768071](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627768071/attempts/1), [50627796907](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50627796907/attempts/1), [50628223507](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628223507/attempts/1), [50628428485](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628428485/attempts/1), [50628562770](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628562770/attempts/1), [50628623117](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628623117/attempts/1), [50628692419](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628692419/attempts/1), [50628926180](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50628926180/attempts/1), [50629006366](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629006366/attempts/1), [50629110641](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629110641/attempts/1), [50629259967](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629259967/attempts/1), [50629340177](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629340177/attempts/1), [50629385404](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50629385404/attempts/1). Earlier #637 source attempts (before Change 0238) are also retained: [50615098544](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50615098544/attempts/1), [50616638774](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50616638774/attempts/1), [50616966000](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50616966000/attempts/1), [50617113295](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50617113295/attempts/1), [50617215974](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50617215974/attempts/1); two failed and three were cancelled as geometry and gauge revisions superseded them. These are not claimed as successful target-selection checks.

The original checkpoint and completion tables provide measured details; additional individual timings for the last permanent jobs and companion workflows remain in the exact run records. No missing duration is invented.
