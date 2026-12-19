# Change 0224 — Wooden MFT fence and Guide Rail Square: DEV delivery review

## 1. Objective
Deliver the reviewed wooden fence inside the existing Simple MFT model and activate the three rail square targets. Verify the integrated revision and its generated DEV website. Make the build cost and every executed workflow step visible.

## 2. Previous situation
Earlier PRs merged two parked model owners. The active MFT still generated the steel fence. Guide Rail Square was excluded from normal builds. The old MFT SolidCraft file changed, but its images, IR and STEP did not: the design inputs had not changed.

## 3. Problem
A successful isolated candidate did not establish delivery to the active catalog. The user could not find the new fence or square on DEV. Aggregate build time alone did not reveal the time spent on individual steps.

## 4. Implemented changes
PR #609 replaced the fence in the established MFT owner with its local wooden strips, stops and fasteners. The work surface, support frame, installed dog and fixed 18 mm MDF remain. The public assembly ID remains. Superseded fence targets and the temporary review owner were removed. The rail square assembly, base and jaw were enabled without changing their geometry. The change-report skill now requires step-level timing.

## 5. Verification method
The full candidate checks 25 selected targets against their maintained independent design contracts. Ordinary DEV builds the same targets with the baseline profile; independent DEV performs full checks for the two changed owners. MFT checks retain the original frame and STEP reference, nominal assembly and guide/stock edits. The square checks three targets, configurations, ten parameter edits and assembly save/reopen behavior. Publication is checked against the exact integrated source and durable build, not inferred from passing CAD.

## 6. Verification results
| Check | Result |
| --- | --- |
| First candidate | Failed before CAD because Remote and CI target order differed. |
| Corrected full candidate | 25/25 passed; TEST published. |
| Ordinary permanent DEV baseline | 25/25 passed; 49 image operations, 25 STEP and 15 STL exports. |
| Independent impacted DEV full | 25/25 passed, all 49 parameter edits, five edited-assembly saves/reopens and five focused checks recorded with zero failures. |
| Exact DEV publication | Renderer, trusted writer and GitHub Pages deployment all passed. |
| Generated output | 22 MFT and 3 rail square targets present in the new durable build. The separate `simple-mft` worktop owner is retained; no temporary wooden-fence review target. |
| Published pages | Both product pages link the exact durable build. The DEV receipt and pages-build record agree with the integrated source. |

The old and new MFT overview image blob IDs differ (`d839392b851e196ee1865afd3de5f56b0a278dd9` → `24cd40352d3cf87ce34e5d09d577fb03176ea331`). The exploded view also differs (`8ca256b80b4b54414b71ebc02e8fad2e58a3b198` → `1293b7d89eb793032a6c6c894a27d5db21234150`). The new front-guide detail is present. The square has model, top, open and exploded PNGs plus SC and STEP files. The generated front stop includes a separate STL. Published product HTML references nine MFT and four square PNGs from this build. This review checked repository file metadata, nonzero sizes, identities and links. It then retrieved and visually inspected all 12 MFT assembly PNGs and all four square assembly PNGs from the exact published durable build. The wooden rear fence, low front support, blue front/rear stops, support frame, exploded separation and open/closed square are visible. The top view shows the guide position and the side view shows the guide above the worktop. No missing or blank image was observed. This is visual confirmation of the published image bytes, not a dimensional or physical-fit approval. The live public CDN was not independently fetched.

### Performance comparison
| Measurement | Previous DEV (82 targets) | Corrected candidate (25 full) | New DEV (25 baseline) | New independent DEV (25 full) |
| --- | ---: | ---: | ---: | ---: |
| CAD build and verification (s) | 117.55 baseline / 400.93 full | 84.89 | 61.83 | 109.25 |
| Total build pipeline (s) | 131.26 baseline / 413.18 full | 102.77 | 75.54 | 126.92 |
| Workflow start to last update (s) | 227 baseline / 490 full | 144 | 133 | 163 |

The 82-to-25 target reduction changes the work, so it is not proof of faster equivalent execution. The closest comparison is the full candidate and independent DEV: CAD increased 24.36 s (28.7%); pipeline increased 24.15 s (23.5%). The independent run generates fewer snapshots (5 rather than 49) and has six SolidCraft starts rather than three in the baseline. Candidate and permanent runner conditions and output requirements differ, so this is not a controlled regression measurement.

The slowest full worker was worker 2: 108.91 s of the 109.25 s batch, versus 84.70 s of 84.89 s in the candidate. Worker 1 completed at 81.51 s (MFT alone); worker 3 at 93.05 s. Seven of 25 scheduling weights are missing. In the full independent run, focused checks consumed 82.84 cumulative worker seconds, parameter verification 74.19 s, model generation 71.19 s and 49 individual edits 52.78 s. These include nested timings and are not additive. The 49 edits belong to separate parameter sequences across the 23 checked targets, not 49 separate complete geometry builds. The largest measured direct operations are parameter changes (52.78 s), interference checks (40.95 s), comparison (17.09 s) and STEP insertion (15.41 s). The logs do not establish that any checks are redundant.

After the merge at 14:05:12 UTC, ordinary build and independent verification overlapped. The build finished at 14:07:27; independent verification at 14:08:27; deployment finished at 14:09:48. The observed end-to-end publication path took 276 s from merge, not the sum of parallel jobs. The renderer began at 14:07:23, the trusted writer at 14:08:28, and deployment at 14:09:13. The build did not wait for independent verification or Pages deployment. A dependency-level critical path inside individual CAD operations is not instrumented.

## 7. Deviations and limitations
The first candidate failed the existing target-order contract. Its absent CAD output was refused for publication. The corrected target order required no CAD or tolerance change. A workflow reporting success does not imply it published CAD. Skipped jobs have no execution duration. Recorded seconds use GitHub's timestamp resolution, so zero does not mean no work. Queue time beyond creation-to-start and runner start gaps is not independently measured. Individual commands inside model generation lack instrumentation. Active agent labor is not measured. No software or CAD changes were made in this retrospective.

## 8. Conclusion and acceptance
The corrective functional delivery is integrated and automatically verified on DEV at the exact revision. Generated DEV publication has the expected file identities and completed deployment. Final generated assembly images were inspected visually. This is CAD prototype acceptance, not approval of manufacture. MAIN promotion was outside the change scope.

## 9. Remaining work
Actual screw fit, saw and splinterguard clearance, loaded behavior and guide-square physical compatibility remain open in #535/#577. The exact final DEV image files were visually inspected; a separate public CDN fetch was not performed. Do not remove independent checks to improve timing. Investigate missing scheduling weights and worker 2 operations in the separate performance issue #10 using equivalent runs.

## 10. Evidence
- [PR #609](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/609), merge `1a189aa29ba403f70f763bb07cde1901711f8bd3`, corrected candidate `49fe24074da7142e6b9b5379620167fe37713fef`.
- CBPF S159 `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f`; SolidCraft 0.61.0, Docker v0.3.14.
- [Durable build](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/f082a4e6def6593cf1f618c515b2179b90f0f190/dev/models), [DEV publication receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2606924690b4c3e8ae3fd52d13c3e019f33e7133/dev/publication-receipt.json), [MFT page](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2606924690b4c3e8ae3fd52d13c3e019f33e7133/dev/models/simple-mft-assembly/index.html), [square page](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2606924690b4c3e8ae3fd52d13c3e019f33e7133/dev/models/guide-rail-square/index.html).
- [Candidate report](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/609#issuecomment-7868454340) and [previous DEV baseline report](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/609#issuecomment-7868420094).
- [Ordinary performance artifact](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273/artifacts/17313755456), [independent verification evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844/artifacts/17313521460).

### Permanent workflow inventory
Elapsed is start to last recorded update, not summed job time. All seven workflows below are completed. The candidate runs and additional lifecycle/comment triggers are documented separately.

| Workflow | Run | Start UTC | Recorded elapsed (s) | Result |
| --- | --- | --- | ---: | --- |
| Merge policy | [50496584770](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496584770) | 14:04:40 | 39 | success |
| CI dev | [50496643273](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273) | 14:05:14 | 133 | success |
| Branch cleanup | [50496645050](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496645050) | 14:05:15 | 42 | success |
| Independent impacted catalog verification | [50496695844](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844) | 14:05:44 | 163 | success |
| Pages renderer | [50496862784](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496862784) | 14:07:23 | 67 | success |
| Trusted Pages publication | [50496971182](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496971182) | 14:08:28 | 48 | success |
| Pages build and deployment | [50497042937](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50497042937) | 14:09:13 | 35 | success |


## Appendix A — Permanent jobs and steps
The data comes from individual Actions job records. Job durations include overhead and overlap; steps are not added to job totals. All durations are in seconds. A dash denotes skipped or unavailable time. Every step uses its job link for evidence.


### Merge policy — [50496584770](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496584770)

Start 14:04:40 UTC; last recorded update 14:05:19 UTC. 1 jobs recorded.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[merge](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496584770/job/155810540175)** | Job elapsed; runner start 14:05:02 UTC | 16 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 2 | success |
| 2. Check out policy source | Retrieve the stable merge policy. | 1 | success |
| 3. Set up Python | Prepare the Python interpreter. | 1 | success |
| 4. Execute repository merge policy | Check the owner request and apply the configured merge rule. | 8 | success |
| 7. Post Set up Python | Action cleanup; release checkout or runtime state. | 0 | success |
| 8. Post Check out policy source | Clean up the action's local state. | 0 | success |
| 9. Complete job | Close the runner job. | 0 | success |

### CI dev — [50496643273](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273)

Start 14:05:14 UTC; last recorded update 14:07:27 UTC. 5 jobs recorded.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[schedule-qualification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273/job/155810713622)** | Job elapsed; runner start 14:05:37 UTC | 9 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| 2. Require exact scheduled revision | Check the requested source SHA. | 2 | success |
| 3. Dispatch independent impacted catalog regression | Start the independent full verification of affected models. | 4 | success |
| 4. Complete job | Close the runner job. | 0 | success |
| **[build](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273/job/155810713968)** | Job elapsed; runner start 14:05:22 UTC | 124 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| 2. Check out source | Retrieve the exact integrated DEV revision. | 2 | success |
| 3. Set up Python | Prepare the Python interpreter. | 0 | success |
| 4. Resolve exact source and evidence layout | Set the source identity and output paths. | 0 | success |
| 5. Install CI runtime dependencies | Install the required Python packages. | 2 | success |
| 6. Require exact permanent source | Refuse a mismatched DEV revision. | 2 | success |
| 7. Run selected project items | Generate and verify selected CAD targets and run selected software modules, if any. | 92 | success |
| 8. Summarize CAD verification and performance | Report CAD results, worker times and operation timings. | 1 | success |
| 9. Upload current performance evidence | Retain measured build evidence. | 1 | success |
| 10. Retain stable publication verification decision | Record the MAIN publication decision when applicable; not required for DEV. | — | skipped |
| 11. Publish build scope | Write the durable generated DEV files. | 17 | success |
| 12. Dispatch Pages | Start the DEV renderer independently. | 3 | success |
| 23. Post Set up Python | Action cleanup; release checkout or runtime state. | 0 | success |
| 24. Post Check out source | Action cleanup; release checkout or runtime state. | 1 | success |
| 25. Complete job | Close the runner job. | 0 | success |
| **[ci](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273/job/155810714753)** | Job elapsed; runner start 14:05:15 UTC | — | skipped |
| **[catalog-qualification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273/job/155810715654)** | Job elapsed; runner start 14:05:16 UTC | — | skipped |
| **[pages-review](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496643273/job/155810715865)** | Job elapsed; runner start 14:05:16 UTC | — | skipped |

### Branch cleanup — [50496645050](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496645050)

Start 14:05:15 UTC; last recorded update 14:05:57 UTC. 3 jobs recorded.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[sweep](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496645050/job/155810719767)** | Job elapsed; runner start 14:05:22 UTC | 34 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| 2. Run actions/checkout@v7 | Retrieve the required source revision. | 2 | success |
| 3. Run actions/setup-python@v7 | Prepare the pinned Python environment. | 0 | success |
| 4. Run python -m pip install PyYAML==6.0.2 | Install the Python dependencies required by the job. | 1 | success |
| 5. Reconcile exact integrated branches | Inspect and remove only eligible integrated branches. | 28 | success |
| 9. Post Run actions/setup-python@v7 | Action cleanup; release checkout or runtime state. | 0 | success |
| 10. Post Run actions/checkout@v7 | Clean up the action's local state. | 0 | success |
| 11. Complete job | Close the runner job. | 0 | success |
| **[audit](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496645050/job/155810720952)** | Job elapsed; runner start 14:05:17 UTC | — | skipped |
| **[post_merge](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496645050/job/155810721170)** | Job elapsed; runner start 14:05:17 UTC | — | skipped |

### Independent impacted catalog verification — [50496695844](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844)

Start 14:05:44 UTC; last recorded update 14:08:27 UTC. 5 jobs recorded.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[catalog-qualification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844/job/155810869185)** | Job elapsed; runner start 14:05:51 UTC | 155 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 1 | success |
| 2. Validate requested revision | Validate the independent verification request. | 0 | success |
| 3. Check out qualified source | Retrieve the exact source to verify. | 1 | success |
| 4. Run actions/setup-python@v7 | Prepare the pinned Python environment. | 1 | success |
| 5. Resolve exact source and evidence layout | Set the source identity and output paths. | 0 | success |
| 6. Run python -m pip install PyYAML==6.0.2 | Install the Python dependencies required by the job. | 2 | success |
| 7. Require exact qualified DEV source | Reject an incorrect DEV revision. | 0 | success |
| 8. Qualify selected active catalog owners | Run the independent verification of the impacted active targets. | 146 | success |
| 9. Retain complete independent qualification for promotion | Retain promotion-grade evidence only for a complete catalog run. | — | skipped |
| 10. Summarize qualification scope | Record which owners and profiles were selected. | 1 | success |
| 11. Summarize CAD verification and performance | Report CAD results, worker times and operation timings. | 0 | success |
| 12. Retain immutable qualification evidence | Upload the independent verification records. | 1 | success |
| 23. Post Run actions/setup-python@v7 | Action cleanup; release checkout or runtime state. | 0 | success |
| 24. Post Check out qualified source | Action cleanup; release checkout or runtime state. | 0 | success |
| 25. Complete job | Close the runner job. | 0 | success |
| **[ci](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844/job/155810870498)** | Job elapsed; runner start 14:05:45 UTC | — | skipped |
| **[build](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844/job/155810870518)** | Job elapsed; runner start 14:05:45 UTC | — | skipped |
| **[schedule-qualification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844/job/155810870558)** | Job elapsed; runner start 14:05:45 UTC | — | skipped |
| **[pages-review](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496695844/job/155810870880)** | Job elapsed; runner start 14:05:45 UTC | — | skipped |

### Pages renderer — [50496862784](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496862784)

Start 14:07:23 UTC; last recorded update 14:08:30 UTC. 3 jobs recorded.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[pages-render](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496862784/job/155811375503)** | Job elapsed; runner start 14:07:31 UTC | 30 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 1 | success |
| 2. Check out exact lane renderer | Retrieve the renderer from the requested DEV revision. | 1 | success |
| 3. Check out only matching durable CAD scope | Retrieve generated CAD from the matching DEV build. | 13 | success |
| 4. Run actions/setup-python@v7 | Prepare the pinned Python environment. | 0 | success |
| 5. Run python -m pip install PyYAML==6.0.2 | Install the Python dependencies required by the job. | 2 | success |
| 6. Run peaceiris/actions-hugo@v3 | Install the static-site renderer. | 1 | success |
| 7. Render independent static scope | Generate the DEV site using the matching CAD files. | 6 | success |
| 8. Upload static Pages package | Package static files for the trusted writer. | 2 | success |
| 14. Post Run actions/setup-python@v7 | Action cleanup; release checkout or runtime state. | 0 | success |
| 15. Post Check out only matching durable CAD scope | Action cleanup; release checkout or runtime state. | 0 | success |
| 16. Post Check out exact lane renderer | Action cleanup; release checkout or runtime state. | 1 | success |
| 17. Complete job | Close the runner job. | 0 | success |
| **[pages](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496862784/job/155811376825)** | Job elapsed; runner start 14:07:25 UTC | — | skipped |
| **[Request trusted publication](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496862784/job/155811560860)** | Job elapsed; runner start 14:08:22 UTC | 7 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| 2. Send exact completed-run request to MAIN | Trigger the trusted writer with the renderer run identity. | 5 | success |
| 3. Complete job | Close the runner job. | 0 | success |

### Trusted Pages publication — [50496971182](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496971182)

Start 14:08:28 UTC; last recorded update 14:09:16 UTC. 2 jobs recorded.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[publish](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496971182/job/155811704015)** | Job elapsed; runner start 14:08:48 UTC | 28 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 2 | success |
| 2. Check out exact trusted publisher | Retrieve the authorized MAIN writer, not candidate code. | 2 | success |
| 3. Run actions/setup-python@v7 | Prepare the pinned Python environment. | 0 | success |
| 4. Configure Git for the trusted writer | Prepare Git identity and the authorized write operation. | 2 | success |
| 5. Validate and publish authorized static scope | Validate package provenance and update only the authorized website scope. | 18 | success |
| 9. Post Run actions/setup-python@v7 | Action cleanup; release checkout or runtime state. | 0 | success |
| 10. Post Check out exact trusted publisher | Action cleanup; release checkout or runtime state. | 0 | success |
| 11. Complete job | Close the runner job. | 0 | success |
| **[reconcile](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496971182/job/155811705176)** | Job elapsed; runner start 14:08:30 UTC | — | skipped |

### Pages build and deployment — [50497042937](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50497042937)

Start 14:09:13 UTC; last recorded update 14:09:48 UTC. 3 jobs recorded.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[build](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50497042937/job/155811925528)** | Job elapsed; runner start 14:09:20 UTC | 11 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 1 | success |
| 2. Checkout | Retrieve the selected source or generated website revision. | 4 | success |
| 3. Upload artifact | Package the static site for deployment. | 3 | success |
| 6. Post Checkout | Action cleanup; release checkout or runtime state. | 0 | success |
| 7. Complete job | Close the runner job. | 0 | success |
| **[deploy](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50497042937/job/155812005957)** | Job elapsed; runner start 14:09:39 UTC | 8 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| 2. Deploy to GitHub Pages | Deploy the static site to the public Pages service. | 6 | success |
| 3. Complete job | Close the runner job. | 0 | success |
| **[report-build-status](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50497042937/job/155812005999)** | Job elapsed; runner start 14:09:38 UTC | 4 | success |
| 1. Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| 2. Report Build Status | Report the Pages build status to GitHub. | 1 | success |
| 3. Complete job | Close the runner job. | 0 | success |


## Appendix B — Nested permanent CAD timings
### Ordinary DEV baseline
Total build pipeline time: **75.54 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 10.51 |
| docker_pull | 8.88 |
| forge_wheel | 10.51 |
| docker_inspect | 0.05 |
| docker_run | 65.03 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **61.83 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **25**.

Source: `1a189aa29ba403f70f763bb07cde1901711f8bd3`

Scheduling weights: **18/25** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 36.13 | 55.89 | passed |
| 2 | 12 | 34.19 | 58.11 | passed |
| 3 | 12 | 34.13 | 61.55 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 55.71 | 0 | 0 | 0 | 0 |
| guide-rail-square | 15.04 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 13.61 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 12.98 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 12.26 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 9.13 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 7.86 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 7.32 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 7.17 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 5.22 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.78 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 4.39 | 0 | 1 | 10 | 1 |
| mft-rail-support-bracket | 3.18 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.99 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 2.29 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-rear | 2.03 | 0 | 1 | 6 | 1 |
| mft-rail-corner-insert | 1.89 | 0 | 0 | 0 | 1 |
| mft-bench-dog-installed | 1.88 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 1.21 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.82 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.82 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.79 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.68 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.65 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.54 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 25 | 0 | 89.08 |
| snapshot | 49 | 0 | 28.02 |
| export_stl | 15 | 0 | 19.82 |
| measure_save | 25 | 0 | 17.19 |
| load_model | 25 | 0 | 2.09 |
| baseline_parameter_verification | 23 | 0 | 0.50 |
| build_document_reset | 25 | 0 | 0.38 |
| export_step | 25 | 0 | 0.25 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| file.export | 40 | 20.06 |
| inspect.interference | 7 | 14.05 |
| model.faces | 4 | 0.22 |
| file.new | 25 | 0.21 |
| view.pick | 3 | 0.12 |
| appearance.list | 89 | 0.11 |
| parameters.list | 71 | 0.11 |
| document.revision | 50 | 0.08 |
| config.activate | 4 | 0.05 |
| component.list | 32 | 0.05 |
| assembly.mass_properties | 21 | 0.04 |
| document.inspect | 25 | 0.02 |
| material.inspect | 14 | 0.01 |
| explode.list | 3 | 0.01 |
| explode.show | 6 | 0.01 |
| config.table | 2 | 0.00 |

CPU: AMD EPYC 7763 64-Core Processor; affinity: 4; CPU limit: max 100000.



### Independent permanent DEV full
Total build pipeline time: **126.92 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.00 |
| docker_pull | 7.76 |
| forge_wheel | 9.00 |
| docker_inspect | 0.04 |
| docker_run | 117.92 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **109.25 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **25**.

Source: `1a189aa29ba403f70f763bb07cde1901711f8bd3`

Scheduling weights: **18/25** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 133.09 | 81.51 | passed |
| 2 | 10 | 73.53 | 108.91 | passed |
| 3 | 14 | 73.82 | 93.05 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 81.11 | 5 | 3 | 195 | 39 |
| guide-rail-square | 50.76 | 5 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 29.87 | 3 | 0 | 0 | 13 |
| guide-rail-square-base | 20.58 | 3 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 15.25 | 9 | 10 | 100 | 19 |
| mft-fence-assembly | 14.45 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 12.10 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 12.02 | 2 | 0 | 0 | 0 |
| mft-guide-rail-800 | 10.89 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 9.98 | 14 | 0 | 0 | 0 |
| mft-worktop-805 | 4.78 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 4.66 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 3.24 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 2.48 | 0 | 1 | 6 | 1 |
| mft-rail-corner-insert | 2.38 | 8 | 0 | 0 | 17 |
| mft-cross-rail-259-5 | 2.37 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.15 | 0 | 1 | 6 | 1 |
| mft-bench-dog-installed | 1.13 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.82 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.72 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.46 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.46 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.46 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.33 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.25 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| focused_model_checks | 5 | 0 | 82.84 |
| parameter_verification | 23 | 0 | 74.19 |
| execute_model | 25 | 0 | 71.19 |
| parameter_edit | 49 | 0 | 52.78 |
| export_stl | 15 | 0 | 16.62 |
| edited_assembly_save_reopen | 5 | 0 | 15.74 |
| measure_save | 25 | 0 | 15.30 |
| snapshot | 5 | 0 | 3.60 |
| verify_document_reset_open | 29 | 0 | 3.14 |
| load_model | 25 | 0 | 1.65 |
| reference_verification | 1 | 0 | 0.78 |
| reference_compare | 1 | 0 | 0.71 |
| build_document_reset | 25 | 0 | 0.40 |
| export_step | 25 | 0 | 0.28 |
| reference_import | 1 | 0 | 0.02 |
| reference_document_reset_open | 1 | 0 | 0.02 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 49 | 52.78 |
| inspect.interference | 34 | 40.95 |
| inspect.compare | 3 | 17.09 |
| file.export | 40 | 16.90 |
| file.insert_step | 3 | 15.41 |
| model.faces | 90 | 4.23 |
| doc.open | 36 | 4.17 |
| view.pick | 15 | 1.17 |
| file.new | 61 | 1.01 |
| model.edges | 15 | 0.51 |
| parameters.list | 227 | 0.38 |
| document.revision | 122 | 0.22 |
| appearance.list | 195 | 0.20 |
| assembly.mass_properties | 80 | 0.17 |
| component.list | 88 | 0.10 |
| document.inspect | 61 | 0.05 |
| config.activate | 4 | 0.04 |
| material.inspect | 45 | 0.04 |
| config.table | 7 | 0.01 |
| explode.show | 8 | 0.01 |
| explode.list | 4 | 0.01 |
| timeline.inspect | 5 | 0.00 |
| assembly.bom | 3 | 0.00 |
| solid.move | 1 | 0.00 |

CPU: AMD EPYC 9V74 80-Core Processor; affinity: 4; CPU limit: max 100000.



### Purpose of nested operations
| Phase | Purpose |
| --- | --- |
| prepare_runtime / docker_pull / forge_wheel / docker_inspect | Prepare the pinned runtime and library, retrieve image and check identity; child tasks may overlap. |
| docker_run / finalize_plan | Execute the CAD batch in the container; finalize the build plan. |
| load_model / execute_model / build_document_reset | Load source, construct the physical model and reset the document. |
| measure_save / export_step / export_stl / snapshot | Measure and save CAD, export exchange and printable files and render required images. |
| baseline_parameter_verification / parameter_verification / parameter_edit | Check baseline parameter values or execute independent parameter sequences. |
| edited_assembly_save_reopen / verify_document_reset_open | Save/reopen edits and restore the document for subsequent checks. |
| focused_model_checks | Execute independent model-specific geometry, fit and retained reference checks. |
| reference_verification / reference_compare / reference_import / reference_document_reset_open | Import and compare independent reference geometry and restore the working document. |

## Appendix C — Candidate measurements
The original evidence below is retained verbatim, including its historical status and timing boundary. The final status is stated in section 8.

## Corrected candidate — measured build-step review

The first candidate stopped before CAD due to a project target ordering mismatch. Its exact source was not published. After aligning the order, run 50496141367 passed all 25 selected CAD cases (22 MFT, 3 Guide Rail Square); software modules were not selected. This candidate uses the active MFT owner with 36 closed physical occurrences and both guide and workpiece edits. The verified TEST receipt identifies the exact corrected source. Images inspected: complete MFT, front stop, exploded assembly and rail square. No physical fit claim. The following tables use actual GitHub step timestamps (whole-second resolution); skipped steps have no measured time, and zero can represent work shorter than the clock resolution.

### CI 609/merge — [50496043830](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496043830)

Status: completed/failure. Start to last recorded update: 12 s (not final wall time for incomplete runs).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **ci** | Complete job | 7 | failure |
| Set up job | Initialize the runner job. | 0 | success |
| Check out source | Retrieve the required revision. | 2 | success |
| Set up Python | Prepare Python for the job. | 0 | success |
| Resolve exact source and evidence layout | Bind the source revision and evidence paths. | 0 | success |
| Install CI runtime dependencies | Install the required Python packages. | 1 | success |
| Retrieve exact promotion ancestry | Retrieve promotion ancestry only for a promotion. | — | skipped |
| Run selected project items | Resolve and execute the selected work; this request selects 25 CAD targets, no software test modules. | 0 | failure |
| Retain complete full development candidate evidence | Retain full-catalog candidate proof only if eligible. | — | skipped |
| Retain successful stable promotion receipt | Retain promotion receipt only for a stable promotion. | — | skipped |
| Summarize CAD verification and performance | Produce verification and timing summary. | 0 | success |
| Upload current performance evidence | Retain machine-readable timing and verification evidence. | — | skipped |
| Retain current PR verification evidence | Retain the exact candidate's verification results. | 0 | success |
| Detect rolling test output | Find the requested TEST package; refuse missing output. | 0 | failure |
| Upload TEST CAD candidate | Upload the verified CAD files for read-only rendering. | — | skipped |
| Post Set up Python | Clean up the action's local state. | — | skipped |
| Post Check out source | Clean up the action's local state. | 1 | success |
| Complete job | Close the runner job. | 0 | success |
| **schedule-qualification** | Complete job | — | skipped |
| **build** | Complete job | — | skipped |
| **catalog-qualification** | Complete job | — | skipped |
| **pages-review** | Complete job | — | skipped |

### CI 609/merge — [50496141367](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496141367)

Status: completed/success. Start to last recorded update: 144 s (not final wall time for incomplete runs).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **ci** | Complete job | 117 | success |
| Set up job | Initialize the runner job. | 1 | success |
| Check out source | Retrieve the required revision. | 1 | success |
| Set up Python | Prepare Python for the job. | 0 | success |
| Resolve exact source and evidence layout | Bind the source revision and evidence paths. | 1 | success |
| Install CI runtime dependencies | Install the required Python packages. | 2 | success |
| Retrieve exact promotion ancestry | Retrieve promotion ancestry only for a promotion. | — | skipped |
| Run selected project items | Resolve and execute the selected work; this request selects 25 CAD targets, no software test modules. | 104 | success |
| Retain complete full development candidate evidence | Retain full-catalog candidate proof only if eligible. | — | skipped |
| Retain successful stable promotion receipt | Retain promotion receipt only for a stable promotion. | — | skipped |
| Summarize CAD verification and performance | Produce verification and timing summary. | 0 | success |
| Upload current performance evidence | Retain machine-readable timing and verification evidence. | 1 | success |
| Retain current PR verification evidence | Retain the exact candidate's verification results. | 1 | success |
| Detect rolling test output | Find the requested TEST package; refuse missing output. | 0 | success |
| Upload TEST CAD candidate | Upload the verified CAD files for read-only rendering. | 3 | success |
| Post Set up Python | Clean up the action's local state. | 0 | success |
| Post Check out source | Clean up the action's local state. | 0 | success |
| Complete job | Close the runner job. | 0 | success |
| **catalog-qualification** | Complete job | — | skipped |
| **build** | Complete job | — | skipped |
| **schedule-qualification** | Complete job | — | skipped |
| **pages-review** | Complete job | 16 | success |
| Set up job | Initialize the runner job. | 1 | success |
| Check out exact candidate renderer | Use the candidate's exact renderer revision. | 2 | success |
| Download exact candidate CAD output | Retrieve the CAD outputs verified by this candidate. | 1 | success |
| Run actions/setup-python@v7 | Prepare Python for the job. | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Install the required Python packages. | 1 | success |
| Check whether previous CAD output is needed | Determine whether presentation-only reuse needs earlier CAD output. | 0 | success |
| Check out accepted DEV fallback | Retrieve accepted fallback CAD only when required. | — | skipped |
| Check out previous preview of this review only | Retrieve prior review output only when required. | — | skipped |
| Run peaceiris/actions-hugo@v3 | Prepare Hugo to render the website. | 1 | success |
| Render requested TEST review | Render this review from its verified CAD files. | 4 | success |
| Upload static Pages package | Retain the static package for trusted publication. | 3 | success |
| Post Run actions/setup-python@v7 | Clean up the action's local state. | 0 | success |
| Post Check out exact candidate renderer | Clean up the action's local state. | 1 | success |
| Complete job | Close the runner job. | 0 | success |

### Pages publication — [50496401122](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496401122)

Status: completed/success. Start to last recorded update: 28 s (not final wall time for incomplete runs).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **publish** | Complete job | 20 | success |
| Set up job | Initialize the runner job. | 1 | success |
| Check out exact trusted publisher | Use trusted MAIN publication code. | 1 | success |
| Run actions/setup-python@v7 | Prepare Python for the job. | 1 | success |
| Configure Git for the trusted writer | Prepare the authorized Git writer. | 0 | success |
| Validate and publish authorized static scope | Validate exact source and artifact identity, write only the authorized review scope. | 15 | success |
| Post Run actions/setup-python@v7 | Clean up the action's local state. | 0 | success |
| Post Check out exact trusted publisher | Clean up the action's local state. | 1 | success |
| Complete job | Close the runner job. | 0 | success |
| **reconcile** | Complete job | — | skipped |

### pages build and deployment — [50496442854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496442854)

Status: completed/success. Start to last recorded update: 38 s (not final wall time for incomplete runs).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **build** | Complete job | 12 | success |
| Set up job | Initialize the runner job. | 1 | success |
| Checkout | Retrieve the required revision. | 5 | success |
| Upload artifact | Package static files for Pages deployment. | 3 | success |
| Post Checkout | Clean up the action's local state. | 0 | success |
| Complete job | Close the runner job. | 0 | success |
| **report-build-status** | Complete job | 4 | success |
| Set up job | Initialize the runner job. | 0 | success |
| Report Build Status | Report the Pages build status. | 0 | success |
| Complete job | Close the runner job. | 0 | success |
| **deploy** | Complete job | 9 | success |
| Set up job | Initialize the runner job. | 0 | success |
| Deploy to GitHub Pages | Deploy the static site to the public endpoint. | 7 | success |
| Complete job | Close the runner job. | 0 | success |

### Nested pipeline and CAD work

Total build pipeline 102.77 s. CAD build and verification 84.89 s. The three workers' times and inclusive model phases overlap; do not sum them to calculate elapsed time. The 25 target inventory differs from the preceding 82-case baseline. Missing scheduling hints: seven new target IDs; no scheduling change was made.

| Phase | Purpose | Calls | Failures | Seconds |
| --- | --- | ---: | ---: | ---: |
| prepare_runtime | Prepare the pinned wheel and runtime image; includes the overlapping preparation tasks below. | — | — | 10.02 |
| docker_pull | Fetch the runtime image. | — | — | 8.91 |
| forge_wheel | Prepare the pinned CBPF wheel. | — | — | 10.02 |
| docker_inspect | Check the runtime image identity. | — | — | 0.03 |
| docker_run | Run the container, including setup and CAD batch. | — | — | 92.75 |
| finalize_plan | Finalize the completed plan. | — | — | 0.00 |
| focused_model_checks | Execute independent model-specific checks, including the MFT geometry and reference witnesses. | 5 | 0 | 62.50 |
| execute_model | Create the CAD geometry. | 25 | 0 | 56.76 |
| parameter_verification | Check saved document parameter behavior. | 23 | 0 | 52.55 |
| parameter_edit | Apply individual saved document edits. | 49 | 0 | 37.49 |
| snapshot | Render required nominal, detail and configuration images. | 49 | 0 | 18.89 |
| edited_assembly_save_reopen | Save and reopen edited assemblies. | 5 | 0 | 12.45 |
| measure_save | Measure and save generated CAD. | 25 | 0 | 11.57 |
| export_stl | Export configured printable meshes. | 15 | 0 | 11.06 |
| verify_document_reset_open | Reset and reopen saved CAD for verification. | 29 | 0 | 2.79 |
| load_model | Load model source. | 25 | 0 | 1.24 |
| reference_verification | Verify independent retained reference geometry. | 1 | 0 | 0.59 |
| reference_compare | Compare reference and candidate geometry. | 1 | 0 | 0.53 |
| build_document_reset | Reset the CAD document for the next target. | 25 | 0 | 0.49 |
| export_step | Export STEP. | 25 | 0 | 0.25 |
| reference_import | Import the retained independent reference. | 1 | 0 | 0.02 |
| reference_document_reset_open | Reset and reopen the saved document after reference work. | 1 | 0 | 0.02 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 133.09 | 67.73 | passed |
| 2 | 10 | 73.53 | 84.70 | passed |
| 3 | 14 | 73.82 | 74.27 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 67.40 | 5 | 3 | 195 | 39 |
| guide-rail-square | 35.49 | 5 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 25.99 | 3 | 0 | 0 | 13 |
| guide-rail-square-base | 15.58 | 3 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 13.56 | 9 | 10 | 100 | 19 |
| mft-support-frame-assembly | 10.44 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 10.14 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 9.72 | 2 | 0 | 0 | 0 |
| mft-rail-support-bracket | 9.31 | 14 | 0 | 0 | 0 |
| mft-guide-rail-800 | 6.97 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 3.66 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 3.41 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 3.39 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.34 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 2.18 | 8 | 0 | 0 | 17 |
| mft-bench-dog-installed | 1.34 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.11 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-front | 1.00 | 0 | 1 | 6 | 1 |
| mft-fence-stop | 0.69 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.48 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.45 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.43 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.36 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.35 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.34 | 0 | 0 | 0 | 0 |

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 49 | 37.49 |
| inspect.interference | 34 | 26.49 |
| inspect.compare | 3 | 13.96 |
| file.insert_step | 3 | 11.52 |
| file.export | 40 | 11.31 |
| doc.open | 36 | 3.59 |
| model.faces | 90 | 3.49 |
| file.new | 61 | 1.13 |
| view.pick | 15 | 0.89 |
| model.edges | 15 | 0.44 |
| parameters.list | 227 | 0.31 |
| document.revision | 122 | 0.26 |
| appearance.list | 195 | 0.16 |
| assembly.mass_properties | 80 | 0.15 |
| component.list | 88 | 0.08 |
| document.inspect | 61 | 0.05 |
| config.activate | 4 | 0.04 |
| material.inspect | 45 | 0.04 |
| config.table | 7 | 0.01 |
| explode.list | 4 | 0.01 |
| explode.show | 8 | 0.01 |
| timeline.inspect | 5 | 0.00 |
| assembly.bom | 3 | 0.00 |
| solid.move | 1 | 0.00 |

Direct SolidCraft RPC times cover catalog-issued operations only; generation-command timings inside execute_model are not instrumented separately. The complete permanent review must add the new DEV runs and final deployment once available, and distinguish them from this candidate. No performance gain is asserted.

## Appendix D — Previous DEV baseline measurements
The original evidence below is retained verbatim for comparison. Its historical scope is different.

## Baseline timing record for the corrected delivery

The previous permanent revision `f7933e2e8fd523768b0aafe89740f2a3379dbe14` generated the **old** MFT and excluded both parked owners. Its timings below are retained as a baseline for understanding work and overhead, not as successful delivery of the new designs. Its 82-case inventory will differ from the corrected candidate. GitHub step timestamps have whole-second resolution; zero means below that resolution, not necessarily zero work. Skipped steps have no measured execution. Jobs and nested CAD phases overlap; do not sum them into elapsed wall time.

### CI dev — [50494313007](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50494313007)

Run result success; recorded start-to-last-update 227 s. Creation-to-run-start 0 s (not a complete runner queue measurement).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **schedule-qualification** | Complete job | 3 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| Require exact scheduled revision | Refuse a mismatched or invalid source revision. | 1 | success |
| Dispatch independent impacted catalog regression | Request the separate nonpublishing verification gate. | 1 | success |
| Complete job | Close the runner job. | 0 | success |
| **build** | Complete job | 202 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 2 | success |
| Check out source | Retrieve the selected source or generated website revision. | 2 | success |
| Set up Python | Prepare the pinned Python environment. | 0 | success |
| Resolve exact source and evidence layout | Bind the checked-out revision and evidence paths. | 2 | success |
| Install CI runtime dependencies | Install the Python dependencies required by the job. | 4 | success |
| Require exact permanent source | Refuse a mismatched or invalid source revision. | 1 | success |
| Run selected project items | Run selected software tests and CAD pipeline under the resolved profile. | 161 | success |
| Summarize CAD verification and performance | Produce a readable verification and measured performance summary. | 0 | success |
| Upload current performance evidence | Retain timing and verification evidence as an artifact. | 3 | success |
| Retain stable publication verification decision | Retain a stable publication decision; not applicable to DEV. | — | skipped |
| Publish build scope | Write verified CAD output into the corresponding generated branch scope. | 18 | success |
| Dispatch Pages | Request the website renderer for the completed build. | 5 | success |
| Post Set up Python | Action cleanup; release checkout or runtime state. | 0 | success |
| Post Check out source | Action cleanup; release checkout or runtime state. | 0 | success |
| Complete job | Close the runner job. | 0 | success |
| **ci** | Complete job | — | skipped |
| **catalog-qualification** | Complete job | — | skipped |
| **pages-review** | Complete job | — | skipped |

### Catalog qualification f7933e2e8fd523768b0aafe89740f2a3379dbe14 — [50494327420](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50494327420)

Run result success; recorded start-to-last-update 490 s. Creation-to-run-start 0 s (not a complete runner queue measurement).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **catalog-qualification** | Complete job | 482 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 1 | success |
| Validate requested revision | Refuse a mismatched or invalid source revision. | 0 | success |
| Check out qualified source | Retrieve the exact DEV revision selected for independent verification. | 1 | success |
| Run actions/setup-python@v7 | Prepare the pinned Python environment. | 0 | success |
| Resolve exact source and evidence layout | Bind the checked-out revision and evidence paths. | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Install the Python dependencies required by the job. | 1 | success |
| Require exact qualified DEV source | Refuse a mismatched or invalid source revision. | 1 | success |
| Qualify selected active catalog owners | Run the independent CAD verification for the selected catalog. | 470 | success |
| Retain complete independent qualification for promotion | Preserve complete verification evidence for later promotion. | 2 | success |
| Summarize qualification scope | Record which owners and profiles were checked. | 0 | success |
| Summarize CAD verification and performance | Produce a readable verification and measured performance summary. | 0 | success |
| Retain immutable qualification evidence | Archive the exact independent evidence. | 3 | success |
| Post Run actions/setup-python@v7 | Action cleanup; release checkout or runtime state. | 0 | success |
| Post Check out qualified source | Action cleanup; release checkout or runtime state. | 0 | success |
| Complete job | Close the runner job. | 0 | success |
| **schedule-qualification** | Complete job | — | skipped |
| **build** | Complete job | — | skipped |
| **ci** | Complete job | — | skipped |
| **pages-review** | Complete job | — | skipped |

### Pages — [50494658574](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50494658574)

Run result success; recorded start-to-last-update 41 s. Creation-to-run-start 0 s (not a complete runner queue measurement).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **pages-render** | Complete job | 24 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 1 | success |
| Check out exact lane renderer | Retrieve the renderer at its accepted source revision. | 2 | success |
| Check out only matching durable CAD scope | Retrieve the published CAD tree for this environment only. | 11 | success |
| Run actions/setup-python@v7 | Prepare the pinned Python environment. | 0 | success |
| Run python -m pip install PyYAML==6.0.2 | Install the Python dependencies required by the job. | 2 | success |
| Run peaceiris/actions-hugo@v3 | Install the static-site renderer. | 0 | success |
| Render independent static scope | Build static pages from the exact selected source and CAD scope. | 5 | success |
| Upload static Pages package | Package static files for the trusted writer. | 1 | success |
| Post Run actions/setup-python@v7 | Action cleanup; release checkout or runtime state. | 0 | success |
| Post Check out only matching durable CAD scope | Action cleanup; release checkout or runtime state. | 0 | success |
| Post Check out exact lane renderer | Action cleanup; release checkout or runtime state. | 0 | success |
| Complete job | Close the runner job. | 1 | success |
| **pages** | Complete job | — | skipped |
| **Request trusted publication** | Complete job | 3 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| Send exact completed-run request to MAIN | Request publication of the exact completed renderer artifact. | 1 | success |
| Complete job | Close the runner job. | 0 | success |

### Pages publication — [50494721113](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50494721113)

Run result success; recorded start-to-last-update 43 s. Creation-to-run-start 0 s (not a complete runner queue measurement).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **publish** | Complete job | 26 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 2 | success |
| Check out exact trusted publisher | Retrieve the authorized MAIN writer, not candidate code. | 1 | success |
| Run actions/setup-python@v7 | Prepare the pinned Python environment. | 1 | success |
| Configure Git for the trusted writer | Prepare Git identity and the authorized write operation. | 2 | success |
| Validate and publish authorized static scope | Validate package provenance and update only the authorized website scope. | 16 | success |
| Post Run actions/setup-python@v7 | Action cleanup; release checkout or runtime state. | 0 | success |
| Post Check out exact trusted publisher | Action cleanup; release checkout or runtime state. | 0 | success |
| Complete job | Close the runner job. | 0 | success |
| **reconcile** | Complete job | — | skipped |

### pages build and deployment — [50494790640](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50494790640)

Run result success; recorded start-to-last-update 51 s. Creation-to-run-start 0 s (not a complete runner queue measurement).

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **build** | Complete job | 7 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 1 | success |
| Checkout | Retrieve the selected source or generated website revision. | 3 | success |
| Upload artifact | Package the static site for deployment. | 2 | success |
| Post Checkout | Action cleanup; release checkout or runtime state. | 0 | success |
| Complete job | Close the runner job. | 0 | success |
| **report-build-status** | Complete job | 7 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 0 | success |
| Report Build Status | Report the Pages build status to GitHub. | 3 | success |
| Complete job | Close the runner job. | 0 | success |
| **deploy** | Complete job | 11 | success |
| Set up job | Allocate the job environment and initialize runner actions. | 2 | success |
| Deploy to GitHub Pages | Deploy the static site to the public Pages service. | 7 | success |
| Complete job | Close the runner job. | 0 | success |

### Ordinary DEV baseline: nested CAD phases

Total build pipeline time: **131.26 s**; status: **passed**.

CAD build and verification time: **117.55 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **82**.

| Measured phase | Purpose | Calls | Failures | Seconds |
| --- | --- | ---: | ---: | ---: |
| prepare_runtime | Prepare wheel and container image, concurrently where possible. | — | — | 9.94 |
| docker_pull | Fetch the pinned SolidCraft container image. | — | — | 9.91 |
| forge_wheel | Prepare the pinned CBPF Python wheel. | — | — | 9.40 |
| docker_inspect | Check the runtime image identity. | — | — | 0.03 |
| docker_run | Run the container, including startup, CAD batch and exit. | — | — | 121.32 |
| finalize_plan | Finalize the completed build plan. | — | — | 0.01 |
| execute_model | Create the model in SolidCraft from CBPF. | 82 | 0 | 188.14 |
| snapshot | Capture the requested nominal, detail and configuration views. | 201 | 0 | 52.92 |
| measure_save | Measure and save generated geometry. | 82 | 0 | 34.10 |
| export_stl | Export configured printable mesh files. | 38 | 0 | 18.48 |
| drawing_artifacts | Create and export drawing files. | 4 | 0 | 8.20 |
| baseline_parameter_verification | Check baseline document parameters and nominal values. | 75 | 0 | 4.89 |
| load_model | Load the authored Python model. | 82 | 0 | 4.46 |
| build_document_reset | Reset the CAD document for the next model. | 82 | 0 | 1.77 |
| export_step | Export the STEP geometry. | 82 | 0 | 0.66 |
| joint_baseline | Verify baseline joint state. | 1 | 0 | 0.00 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 28 | 132.22 | 117.33 | passed |
| 2 | 27 | 131.94 | 110.52 | passed |
| 3 | 27 | 131.95 | 108.49 | passed |

### Independent DEV full: nested CAD phases

Total build pipeline time: **413.18 s**; status: **passed**.

CAD build and verification time: **400.93 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **82**.

| Measured phase | Purpose | Calls | Failures | Seconds |
| --- | --- | ---: | ---: | ---: |
| prepare_runtime | Prepare wheel and container image, concurrently where possible. | — | — | 9.46 |
| docker_pull | Fetch the pinned SolidCraft container image. | — | — | 7.83 |
| forge_wheel | Prepare the pinned CBPF Python wheel. | — | — | 9.46 |
| docker_inspect | Check the runtime image identity. | — | — | 0.05 |
| docker_run | Run the container, including startup, CAD batch and exit. | — | — | 403.71 |
| finalize_plan | Finalize the completed build plan. | — | — | 0.01 |
| execute_model | Create the model in SolidCraft from CBPF. | 82 | 0 | 322.56 |
| parameter_verification | Recorded operation; see exact log for its implementation and nested scope. | 75 | 0 | 282.86 |
| focused_model_checks | Recorded operation; see exact log for its implementation and nested scope. | 35 | 0 | 281.59 |
| parameter_edit | Apply the requested saved-document parameter transaction. | 403 | 0 | 162.23 |
| reference_verification | Recorded operation; see exact log for its implementation and nested scope. | 24 | 0 | 100.11 |
| edited_assembly_save_reopen | Recorded operation; see exact log for its implementation and nested scope. | 28 | 0 | 87.02 |
| reference_compare | Recorded operation; see exact log for its implementation and nested scope. | 35 | 0 | 84.04 |
| measure_save | Measure and save generated geometry. | 82 | 0 | 58.26 |
| export_stl | Export configured printable mesh files. | 38 | 0 | 22.79 |
| verify_document_reset_open | Reset and reopen the saved CAD document. | 153 | 0 | 22.08 |
| drawing_artifacts | Create and export drawing files. | 4 | 0 | 11.59 |
| load_model | Load the authored Python model. | 82 | 0 | 8.47 |
| reference_import | Recorded operation; see exact log for its implementation and nested scope. | 25 | 0 | 5.46 |
| snapshot | Capture the requested nominal, detail and configuration views. | 14 | 0 | 5.02 |
| build_document_reset | Reset the CAD document for the next model. | 82 | 0 | 2.20 |
| reference_document_reset_open | Recorded operation; see exact log for its implementation and nested scope. | 24 | 0 | 1.54 |
| export_step | Export the STEP geometry. | 82 | 0 | 0.87 |
| reference_profile | Recorded operation; see exact log for its implementation and nested scope. | 4 | 0 | 0.62 |
| joint_motion | Recorded operation; see exact log for its implementation and nested scope. | 1 | 0 | 0.35 |
| reference_profile_correction | Recorded operation; see exact log for its implementation and nested scope. | 2 | 0 | 0.03 |
| joint_baseline | Verify baseline joint state. | 1 | 0 | 0.00 |

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.33 | 344.14 | passed |
| 2 | 28 | 432.57 | 400.62 | passed |
| 3 | 28 | 432.60 | 395.44 | passed |

The build report cannot time each internal SolidCraft generation command; that gap must remain explicitly unknown. Current corrected candidate is #609; final delivery review must capture its actual steps, failed retry, exact TEST and permanent publication, not substitute these baseline timings.

## Appendix E — Additional lifecycle and skipped workflows

A repository run-list query for 13:59–14:10 UTC returned 24 runs. Seven permanent runs are listed above, four candidate runs are in Appendix C, four additional lifecycle-related runs are below, and nine comment-triggered runs were skipped. These are all observed runs in the window; the exact triggering comment for each skipped workflow was not available. No skipped run is counted as CAD execution.

### Trusted publisher after failed candidate — [50496064719](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496064719)

Start 13:59:39 UTC; last recorded update 14:00:10 UTC; elapsed 31 s; workflow success. This is a lifecycle/publication operation, not a successful CAD build.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[publish](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496064719/job/155809008839)** | Complete job | 12 | success |
| 1. Set up job | Initialize the runner job. | 1 | success |
| 2. Check out exact trusted publisher | Purpose not independently established. | 2 | success |
| 3. Run actions/setup-python@v7 | Prepare Python for the job. | 0 | success |
| 4. Configure Git for the trusted writer | Prepare the authorized Git writer. | 3 | success |
| 5. Validate and publish authorized static scope | Validate the source and artifact identities; publish only authorized output or refuse it. | 2 | success |
| 9. Post Run actions/setup-python@v7 | Clean up the action's local state. | 0 | success |
| 10. Post Check out exact trusted publisher | Clean up the action's local state. | 0 | success |
| 11. Complete job | Close the runner job. | 0 | success |
| **[reconcile](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496064719/job/155809010000)** | Complete job | — | skipped |

### TEST review lifecycle — [50496141441](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496141441)

Start 14:00:22 UTC; last recorded update 14:00:32 UTC; elapsed 10 s; workflow success. This is a lifecycle/publication operation, not a successful CAD build.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[notify](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496141441/job/155809223995)** | Complete job | 2 | success |
| 1. Set up job | Initialize the runner job. | 0 | success |
| 2. Signal review lifecycle change | Notify the trusted process that the TEST review head changed. | 0 | success |
| 3. Complete job | Close the runner job. | 0 | success |

### TEST lifecycle reconciliation — [50496164441](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496164441)

Start 14:00:34 UTC; last recorded update 14:01:12 UTC; elapsed 38 s; workflow success. This is a lifecycle/publication operation, not a successful CAD build.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[reconcile](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496164441/job/155809287229)** | Complete job | 19 | success |
| 1. Set up job | Initialize the runner job. | 2 | success |
| 2. Check out exact trusted publisher | Purpose not independently established. | 2 | success |
| 3. Run actions/setup-python@v7 | Prepare Python for the job. | 1 | success |
| 4. Configure Git for the trusted writer | Prepare the authorized Git writer. | 3 | success |
| 5. Reconcile active TEST reviews | Reconcile the TEST index and current review scope. | 6 | success |
| 9. Post Run actions/setup-python@v7 | Clean up the action's local state. | 0 | success |
| 10. Post Check out exact trusted publisher | Clean up the action's local state. | 1 | success |
| 11. Complete job | Close the runner job. | 0 | success |
| **[publish](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496164441/job/155809288999)** | Complete job | — | skipped |

### Pages build and deployment after reconciliation — [50496234917](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496234917)

Start 14:01:09 UTC; last recorded update 14:01:44 UTC; elapsed 35 s; workflow success. This is a lifecycle/publication operation, not a successful CAD build.

| Job / step | Purpose | Seconds | Result |
| --- | --- | ---: | --- |
| **[build](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496234917/job/155809486839)** | Complete job | 7 | success |
| 1. Set up job | Initialize the runner job. | 1 | success |
| 2. Checkout | Retrieve the required revision. | 2 | success |
| 3. Upload artifact | Package the static files for Pages deployment. | 2 | success |
| 6. Post Checkout | Clean up the action's local state. | 0 | success |
| 7. Complete job | Close the runner job. | 0 | success |
| **[deploy](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496234917/job/155809550035)** | Complete job | 11 | success |
| 1. Set up job | Initialize the runner job. | 2 | success |
| 2. Deploy to GitHub Pages | Deploy the static site to the public endpoint. | 7 | success |
| 3. Complete job | Close the runner job. | 0 | success |
| **[report-build-status](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496234917/job/155809550149)** | Complete job | 7 | success |
| 1. Set up job | Initialize the runner job. | 0 | success |
| 2. Report Build Status | Report Pages build status. | 4 | success |
| 3. Complete job | Close the runner job. | 0 | success |

### Comment-triggered workflows with no executed jobs

| Workflow | Run | Start UTC | Recorded elapsed (s) | Result |
| --- | --- | --- | ---: | --- |
| Merge policy | [50496332550](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496332550) | 14:02:07 | 1 | skipped; no executed steps |
| Branch cleanup | [50496332509](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496332509) | 14:02:07 | 9 | skipped; no executed steps |
| Merge policy | [50496570545](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496570545) | 14:04:31 | 1 | skipped; no executed steps |
| Branch cleanup | [50496570546](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496570546) | 14:04:31 | 1 | skipped; no executed steps |
| Branch cleanup | [50496584786](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496584786) | 14:04:40 | 1 | skipped; no executed steps |
| Merge policy | [50496732800](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496732800) | 14:06:06 | 1 | skipped; no executed steps |
| Branch cleanup | [50496732761](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496732761) | 14:06:06 | 11 | skipped; no executed steps |
| Merge policy | [50496734985](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496734985) | 14:06:08 | 0 | skipped; no executed steps |
| Branch cleanup | [50496734841](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496734841) | 14:06:08 | 8 | skipped; no executed steps |
