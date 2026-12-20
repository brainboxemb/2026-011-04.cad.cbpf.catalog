# Final engineering review — individual part releases, CI audit and MFT dimensions

Accepted MAIN: 19 December 2026. Changes [0219](../../changes/0219-individual-target-release.md), [0223](../../changes/0223-ci-architecture-boundary-audit.md) and [0225](../../changes/0225-mft-one-metre-cutting-range.md). This retrospective records existing work; it does not allocate a new milestone.

## 1. Objective

Allow the owner to release one public CAD part independently, complete the CI architecture investigation, and deliver an MFT with practical timber dimensions and a nominal one-metre cutting range.

## 2. Previous situation

Releases selected an entire source owner, so an assembly-local part could not receive its own version. Several old publication routes remained alongside their replacements. The MFT fence used derived board lengths and its cutting datum was too far left.

## 3. Problem

The release selector coupled unrelated product versions. The overlapping CI routes and broad impact rules can execute unrelated work. For the MFT, fractional board lengths complicate woodworking and the previous stop range did not meet the requested nominal distance.

## 4. Implemented changes

| Change | Delivered behaviour |
| --- | --- |
| 0219 | A public target ID is the default release selection. An explicit family selection retains the former complete family package. The package keeps the selected output and declared generated inputs, source closure, exact full proof and independent version. Pages displays releases on the matching target. |
| 0223 | The audit identifies six concrete CI and publication issues. It records prerequisites for removing old routes and the report-only selection defect. No implementation or deletion is authorized by the audit alone. |
| 0225 | Rear board 800 × 18 × 65 mm; two low boards 200 × 18 × 45 mm; 20 mm fence projection. Nominal distance from the leftmost fully supported stop face to guide edge: 1000 mm. The printed locator and stop are adapted; all 22 existing MFT targets remain. |

The initial MFT check detected interference between the rear board and corner insert. A Ø16 × 1 mm shallow recess removes the measured overlap. It is 37 mm from the left end and 13.5 mm above the bottom. The independent volume expectation was changed analytically, not copied from the observed result. No tolerance changed.

## 5. Verification method

The release tests exercise two sibling targets at independent versions, original output bytes, declared dependencies, exact source and proof, and an explicit family package. They refuse private, parked and unknown targets, stale proof, and version collisions. Real-Git fixtures use disposable local repositories; no production package is written. Pages tests check that sibling releases do not appear on the wrong target.

The CI audit compares actual workflow entrypoints, module ownership, test purposes and historical execution. Its candidate runs the CI suite. It does not claim replacement safeguards have already been implemented.

The MFT full checks compare independent dimensions, volumes, fit, nominal interference, saved edits and assembly reopens. The original corrected TEST review inspected eight actual images. Synchronization retained the original CAD blobs. Independent full DEV checks and baseline MAIN checks follow the existing acceptance policy.

## 6. Verification results

| Gate | Reported software test methods | CAD cases | CAD build and verification (s) | Total build pipeline (s) |
| --- | ---: | ---: | ---: | ---: |
| MFT first candidate [50506687468](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50506687468) | None selected | 21/22 (failed) | 80.08 | 100.38 |
| MFT corrected [50507079278](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50507079278) | None selected | 22/22 | 86.14 | 103.28 |
| MFT synchronized [50530392527](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50530392527) | None selected | 22/22 | 73.12 | 91.25 |
| MFT permanent DEV [50531623951](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531623951) | 145 | 22/22 | 43.73 | 60.57 |
| MFT independent full DEV [50531639957](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531639957) | 145 | 22/22 | 109.15 | 122.72 |
| Release synchronized candidate [50531747513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531747513) | 747 | None selected | — | — |
| Release permanent DEV [50531974657](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531974657) | 798 | 84/84 | 184.16 | 195.99 |
| Release independent full DEV [50532005972](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532005972) | 798 | 84/84 | 298.46 | 311.85 |
| CI audit candidate [50532140239](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532140239) | 242 | None selected | — | — |
| Audit permanent DEV [50532721743](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532721743) / independent [50532736050](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532736050) | None selected | None selected | — | — |
| MAIN promotion candidate [50532797788](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532797788) | 798 | 84/84 | 165.22 | 180.75 |
| Permanent MAIN [50533335675](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533335675) | 798 | 84/84 | 128.59 | 143.24 |

All gates after the first MFT candidate succeeded. The 747 and 798 reported method totals include four Hugo-dependent skips; the separate Pages candidates passed. The MAIN candidate retained the existing independent full DEV evidence, rather than performing a second full run. Its actual CAD time is 165.22 s; the retained original full run took 298.46 s.

The MAIN workflow elapsed 268 s from creation to completion. The renderer, authorized publisher and deployment completed successfully. The exact publication receipt matches the accepted MAIN source. See the evidence below.

## 7. Deviations and limitations

- The MFT first candidate failed because the board overlapped the insert by 8.657142857 mm³. The corrected candidate passed without relaxing limits.
- The fence extends 17 mm left of the worktop; the guide extends 23 mm right of it. Nominal margins are 5 mm to the metal ends and 5.2 mm to the low boards. These are design choices, not a measured safe blade path.
- Candidate branches were synchronized after the documentation restructuring. Release documentation was relocated to the current DHF manual. No unrelated CAD or NRK files changed.
- Runner conditions and verification profiles differ. The baseline and full runs are not equivalent speed benchmarks. The accepted full DEV time of 298.46 s and MAIN baseline time of 128.59 s exceed the existing 240 s and 90 s CAD targets. No performance improvement is claimed.
- The CI audit could not establish exhaustive external CLI usage or complete assertion equivalence. Removal of old routes remains separate work. The report-only candidate defect is still open.
- No physical print, loaded strength, saw calibration or manufacturing approval. No actual product release or version was selected. NRK remains parked.

## 8. Conclusion and acceptance

Changes 0219, 0223 and 0225 are accepted on MAIN. The MFT CAD delivery and individual-target release capability met their automated acceptance requirements. The CI audit is accepted as an investigation and decision record, not as implementation of its recommendations. The MAIN and DEV source trees were identical immediately after promotion. The permanent MAIN build and website deployment passed.

## 9. Remaining work

- [#535](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/535): physical MFT checks, including blade/kerf clearance, support, fastening and loaded behaviour.
- [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492): choose a first actual production product and version; confirm provenance.
- [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) and [#259](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/259): implement the bounded report-only selection correction and prove equivalent safeguards before retiring obsolete publication routes. Preserve existing independent verification.
- [#480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/480) / [#481](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/481): parked, no work until explicitly resumed.

## 10. Evidence

| Delivery | Accepted DEV | PR |
| --- | --- | --- |
| MFT | `2a2f9724fdb9004f1599609bf465474dd6982ed6` | [#612](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612) |
| Individual target release | `d3d992f93f2fd101c9ad546c3300b5feda89a26d` | [#581](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581) |
| CI audit | `df8029e4a563e295d5f5e8d91e2c19c0b8228f6f` | [#608](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/608) |
| MAIN promotion | `e01994c5c78ce7f7e939c1a44310e5dfcfb6680b` (MAIN) | [#623](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/623) |

The promotion also contains the already accepted documentation review [#621](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/621) and work-plan reconciliation [#622](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/622). The accepted DEV and MAIN tree is `86786db840591c2c032c1414f99c490cacc02bcf`. MAIN generated build: `b005a67b543dda16ca1bf0f229198637a7a11c49`. MAIN renderer [50533790846](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533790846), authorized publisher [50533902031](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533902031), deployment [50533956854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533956854). The [immutable receipt](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c2f68222e1b58044f9b4e93c8adcca53e07066f5/publication-receipt.json) identifies the exact MAIN source, renderer and generated build.

### Measured job steps and nested timings

The following tables retain the actual workflow measurements. Job and child-step intervals overlap. Zero means the reported timestamp interval rounded to zero seconds, not that no work occurred. A dash means not applicable or skipped. The CAD and pipeline summaries are measured values; direct RPC timings exclude commands within model generation. Uninstrumented operations and unrecorded human effort are unknown. Historical candidate tables describe their original state, not the current delivery.

<details>
<summary>MFT candidate and permanent DEV</summary>

## Candidate review — Change 0225
Source d6f88fe074c954bc9c5c1a5defdbc966b4bf0784: 22/22 CAD targets passed. TEST receipt and deployment confirmed, eight actual images visually inspected. DEV and MAIN unchanged for this change.

800 × 18 × 65 mm rear board, two 200 × 18 × 45 mm low boards, 20 mm fence projection; nominal 1000 mm distance from leftmost fully supported stop face to guide edge. Guide overhang 23 mm right, board overhang 17 mm left, nominal margins 5 mm to steel ends and 5.2 mm to low boards. Locator upright widened to 23 mm. First attempt detected 8.657142857 mm³ interference; corrected with Ø16 × 1 mm shallow inner recess at 37 mm from left end, 13.5 mm above bottom. Independent expected volume adjusted analytically. No tolerance relaxed. Physical blade/kerf, depth, support under load and screw fit are not proven.

### Workflow and actual job/step timings
First attempt failed (21/22, CAD 80.08 s / pipeline 100.38 s); corrected attempt passed (22/22, CAD 86.14 s / pipeline 103.28 s). The successful worker 1 took 85.82 s, assembly 85.59 s. Four scheduling hints remain absent. No equivalent workload regression conclusion. GitHub timestamp resolution is one second; nested and parallel times must not be added.

| Run | Result | Purpose |
|---|---|---|
| 50506687468 | failed | initial CAD candidate, TEST renderer |
| 50506932938 | success | first TEST publication |
| 50506989104 | success | first Pages deployment |
| 50507079212 | success | review lifecycle |
| 50507097047 | success | lifecycle publication |
| 50507149940 | success | lifecycle deployment |
| 50507079278 | success | corrected candidate, TEST renderer |
| 50507324375 | success | exact TEST publication |
| 50507366270 | success | exact Pages deployment |

#### [Run 50506687468](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50506687468)

| Job / step | Purpose | Elapsed s | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 114 | failure |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out source | Retrieve the exact source revision | 2 | success |
| ↳ Set up Python | Prepare the Python interpreter | 0 | success |
| ↳ Resolve exact source and evidence layout | Locate source and retained evidence | 0 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 3 | success |
| ↳ Retrieve exact promotion ancestry | Retrieve ancestry for accepted full evidence | — | skipped |
| ↳ Run selected project items | Execute selected tests and CAD work | 101 | failure |
| ↳ Retain complete full development candidate evidence | Retain the named output | — | skipped |
| ↳ Retain successful stable promotion receipt | Retain the named output | — | skipped |
| ↳ Summarize CAD verification and performance | Record verification and measured performance | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 2 | success |
| ↳ Retain current PR verification evidence | Retain the named output | 1 | success |
| ↳ Detect rolling test output | Execute the named verification or policy check | 0 | success |
| ↳ Upload TEST CAD candidate | Retain the named output | 3 | success |
| ↳ Post Set up Python | Release action resources | — | skipped |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **build** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | 14 | success |
| ↳ Set up job | Prepare the runner | 2 | success |
| ↳ Check out exact candidate renderer | Retrieve the named revision | 1 | success |
| ↳ Download exact candidate CAD output | Retrieve the named artifact | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare the named tool | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare the named tool | 1 | success |
| ↳ Check whether previous CAD output is needed | Execute the named verification or policy check | 0 | success |
| ↳ Check out accepted DEV fallback | Retrieve the named revision | — | skipped |
| ↳ Check out previous preview of this review only | Retrieve the named revision | — | skipped |
| ↳ Run peaceiris/actions-hugo@v3 | Prepare the named tool | 1 | success |
| ↳ Render requested TEST review | Execute the named verification or policy check | 3 | success |
| ↳ Upload static Pages package | Retain the static site package | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 1 | success |
| ↳ Post Check out exact candidate renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |

#### [Run 50507079278](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50507079278)

| Job / step | Purpose | Elapsed s | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 114 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out source | Retrieve the exact source revision | 1 | success |
| ↳ Set up Python | Prepare the Python interpreter | 0 | success |
| ↳ Resolve exact source and evidence layout | Locate source and retained evidence | 0 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 2 | success |
| ↳ Retrieve exact promotion ancestry | Retrieve ancestry for accepted full evidence | — | skipped |
| ↳ Run selected project items | Execute selected tests and CAD work | 104 | success |
| ↳ Retain complete full development candidate evidence | Retain the named output | — | skipped |
| ↳ Retain successful stable promotion receipt | Retain the named output | — | skipped |
| ↳ Summarize CAD verification and performance | Record verification and measured performance | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 1 | success |
| ↳ Retain current PR verification evidence | Retain the named output | 1 | success |
| ↳ Detect rolling test output | Execute the named verification or policy check | 0 | success |
| ↳ Upload TEST CAD candidate | Retain the named output | 2 | success |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | 16 | success |
| ↳ Set up job | Prepare the runner | 2 | success |
| ↳ Check out exact candidate renderer | Retrieve the named revision | 1 | success |
| ↳ Download exact candidate CAD output | Retrieve the named artifact | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare the named tool | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare the named tool | 1 | success |
| ↳ Check whether previous CAD output is needed | Execute the named verification or policy check | 0 | success |
| ↳ Check out accepted DEV fallback | Retrieve the named revision | — | skipped |
| ↳ Check out previous preview of this review only | Retrieve the named revision | — | skipped |
| ↳ Run peaceiris/actions-hugo@v3 | Prepare the named tool | 1 | success |
| ↳ Render requested TEST review | Execute the named verification or policy check | 4 | success |
| ↳ Upload static Pages package | Retain the static site package | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out exact candidate renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |

#### [Run 50507324375](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50507324375)

| Job / step | Purpose | Elapsed s | Result |
|---|---|---:|---|
| **publish** | Job elapsed | 19 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve the trusted writer | 1 | success |
| ↳ Run actions/setup-python@v7 | Prepare the named tool | 0 | success |
| ↳ Configure Git for the trusted writer | Prepare authorized Git publication | 0 | success |
| ↳ Validate and publish authorized static scope | Validate exact scope and update the generated branch | 15 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out exact trusted publisher | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 1 | success |
| **reconcile** | Job elapsed | — | skipped |

#### [Run 50507366270](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50507366270)

| Job / step | Purpose | Elapsed s | Result |
|---|---|---:|---|
| **build** | Job elapsed | 13 | success |
| ↳ Set up job | Prepare the runner | 2 | success |
| ↳ Checkout | Retrieve the named revision | 4 | success |
| ↳ Upload artifact | Retain the named output | 3 | success |
| ↳ Post Checkout | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **report-build-status** | Job elapsed | 4 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Report Build Status | Workflow control (see the linked step) | 1 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **deploy** | Job elapsed | 10 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Deploy to GitHub Pages | Deploy the generated site | 7 | success |
| ↳ Complete job | Finalize the runner | 0 | success |

#### Nested measurements, job 155841721831
Total build pipeline time: **100.38 s**; status: **failed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 12.10 |
| docker_pull | 10.86 |
| forge_wheel | 12.10 |
| docker_inspect | 0.05 |
| docker_run | 88.27 |

Failed build pipeline stage: `docker_run` (`CalledProcessError`).

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **80.08 s**; status: **failed**; workers: **3**; SolidCraft process starts: **5**; variants: **22**.

Source: `38a55627da6ecb8a9a442b6fc845060f6d65ee68`

Scheduling weights: **18/22** variants covered.

Missing scheduling hints: `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 133.09 | 58.09 | failed |
| 2 | 9 | 72.13 | 73.28 | passed |
| 3 | 12 | 72.22 | 79.67 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 57.97 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 45.25 | 3 | 0 | 0 | 13 |
| mft-fence-assembly | 17.94 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 16.88 | 9 | 10 | 100 | 19 |
| mft-rail-support-bracket | 12.23 | 14 | 0 | 0 | 0 |
| mft-guide-rail-800 | 11.80 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 10.89 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 7.18 | 8 | 0 | 0 | 17 |
| mft-worktop-805 | 6.89 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 6.28 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 3.35 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 3.05 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 2.71 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.71 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-front | 1.47 | 0 | 1 | 6 | 1 |
| mft-wood-front-strip | 1.23 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.89 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.85 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.74 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.68 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.48 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.34 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 22 | 0 | 63.14 |
| focused_model_checks | 4 | 0 | 59.82 |
| snapshot | 41 | 0 | 25.68 |
| parameter_edit | 34 | 0 | 24.89 |
| export_stl | 13 | 0 | 15.58 |
| parameter_verification | 19 | 0 | 12.93 |
| measure_save | 22 | 0 | 12.19 |
| reference_verification | 1 | 0 | 2.06 |
| reference_compare | 1 | 0 | 1.72 |
| load_model | 22 | 0 | 1.61 |
| verify_document_reset_open | 23 | 0 | 1.41 |
| build_document_reset | 22 | 0 | 0.31 |
| export_step | 22 | 0 | 0.20 |
| reference_import | 1 | 0 | 0.15 |
| reference_document_reset_open | 1 | 0 | 0.05 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 34 | 24.89 |
| inspect.interference | 15 | 23.90 |
| inspect.compare | 3 | 23.53 |
| file.export | 35 | 15.76 |
| model.faces | 51 | 3.13 |
| doc.open | 25 | 1.20 |
| view.pick | 12 | 0.79 |
| file.new | 47 | 0.33 |
| file.insert_step | 2 | 0.27 |
| parameters.list | 161 | 0.26 |
| document.revision | 94 | 0.17 |
| appearance.list | 125 | 0.15 |
| assembly.mass_properties | 60 | 0.14 |
| component.list | 58 | 0.07 |
| model.edges | 4 | 0.07 |
| material.inspect | 45 | 0.05 |
| document.inspect | 47 | 0.05 |
| config.table | 5 | 0.01 |
| explode.show | 4 | 0.01 |
| timeline.inspect | 5 | 0.01 |
| solid.move | 1 | 0.00 |
| explode.list | 2 | 0.00 |

CPU: INTEL(R) XEON(R) PLATINUM 8573C; affinity: 4; CPU limit: max 100000.



#### Nested measurements, job 155842924509
Total build pipeline time: **103.28 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.42 |
| docker_pull | 9.23 |
| forge_wheel | 9.42 |
| docker_inspect | 0.04 |
| docker_run | 93.86 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **86.14 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **22**.

Source: `d6f88fe074c954bc9c5c1a5defdbc966b4bf0784`

Scheduling weights: **18/22** variants covered.

Missing scheduling hints: `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 133.09 | 85.82 | passed |
| 2 | 9 | 72.13 | 74.42 | passed |
| 3 | 12 | 72.22 | 79.60 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 85.59 | 5 | 3 | 195 | 39 |
| mft-rail-corner-assembly | 37.17 | 3 | 0 | 0 | 13 |
| mft-support-frame-assembly | 16.63 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 15.83 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 14.86 | 9 | 10 | 100 | 19 |
| mft-rail-support-bracket | 14.56 | 14 | 0 | 0 | 0 |
| mft-worktop-805 | 11.12 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 10.81 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 8.98 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 6.13 | 8 | 0 | 0 | 17 |
| mft-cross-rail-259-5 | 3.50 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 3.45 | 0 | 1 | 6 | 1 |
| mft-support-rail-1000 | 2.67 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 1.96 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.35 | 0 | 1 | 6 | 1 |
| mft-wood-front-strip | 0.80 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.80 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.75 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.73 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.65 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.56 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.52 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| focused_model_checks | 5 | 0 | 83.67 |
| execute_model | 22 | 0 | 69.21 |
| parameter_edit | 39 | 0 | 25.61 |
| snapshot | 41 | 0 | 24.49 |
| parameter_verification | 20 | 0 | 18.70 |
| export_stl | 13 | 0 | 13.61 |
| measure_save | 22 | 0 | 11.18 |
| verify_document_reset_open | 26 | 0 | 2.45 |
| load_model | 22 | 0 | 1.60 |
| reference_verification | 1 | 0 | 1.44 |
| reference_compare | 1 | 0 | 1.20 |
| build_document_reset | 22 | 0 | 0.32 |
| export_step | 22 | 0 | 0.22 |
| reference_import | 1 | 0 | 0.08 |
| reference_document_reset_open | 1 | 0 | 0.05 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 22 | 34.92 |
| parameters.change | 39 | 25.61 |
| inspect.compare | 3 | 19.58 |
| file.export | 35 | 13.82 |
| file.insert_step | 3 | 13.53 |
| model.faces | 90 | 4.04 |
| doc.open | 28 | 1.97 |
| view.pick | 15 | 1.07 |
| file.new | 50 | 0.50 |
| parameters.list | 180 | 0.32 |
| model.edges | 15 | 0.31 |
| document.revision | 100 | 0.20 |
| appearance.list | 195 | 0.19 |
| assembly.mass_properties | 68 | 0.16 |
| component.list | 65 | 0.09 |
| material.inspect | 45 | 0.06 |
| document.inspect | 50 | 0.05 |
| config.table | 5 | 0.01 |
| explode.show | 6 | 0.01 |
| solid.move | 1 | 0.00 |
| assembly.bom | 3 | 0.00 |
| explode.list | 3 | 0.00 |
| timeline.inspect | 5 | 0.00 |

CPU: AMD EPYC 9V74 80-Core Processor; affinity: 4; CPU limit: max 100000.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7870078609).

## Permanent DEV MFT build — 50531623951

22/22 CAD targets, 145 Pages tests, CAD 43.73 s, total build pipeline 60.57 s. Exact source 2a2f9724fdb9004f1599609bf465474dd6982ed6.

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **schedule-qualification** | Job elapsed | 3 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Require exact scheduled revision | Workflow control | 0 | success |
| ↳ Dispatch independent impacted catalog regression | Workflow control | 2 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | 100 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out source | Retrieve exact source | 1 | success |
| ↳ Set up Python | Prepare Python | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 1 | success |
| ↳ Require exact permanent source | Refuse stale source | 1 | success |
| ↳ Run selected project items | Execute Pages tests and CAD | 75 | success |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 1 | success |
| ↳ Retain stable publication verification decision | Record successful permanent evidence | — | skipped |
| ↳ Publish build scope | Publish durable CAD artifacts | 16 | success |
| ↳ Dispatch Pages | Start separate renderer | 3 | success |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **ci** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873675639).

## Change 0225 — Synchronized full TEST candidate [50530392527](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50530392527)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 108 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out source | Retrieve exact source revision | 1 | success |
| ↳ Set up Python | Prepare Python | 1 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 4 | success |
| ↳ Retrieve exact promotion ancestry | Workflow control | — | skipped |
| ↳ Run selected project items | Execute selected tests and CAD | 93 | success |
| ↳ Retain complete full development candidate evidence | Workflow control | — | skipped |
| ↳ Retain successful stable promotion receipt | Workflow control | — | skipped |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 2 | success |
| ↳ Retain current PR verification evidence | Retain exact PR verification evidence | 1 | success |
| ↳ Detect rolling test output | Determine review output availability | 0 | success |
| ↳ Upload TEST CAD candidate | Retain exact CAD review package | 2 | success |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | 21 | success |
| ↳ Set up job | Prepare runner | 2 | success |
| ↳ Check out exact candidate renderer | Retrieve exact revision | 2 | success |
| ↳ Download exact candidate CAD output | Workflow control | 3 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 1 | success |
| ↳ Check whether previous CAD output is needed | Workflow control | 0 | success |
| ↳ Check out accepted DEV fallback | Retrieve exact revision | — | skipped |
| ↳ Check out previous preview of this review only | Retrieve exact revision | — | skipped |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render requested TEST review | Workflow control | 5 | success |
| ↳ Upload static Pages package | Retain generated package | 3 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out exact candidate renderer | Release action resources | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |

Timestamp resolution is one second; overlapping jobs and nested durations are not additive. No physical acceptance claimed.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873681867).

## Change 0225 — Independent full DEV [50531639957](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531639957)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **catalog-qualification** | Job elapsed | 151 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Validate requested revision | Workflow control | 0 | success |
| ↳ Check out qualified source | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 1 | success |
| ↳ Require exact qualified DEV source | Check required input or evidence | 1 | success |
| ↳ Qualify selected active catalog owners | Workflow control | 140 | success |
| ↳ Retain complete independent qualification for promotion | Workflow control | — | skipped |
| ↳ Summarize qualification scope | Workflow control | 0 | success |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Retain immutable qualification evidence | Workflow control | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out qualified source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |

Timestamp resolution is one second; overlapping jobs and nested durations are not additive. No physical acceptance claimed.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873682379).

## Change 0225 — DEV renderer [50531796295](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531796295)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **pages-render** | Job elapsed | 28 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out exact lane renderer | Retrieve exact renderer | 2 | success |
| ↳ Check out only matching durable CAD scope | Retrieve generated CAD scope | 14 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render independent static scope | Generate static site | 6 | success |
| ↳ Upload static Pages package | Retain generated package | 1 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 1 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 0 | success |
| ↳ Post Check out exact lane renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | 5 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Send exact completed-run request to MAIN | Request trusted writer | 2 | success |
| ↳ Complete job | Finalize runner | 0 | success |

Timestamp resolution is one second; overlapping jobs and nested durations are not additive. No physical acceptance claimed.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873682941).

## Change 0225 — Trusted DEV publication [50531872465](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531872465)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **publish** | Job elapsed | 16 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve trusted writer | 1 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Configure Git for the trusted writer | Prepare authorized Git writer | 2 | success |
| ↳ Validate and publish authorized static scope | Validate and write authorized scope | 10 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out exact trusted publisher | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **reconcile** | Job elapsed | — | skipped |

Timestamp resolution is one second; overlapping jobs and nested durations are not additive. No physical acceptance claimed.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873683456).

## Change 0225 — Pages deployment [50531915452](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531915452)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **build** | Job elapsed | 8 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Checkout | Workflow control | 2 | success |
| ↳ Upload artifact | Retain output | 2 | success |
| ↳ Post Checkout | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **report-build-status** | Job elapsed | 4 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Report Build Status | Workflow control | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **deploy** | Job elapsed | 12 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Deploy to GitHub Pages | Deploy generated Pages site | 8 | success |
| ↳ Complete job | Finalize runner | 0 | success |

Timestamp resolution is one second; overlapping jobs and nested durations are not additive. No physical acceptance claimed.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873683938).

## Run 50530392527 — reported build phases, workers, models and operations

Total build pipeline time: **91.25 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.83 |
| docker_pull | 7.46 |
| forge_wheel | 9.83 |
| docker_inspect | 0.04 |
| docker_run | 81.41 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **73.12 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **22**.

Source: `ed1b3d4552982148e4ffd68830e6da6c0455a253`

Scheduling weights: **18/22** variants covered.

Missing scheduling hints: `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 133.09 | 72.84 | passed |
| 2 | 9 | 72.13 | 62.69 | passed |
| 3 | 12 | 72.22 | 66.48 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 72.61 | 5 | 3 | 195 | 39 |
| mft-rail-corner-assembly | 32.81 | 3 | 0 | 0 | 13 |
| mft-support-frame-assembly | 13.67 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 12.83 | 9 | 10 | 100 | 19 |
| mft-rail-support-bracket | 11.54 | 14 | 0 | 0 | 0 |
| mft-fence-assembly | 10.84 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 9.52 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 9.49 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 9.36 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 4.52 | 8 | 0 | 0 | 17 |
| mft-cross-rail-259-5 | 2.38 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 2.23 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 2.12 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 2.11 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-front | 1.22 | 0 | 1 | 6 | 1 |
| mft-wood-front-strip | 0.99 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.78 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.66 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.61 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.58 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.43 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.40 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| focused_model_checks | 5 | 0 | 72.84 |
| execute_model | 22 | 0 | 55.51 |
| parameter_edit | 39 | 0 | 21.26 |
| snapshot | 41 | 0 | 18.64 |
| parameter_verification | 20 | 0 | 15.13 |
| export_stl | 13 | 0 | 13.40 |
| measure_save | 22 | 0 | 10.96 |
| verify_document_reset_open | 26 | 0 | 2.24 |
| reference_verification | 1 | 0 | 1.75 |
| reference_compare | 1 | 0 | 1.53 |
| load_model | 22 | 0 | 1.26 |
| build_document_reset | 22 | 0 | 0.32 |
| export_step | 22 | 0 | 0.18 |
| reference_import | 1 | 0 | 0.08 |
| reference_document_reset_open | 1 | 0 | 0.04 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 22 | 28.00 |
| parameters.change | 39 | 21.25 |
| inspect.compare | 3 | 18.68 |
| file.export | 35 | 13.57 |
| file.insert_step | 3 | 10.80 |
| model.faces | 90 | 3.69 |
| doc.open | 28 | 1.81 |
| view.pick | 15 | 0.94 |
| file.new | 50 | 0.44 |
| model.edges | 15 | 0.34 |
| parameters.list | 180 | 0.29 |
| document.revision | 100 | 0.20 |
| appearance.list | 195 | 0.19 |
| assembly.mass_properties | 68 | 0.15 |
| component.list | 65 | 0.08 |
| document.inspect | 50 | 0.06 |
| material.inspect | 45 | 0.04 |
| config.table | 5 | 0.01 |
| timeline.inspect | 5 | 0.01 |
| assembly.bom | 3 | 0.01 |
| explode.show | 6 | 0.01 |
| solid.move | 1 | 0.01 |
| explode.list | 3 | 0.01 |

CPU: Intel(R) Xeon(R) 6973P-C; affinity: 4; CPU limit: max 100000.

The reported times overlap; they are not additive. This is measured pipeline evidence, not physical manufacturing acceptance.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873801897).

## Run 50531623951 — reported build phases, workers, models and operations

Total build pipeline time: **60.57 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.01 |
| docker_pull | 8.98 |
| forge_wheel | 8.48 |
| docker_inspect | 0.03 |
| docker_run | 51.56 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **43.73 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **22**.

Source: `2a2f9724fdb9004f1599609bf465474dd6982ed6`

Scheduling weights: **18/22** variants covered.

Missing scheduling hints: `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 36.13 | 43.48 | passed |
| 2 | 10 | 32.58 | 42.99 | passed |
| 3 | 11 | 32.74 | 39.86 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 43.36 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 14.13 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 10.35 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 9.82 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 9.37 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 6.31 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 5.42 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 4.79 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 3.61 | 0 | 1 | 10 | 1 |
| mft-rail-support-bracket | 3.23 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 3.03 | 0 | 1 | 6 | 1 |
| mft-bench-dog-installed | 2.53 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.05 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.67 | 0 | 1 | 6 | 1 |
| mft-rail-corner-insert | 1.66 | 0 | 0 | 0 | 1 |
| mft-rail-straight-coupler | 0.86 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.85 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.81 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.73 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.70 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.50 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.38 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 22 | 0 | 63.89 |
| snapshot | 41 | 0 | 17.76 |
| export_stl | 13 | 0 | 14.89 |
| measure_save | 22 | 0 | 12.66 |
| load_model | 22 | 0 | 1.60 |
| baseline_parameter_verification | 20 | 0 | 0.42 |
| build_document_reset | 22 | 0 | 0.26 |
| export_step | 22 | 0 | 0.17 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| file.export | 35 | 15.05 |
| inspect.interference | 6 | 11.13 |
| model.faces | 4 | 0.19 |
| appearance.list | 89 | 0.13 |
| file.new | 22 | 0.13 |
| view.pick | 3 | 0.10 |
| parameters.list | 62 | 0.08 |
| document.revision | 44 | 0.06 |
| assembly.mass_properties | 20 | 0.05 |
| component.list | 28 | 0.03 |
| document.inspect | 22 | 0.02 |
| material.inspect | 14 | 0.01 |
| explode.show | 4 | 0.01 |
| explode.list | 2 | 0.00 |

CPU: INTEL(R) XEON(R) PLATINUM 8573C; affinity: 4; CPU limit: max 100000.

The reported times overlap; they are not additive. This is measured pipeline evidence, not physical manufacturing acceptance.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873802763).

## Run 50531639957 — reported build phases, workers, models and operations

Total build pipeline time: **122.72 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 10.85 |
| docker_pull | 8.89 |
| forge_wheel | 10.85 |
| docker_inspect | 0.05 |
| docker_run | 111.87 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **109.15 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **22**.

Source: `2a2f9724fdb9004f1599609bf465474dd6982ed6`

Scheduling weights: **18/22** variants covered.

Missing scheduling hints: `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 133.09 | 108.70 | passed |
| 2 | 9 | 72.13 | 98.51 | passed |
| 3 | 12 | 72.22 | 103.95 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 108.47 | 5 | 3 | 195 | 39 |
| mft-rail-corner-assembly | 56.67 | 3 | 0 | 0 | 13 |
| mft-rail-corner-bracket | 26.96 | 9 | 10 | 100 | 19 |
| mft-fence-assembly | 20.32 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 17.97 | 14 | 0 | 0 | 0 |
| mft-support-frame-assembly | 16.99 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 13.64 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 11.78 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 11.67 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 5.99 | 8 | 0 | 0 | 17 |
| mft-cross-rail-259-5 | 4.31 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 3.78 | 0 | 1 | 6 | 1 |
| mft-support-rail-1000 | 3.35 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 2.01 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.57 | 0 | 1 | 6 | 1 |
| mft-wood-front-strip | 1.49 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.95 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.78 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.68 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.56 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.45 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.33 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| focused_model_checks | 5 | 0 | 131.22 |
| execute_model | 22 | 0 | 87.01 |
| parameter_edit | 39 | 0 | 38.87 |
| parameter_verification | 20 | 0 | 27.65 |
| export_stl | 13 | 0 | 18.37 |
| measure_save | 22 | 0 | 17.24 |
| verify_document_reset_open | 26 | 0 | 3.14 |
| load_model | 22 | 0 | 2.10 |
| reference_verification | 1 | 0 | 1.85 |
| reference_compare | 1 | 0 | 1.64 |
| snapshot | 2 | 0 | 0.65 |
| build_document_reset | 22 | 0 | 0.46 |
| export_step | 22 | 0 | 0.27 |
| reference_import | 1 | 0 | 0.05 |
| reference_document_reset_open | 1 | 0 | 0.04 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 22 | 53.75 |
| parameters.change | 39 | 38.87 |
| inspect.compare | 3 | 33.12 |
| file.insert_step | 3 | 20.44 |
| file.export | 35 | 18.63 |
| model.faces | 90 | 6.19 |
| doc.open | 28 | 2.63 |
| view.pick | 15 | 2.10 |
| file.new | 50 | 0.57 |
| model.edges | 15 | 0.51 |
| parameters.list | 180 | 0.44 |
| appearance.list | 195 | 0.27 |
| assembly.mass_properties | 68 | 0.25 |
| document.revision | 100 | 0.22 |
| component.list | 65 | 0.12 |
| material.inspect | 45 | 0.08 |
| document.inspect | 50 | 0.07 |
| config.table | 5 | 0.01 |
| solid.move | 1 | 0.01 |
| timeline.inspect | 5 | 0.01 |
| explode.show | 6 | 0.01 |
| assembly.bom | 3 | 0.01 |
| explode.list | 3 | 0.00 |

CPU: Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz; affinity: 4; CPU limit: max 100000.

The reported times overlap; they are not additive. This is measured pipeline evidence, not physical manufacturing acceptance.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/612#issuecomment-7873803616).

</details>

<details>
<summary>Release candidates and permanent DEV</summary>

Candidate verification passed at exact head 561806e426b57a596f9c47bff2c21eb53752fbf7: CI 50350320106 (354 build, 230 CI and 145 Pages test methods; four Hugo-dependent methods skipped there). Dedicated Pages workflow 50350320077 installed Hugo and passed all seven release navigation tests, plus four license tests. Independent renderer 50350320168 passed. The real-Git fixture publishes two assembly-local sibling targets at the same independent version into a disposable local remote and verifies isolated CAD output inventories and original ZIP bytes. Private/unknown/parked IDs are refused, generated execution inputs and full source closure remain. No production release. The prior documentation promotion #580 is merged; its permanent MAIN run 50350440522 has not yet finished, so retain the current integration boundary.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7848315843).

## Change 0219 — Original release candidate CI [50350320106](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50350320106)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 55 | success |
| ↳ Set up job | Prepare runner | 2 | success |
| ↳ Check out source | Retrieve exact source revision | 1 | success |
| ↳ Set up Python | Prepare Python | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 1 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 1 | success |
| ↳ Retrieve exact promotion ancestry | Workflow control | — | skipped |
| ↳ Run selected project items | Execute selected software tests | 45 | success |
| ↳ Retain complete full development candidate evidence | Workflow control | — | skipped |
| ↳ Retain successful stable promotion receipt | Workflow control | — | skipped |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | — | skipped |
| ↳ Retain current PR verification evidence | Retain exact PR verification evidence | 0 | success |
| ↳ Detect rolling test output | Determine review output availability | 0 | success |
| ↳ Upload TEST CAD candidate | Retain exact CAD review package | — | skipped |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

Historical candidate before DEV synchronization. No production release. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873790293).

## Change 0219 — Original Pages candidate [50350320077](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50350320077)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 28 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 3 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Test release navigation with Hugo | Prepare Hugo | 1 | success |
| ↳ Test model license presentation with Hugo | Prepare Hugo | 0 | success |
| ↳ Resolve Pages verification route | Workflow control | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 11 | success |
| ↳ Verify matching durable scope | Workflow control | 6 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out pull request renderer | Release action resources | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **Request trusted publication** | Job elapsed | — | skipped |
| **pages-render** | Job elapsed | — | skipped |

Historical candidate before DEV synchronization. No production release. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873790793).

## Change 0219 — Original independent Pages candidate [50350320168](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50350320168)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **render** | Job elapsed | 28 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out candidate renderer | Retrieve exact revision | 2 | success |
| ↳ Check out only durable DEV scope | Retrieve exact revision | 10 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 2 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render independent DEV candidate package | Workflow control | 6 | success |
| ↳ Retain static candidate package | Workflow control | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out only durable DEV scope | Release action resources | 0 | success |
| ↳ Post Check out candidate renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

Historical candidate before DEV synchronization. No production release. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873791274).

## Change 0219 — Synchronized release candidate CI [50531747513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531747513)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 44 | success |
| ↳ Set up job | Prepare runner | 2 | success |
| ↳ Check out source | Retrieve exact source revision | 1 | success |
| ↳ Set up Python | Prepare Python | 1 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 1 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 3 | success |
| ↳ Retrieve exact promotion ancestry | Workflow control | — | skipped |
| ↳ Run selected project items | Execute selected software tests and any required CAD | 30 | success |
| ↳ Retain complete full development candidate evidence | Workflow control | — | skipped |
| ↳ Retain successful stable promotion receipt | Workflow control | — | skipped |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | — | skipped |
| ↳ Retain current PR verification evidence | Retain exact PR verification evidence | 0 | success |
| ↳ Detect rolling test output | Determine review output availability | 0 | success |
| ↳ Upload TEST CAD candidate | Retain exact CAD review package | — | skipped |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

747 reported software tests; no CAD selected.
No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873701789).

## Change 0219 — Read-only Pages candidate [50531747404](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531747404)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 25 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 3 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Test release navigation with Hugo | Verify release links and target identity | 1 | success |
| ↳ Test model license presentation with Hugo | Check license display | 0 | success |
| ↳ Resolve Pages verification route | Workflow control | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve generated CAD scope | 8 | success |
| ↳ Verify matching durable scope | Validate exact published scope | 7 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out pull request renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **Request trusted publication** | Job elapsed | — | skipped |
| **pages-render** | Job elapsed | — | skipped |

No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873702277).

## Change 0219 — Independent Pages candidate [50531747740](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531747740)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **render** | Job elapsed | 27 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out candidate renderer | Retrieve exact revision | 1 | success |
| ↳ Check out only durable DEV scope | Retrieve exact revision | 13 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render independent DEV candidate package | Workflow control | 5 | success |
| ↳ Retain static candidate package | Workflow control | 1 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 1 | success |
| ↳ Post Check out only durable DEV scope | Release action resources | 0 | success |
| ↳ Post Check out candidate renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873702823).

## Change 0219 — Permanent DEV baseline [50531974657](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50531974657)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **build** | Job elapsed | 285 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Check out source | Retrieve exact source revision | 2 | success |
| ↳ Set up Python | Prepare Python | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 1 | success |
| ↳ Require exact permanent source | Refuse stale source | 1 | success |
| ↳ Run selected project items | Execute selected software tests and any required CAD | 253 | success |
| ↳ Summarize CAD verification and performance | Record measured results | 1 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 1 | success |
| ↳ Retain stable publication verification decision | Workflow control | — | skipped |
| ↳ Publish build scope | Publish durable CAD artifacts | 21 | success |
| ↳ Dispatch Pages | Start separate renderer | 2 | success |
| ↳ Post Set up Python | Release action resources | 1 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | 6 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Require exact scheduled revision | Check required input or evidence | 1 | success |
| ↳ Dispatch independent impacted catalog regression | Workflow control | 4 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **ci** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |

798 reported software tests, all 84 baseline CAD cases passed; CAD 184.16 s, pipeline 195.99 s. The shared CI/Build module impact requires the full active inventory.
No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873703317).

## Change 0219 — Independent full DEV [50532005972](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532005972)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **catalog-qualification** | Job elapsed | 365 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Validate requested revision | Workflow control | 1 | success |
| ↳ Check out qualified source | Retrieve exact revision | 1 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 1 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 3 | success |
| ↳ Require exact qualified DEV source | Check required input or evidence | 1 | success |
| ↳ Qualify selected active catalog owners | Run independent full CAD and software checks | 347 | success |
| ↳ Retain complete independent qualification for promotion | Workflow control | 3 | success |
| ↳ Summarize qualification scope | Workflow control | 0 | success |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Retain immutable qualification evidence | Workflow control | 3 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 1 | success |
| ↳ Post Check out qualified source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

798 reported software tests and 84/84 full CAD cases; CAD 298.46 s, pipeline 311.85 s.
No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873732368).

## Change 0219 — DEV renderer [50532457982](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532457982)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **pages-render** | Job elapsed | 30 | success |
| ↳ Set up job | Prepare runner | 2 | success |
| ↳ Check out exact lane renderer | Retrieve exact renderer | 1 | success |
| ↳ Check out only matching durable CAD scope | Retrieve generated CAD scope | 13 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 2 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render independent static scope | Generate static site | 5 | success |
| ↳ Upload static Pages package | Retain generated package | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 1 | success |
| ↳ Post Check out exact lane renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | 3 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Send exact completed-run request to MAIN | Request trusted writer | 2 | success |
| ↳ Complete job | Finalize runner | 0 | success |

No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873733448).

## Change 0219 — Trusted DEV publication [50532534612](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532534612)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **publish** | Job elapsed | 18 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve trusted writer | 1 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Configure Git for the trusted writer | Prepare authorized Git writer | 0 | success |
| ↳ Validate and publish authorized static scope | Validate and write authorized scope | 13 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out exact trusted publisher | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **reconcile** | Job elapsed | — | skipped |

No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873733928).

## Change 0219 — Pages deployment [50532578762](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532578762)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **build** | Job elapsed | 11 | success |
| ↳ Set up job | Prepare runner | 2 | success |
| ↳ Checkout | Workflow control | 2 | success |
| ↳ Upload artifact | Retain output | 3 | success |
| ↳ Post Checkout | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **deploy** | Job elapsed | 9 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Deploy to GitHub Pages | Deploy generated Pages site | 7 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **report-build-status** | Job elapsed | 4 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Report Build Status | Workflow control | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

No actual product release executed. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873734474).

## Run 50531974657 — reported build phases, workers, models and operations

Total build pipeline time: **195.99 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.06 |
| docker_pull | 7.71 |
| forge_wheel | 9.06 |
| docker_inspect | 0.05 |
| docker_run | 186.91 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **184.16 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `d3d992f93f2fd101c9ad546c3300b5feda89a26d`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 169.43 | passed |
| 2 | 31 | 132.54 | 183.76 | passed |
| 3 | 26 | 132.20 | 168.59 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 48.18 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 36.98 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 34.42 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 25.47 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube | 22.42 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 21.24 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 20.04 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 15.21 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 15.09 | 0 | 0 | 0 | 8 |
| mft-support-frame-assembly | 14.24 | 0 | 0 | 0 | 0 |
| guide-rail-square | 13.64 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 13.58 | 0 | 0 | 0 | 0 |
| latch | 11.62 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 11.19 | 0 | 0 | 0 | 0 |
| hub75-screen | 10.83 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 9.88 | 0 | 0 | 0 | 0 |
| hub75-panel | 9.83 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 8.99 | 0 | 0 | 0 | 0 |
| simple-mft | 8.73 | 0 | 1 | 92 | 1 |
| mft-work-surface-assembly | 8.19 | 0 | 0 | 0 | 0 |
| guide-rail-square-base | 7.13 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 6.24 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 5.73 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 5.67 | 0 | 0 | 0 | 0 |
| wall-hook | 5.56 | 0 | 1 | 4 | 1 |
| mft-worktop-805 | 5.46 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 5.20 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 5.05 | 0 | 0 | 0 | 8 |
| flex-bench-dog | 4.59 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 4.50 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 4.43 | 0 | 1 | 8 | 1 |
| busprint-mount-right-clamp | 4.15 | 0 | 1 | 6 | 1 |
| busprint-drill-template | 3.90 | 0 | 1 | 24 | 1 |
| hub75-frame-coupler-edge | 3.51 | 0 | 0 | 0 | 0 |
| star-knob | 3.40 | 0 | 1 | 1 | 1 |
| mft-rail-corner-bracket | 3.22 | 0 | 1 | 10 | 1 |
| hub75-tube-clamp | 3.11 | 0 | 1 | 2 | 1 |
| wood-leddisplay-v2 | 3.06 | 0 | 0 | 0 | 11 |
| hub75-frame-coupler-center | 3.05 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 2.93 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 2.90 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 2.81 | 0 | 1 | 12 | 1 |
| busprint-drill-template-left | 2.78 | 0 | 1 | 12 | 1 |
| hub75-frame-coupler-corner-right-tube | 2.69 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 2.51 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.50 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 2.47 | 0 | 1 | 6 | 1 |
| corner-bracket-sharp | 2.43 | 0 | 1 | 8 | 1 |
| mounting-rail-m8 | 2.41 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.38 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-corner-left-tube | 2.37 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 2.28 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 2.08 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 2.06 | 0 | 0 | 0 | 0 |
| busprint-mount | 2.06 | 0 | 1 | 12 | 1 |
| hinge | 2.02 | 0 | 0 | 0 | 0 |
| bracket | 2.01 | 0 | 1 | 4 | 1 |
| guide-rail-makita | 1.98 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.96 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 1.95 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.82 | 0 | 1 | 2 | 1 |
| busprint-mount-left-clamp | 1.80 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-left | 1.74 | 0 | 0 | 0 | 0 |
| guide-rail | 1.70 | 0 | 0 | 0 | 0 |
| bolted-flange | 1.68 | 0 | 1 | 14 | 1 |
| mft-wood-guide-stop-rear | 1.48 | 0 | 1 | 6 | 1 |
| csg-cube | 1.41 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.33 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 1.15 | 0 | 0 | 0 | 1 |
| latch-hook | 1.03 | 0 | 0 | 0 | 1 |
| mft-rail-corner-insert | 1.03 | 0 | 0 | 0 | 1 |
| mft-rail-straight-coupler | 1.01 | 0 | 0 | 0 | 0 |
| sample-plate | 0.93 | 0 | 1 | 6 | 1 |
| mft-fence-stop-assembly | 0.88 | 0 | 0 | 0 | 0 |
| vent-plate | 0.86 | 0 | 0 | 0 | 1 |
| mft-fence-stop | 0.80 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.79 | 0 | 0 | 0 | 0 |
| simple-box | 0.72 | 0 | 0 | 0 | 0 |
| plate | 0.61 | 0 | 1 | 8 | 1 |
| mft-wood-front-strip | 0.53 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.50 | 0 | 1 | 2 | 1 |
| hub75-panel-basic | 0.50 | 0 | 0 | 0 | 1 |
| mft-fence-stop-screw | 0.41 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.40 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 295.85 |
| snapshot | 202 | 0 | 69.47 |
| measure_save | 84 | 0 | 53.52 |
| export_stl | 36 | 0 | 24.64 |
| drawing_artifacts | 4 | 0 | 12.09 |
| baseline_parameter_verification | 81 | 0 | 8.58 |
| load_model | 84 | 0 | 8.49 |
| build_document_reset | 84 | 0 | 2.38 |
| export_step | 84 | 0 | 0.81 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 36.92 |
| file.export | 120 | 25.42 |
| model.faces | 67 | 8.68 |
| file.new | 84 | 1.66 |
| view.pick | 24 | 0.67 |
| appearance.list | 375 | 0.47 |
| parameters.list | 246 | 0.39 |
| document.revision | 168 | 0.35 |
| component.list | 108 | 0.16 |
| assembly.mass_properties | 45 | 0.13 |
| document.inspect | 84 | 0.10 |
| config.activate | 4 | 0.04 |
| explode.show | 24 | 0.03 |
| material.inspect | 22 | 0.02 |
| explode.list | 12 | 0.01 |
| sheet.flat_pattern | 4 | 0.01 |
| config.table | 2 | 0.00 |
| joint.inspect | 1 | 0.00 |

CPU: AMD EPYC 7763 64-Core Processor; affinity: 4; CPU limit: max 100000.

The reported times overlap; they are not additive. This is measured pipeline evidence, not a production release.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873806041).

## Run 50532005972 — reported build phases, workers, models and operations

Total build pipeline time: **311.85 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 9.65 |
| docker_pull | 8.31 |
| forge_wheel | 9.65 |
| docker_inspect | 0.02 |
| docker_run | 302.20 |
| finalize_plan | 0.00 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **298.46 s**; status: **passed**; workers: **3**; SolidCraft process starts: **6**; variants: **84**.

Source: `d3d992f93f2fd101c9ad546c3300b5feda89a26d`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 26 | 432.32 | 227.07 | passed |
| 2 | 28 | 432.60 | 257.96 | passed |
| 3 | 30 | 432.34 | 298.17 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 64.50 | 5 | 3 | 195 | 39 |
| wood-leddisplay-v1-detailed | 55.72 | 24 | 0 | 0 | 80 |
| guide-rail-square | 35.54 | 5 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 32.93 | 28 | 0 | 0 | 211 |
| mft-rail-corner-assembly | 31.91 | 3 | 0 | 0 | 13 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 26.41 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 25.50 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2 | 24.43 | 28 | 0 | 0 | 248 |
| hub75-display-frame-2panel-tube | 21.36 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 19.93 | 28 | 0 | 0 | 34 |
| wood-leddisplay-v1 | 19.56 | 24 | 0 | 0 | 111 |
| star-knob-luxury | 17.83 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube-dovetail | 17.63 | 0 | 0 | 0 | 0 |
| wall-hook | 17.38 | 11 | 11 | 44 | 13 |
| plastic-enclosure-pi | 16.34 | 7 | 0 | 0 | 0 |
| corner-bracket | 15.93 | 14 | 20 | 140 | 16 |
| guide-rail-square-base | 15.28 | 3 | 0 | 0 | 0 |
| mft-fence-assembly | 13.41 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 12.43 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 11.44 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 11.16 | 0 | 0 | 0 | 0 |
| star-knob | 10.72 | 12 | 13 | 13 | 25 |
| plastic-enclosure | 10.59 | 9 | 0 | 0 | 19 |
| latch | 10.58 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 9.95 | 9 | 10 | 100 | 19 |
| corner-bracket-chamfer | 9.89 | 14 | 20 | 140 | 16 |
| simple-mft | 9.81 | 0 | 2 | 184 | 5 |
| corner-bracket-sharp | 9.68 | 13 | 18 | 129 | 15 |
| sheet-metal-bracket | 9.30 | 20 | 0 | 0 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 8.80 | 3 | 0 | 0 | 0 |
| hub75-panel | 8.65 | 0 | 2 | 12 | 2 |
| benchdog-clamp | 8.53 | 8 | 0 | 0 | 2 |
| hub75-screen | 8.39 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 8.30 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 7.97 | 15 | 12 | 116 | 0 |
| guide-rail-square-jaw | 7.67 | 2 | 0 | 0 | 0 |
| mft-rail-support-bracket | 7.66 | 14 | 0 | 0 | 0 |
| mft-guide-rail-800 | 7.36 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 6.97 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 6.32 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 6.09 | 3 | 0 | 0 | 0 |
| sample-plate | 5.97 | 5 | 6 | 36 | 6 |
| bolted-flange | 5.68 | 16 | 17 | 266 | 17 |
| mft-work-surface-assembly | 5.03 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 4.91 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-corner-right-tube-receiver | 4.61 | 3 | 0 | 0 | 0 |
| busprint-mount-right-clamp | 4.10 | 4 | 11 | 46 | 6 |
| busprint-drill-template | 4.07 | 2 | 7 | 144 | 4 |
| hub75-tube-clamp | 4.06 | 4 | 5 | 10 | 5 |
| hub75-frame-coupler-center | 3.84 | 3 | 0 | 0 | 0 |
| vent-plate | 3.49 | 16 | 0 | 0 | 33 |
| mft-support-rail-1000 | 3.48 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube-receiver | 3.35 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 3.30 | 3 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube | 3.25 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 3.24 | 2 | 7 | 72 | 4 |
| hub75-frame-coupler-corner-right | 3.24 | 3 | 0 | 0 | 0 |
| mft-rail-corner-insert | 3.11 | 8 | 0 | 0 | 17 |
| mounting-rail-m8-short-length-driven-qualification | 2.90 | 2 | 0 | 0 | 5 |
| hub75-frame-coupler-corner-left-tube | 2.59 | 0 | 0 | 0 | 0 |
| guide-rail-makita | 2.55 | 3 | 0 | 0 | 3 |
| mft-wood-guide-stop-front | 2.33 | 0 | 1 | 6 | 1 |
| mft-cross-rail-259-5 | 2.10 | 0 | 0 | 0 | 0 |
| bracket | 2.09 | 9 | 10 | 40 | 10 |
| csg-cube | 1.94 | 2 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.94 | 4 | 5 | 10 | 5 |
| plate | 1.88 | 10 | 11 | 88 | 11 |
| busprint-mount-left-clamp | 1.82 | 4 | 11 | 46 | 6 |
| guide-rail | 1.60 | 3 | 0 | 0 | 3 |
| mft-wood-guide-stop-rear | 1.39 | 0 | 1 | 6 | 1 |
| busprint-mount | 1.36 | 0 | 2 | 24 | 2 |
| hinge | 0.99 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 0.92 | 0 | 0 | 0 | 0 |
| latch-hook | 0.86 | 0 | 0 | 0 | 1 |
| mft-fence-stop-assembly | 0.75 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 0.74 | 0 | 0 | 0 | 0 |
| mft-wood-rear-strip | 0.59 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.56 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.49 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.48 | 3 | 4 | 8 | 4 |
| mft-rail-straight-coupler | 0.38 | 0 | 0 | 0 | 0 |
| mft-right-extension | 0.36 | 0 | 0 | 0 | 0 |
| simple-box | 0.19 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.16 | 0 | 0 | 0 | 1 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 210.75 |
| parameter_verification | 81 | 0 | 206.18 |
| focused_model_checks | 35 | 0 | 190.31 |
| parameter_edit | 416 | 0 | 123.30 |
| reference_verification | 24 | 0 | 66.47 |
| edited_assembly_save_reopen | 33 | 0 | 63.12 |
| reference_compare | 35 | 0 | 57.43 |
| measure_save | 84 | 0 | 41.51 |
| export_stl | 36 | 0 | 17.93 |
| verify_document_reset_open | 160 | 0 | 15.08 |
| drawing_artifacts | 4 | 0 | 6.94 |
| load_model | 84 | 0 | 5.12 |
| snapshot | 16 | 0 | 4.69 |
| reference_import | 25 | 0 | 3.05 |
| build_document_reset | 84 | 0 | 1.89 |
| reference_document_reset_open | 24 | 0 | 1.01 |
| export_step | 84 | 0 | 0.76 |
| reference_profile | 4 | 0 | 0.43 |
| joint_motion | 1 | 0 | 0.20 |
| reference_profile_correction | 2 | 0 | 0.06 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| parameters.change | 416 | 123.29 |
| inspect.interference | 211 | 109.02 |
| inspect.compare | 37 | 74.21 |
| model.faces | 1019 | 29.10 |
| doc.open | 237 | 25.04 |
| file.insert_step | 29 | 18.69 |
| file.export | 120 | 18.68 |
| file.new | 321 | 3.80 |
| appearance.list | 4224 | 3.75 |
| view.pick | 217 | 3.65 |
| parameters.list | 1554 | 2.24 |
| document.revision | 642 | 1.15 |
| model.edges | 94 | 1.08 |
| config.rule | 4 | 0.86 |
| assembly.mass_properties | 281 | 0.80 |
| component.list | 546 | 0.70 |
| document.inspect | 321 | 0.29 |
| sheet.flat_pattern | 47 | 0.16 |
| config.table | 53 | 0.09 |
| material.inspect | 70 | 0.07 |
| config.activate | 8 | 0.05 |
| timeline.inspect | 42 | 0.05 |
| explode.show | 36 | 0.04 |
| explode.list | 18 | 0.02 |
| assembly.bom | 15 | 0.01 |
| joint.inspect | 9 | 0.01 |
| joint.drive | 6 | 0.00 |
| sheet.rules | 2 | 0.00 |
| solid.move | 1 | 0.00 |

CPU: Intel(R) Xeon(R) 6975P-C; affinity: 4; CPU limit: max 100000.

The reported times overlap; they are not additive. This is measured pipeline evidence, not a production release.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/581#issuecomment-7873806932).

</details>

<details>
<summary>CI audit candidate and permanent DEV</summary>

## Change 0223 — CI audit candidate [50532140239](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532140239)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 33 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out source | Retrieve exact source revision | 1 | success |
| ↳ Set up Python | Prepare Python | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 1 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 1 | success |
| ↳ Retrieve exact promotion ancestry | Workflow control | — | skipped |
| ↳ Run selected project items | Execute 242 CI module tests | 24 | success |
| ↳ Retain complete full development candidate evidence | Workflow control | — | skipped |
| ↳ Retain successful stable promotion receipt | Workflow control | — | skipped |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | — | skipped |
| ↳ Retain current PR verification evidence | Workflow control | 0 | success |
| ↳ Detect rolling test output | Workflow control | 0 | success |
| ↳ Upload TEST CAD candidate | Retain output | — | skipped |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

242 reported CI tests; no CAD selected.
No implementation change or deletion accepted. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/608#issuecomment-7873753310).

## Change 0223 — Permanent DEV [50532721743](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532721743)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **schedule-qualification** | Job elapsed | 3 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Require exact scheduled revision | Check required input or evidence | 0 | success |
| ↳ Dispatch independent impacted catalog regression | Workflow control | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **build** | Job elapsed | 12 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out source | Retrieve exact source revision | 1 | success |
| ↳ Set up Python | Prepare Python | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 1 | success |
| ↳ Require exact permanent source | Refuse stale source | 1 | success |
| ↳ Run selected project items | Execute selected tests (none on the permanent audit-only scope) | 3 | success |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | — | skipped |
| ↳ Retain stable publication verification decision | Workflow control | — | skipped |
| ↳ Publish build scope | Publish durable CAD artifacts | 0 | success |
| ↳ Dispatch Pages | Start separate renderer | 3 | success |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **ci** | Job elapsed | — | skipped |
| **catalog-qualification** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

No software or CAD selected by the permanent audit-only change.
No implementation change or deletion accepted. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/608#issuecomment-7873753770).

## Change 0223 — Independent DEV [50532736050](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532736050)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **catalog-qualification** | Job elapsed | 10 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Validate requested revision | Workflow control | 0 | success |
| ↳ Check out qualified source | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 1 | success |
| ↳ Require exact qualified DEV source | Check required input or evidence | 1 | success |
| ↳ Qualify selected active catalog owners | Apply independent changed-input selection | 2 | success |
| ↳ Retain complete independent qualification for promotion | Workflow control | — | skipped |
| ↳ Summarize qualification scope | Workflow control | 1 | success |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Retain immutable qualification evidence | Workflow control | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 1 | success |
| ↳ Post Check out qualified source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **schedule-qualification** | Job elapsed | — | skipped |
| **ci** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |

No software or CAD selected by the permanent audit-only change.
No implementation change or deletion accepted. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/608#issuecomment-7873754351).

## Change 0223 — DEV renderer [50532749163](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532749163)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **pages-render** | Job elapsed | 23 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out exact lane renderer | Retrieve exact renderer | 1 | success |
| ↳ Check out only matching durable CAD scope | Retrieve generated CAD scope | 12 | success |
| ↳ Run actions/setup-python@v7 | Workflow control | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Workflow control | 0 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Workflow control | 1 | success |
| ↳ Render independent static scope | Generate static site | 5 | success |
| ↳ Upload static Pages package | Retain generated package | 1 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 0 | success |
| ↳ Post Check out exact lane renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | 5 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Send exact completed-run request to MAIN | Request trusted writer | 1 | success |
| ↳ Complete job | Finalize runner | 0 | success |

No implementation change or deletion accepted. Timestamp resolution is one second; parallel durations are not additive.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/608#issuecomment-7873755290).

</details>

<details>
<summary>MAIN promotion candidate and integration</summary>

## MAIN promotion candidate — 50532797788

798 reported software test methods, including four Hugo-dependent skips; separate Pages candidate passed. 84/84 CAD cases passed in the candidate (165.22 s CAD; 180.75 s pipeline). The separate full evidence retained from DEV run 50532005972 covers 84/84 cases, CAD 298.46 s and pipeline 311.85 s. Those original full times are not additional candidate execution.

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **ci** | Job elapsed | 256 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Check out source | Retrieve exact candidate | 1 | success |
| ↳ Set up Python | Prepare Python | 0 | success |
| ↳ Resolve exact source and evidence layout | Resolve inputs and evidence paths | 0 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 1 | success |
| ↳ Retrieve exact promotion ancestry | Retrieve accepted full evidence ancestry | 1 | success |
| ↳ Run selected project items | Execute software suites and candidate CAD; validate reusable full evidence | 242 | success |
| ↳ Retain complete full development candidate evidence | Workflow control | — | skipped |
| ↳ Retain successful stable promotion receipt | Retain promotion decision and proof | 2 | success |
| ↳ Summarize CAD verification and performance | Record measured results | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 3 | success |
| ↳ Retain current PR verification evidence | Retain exact PR verification evidence | 3 | success |
| ↳ Detect rolling test output | Determine review availability | — | skipped |
| ↳ Upload TEST CAD candidate | Retain review package | — | skipped |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **catalog-qualification** | Job elapsed | — | skipped |
| **schedule-qualification** | Job elapsed | — | skipped |
| **build** | Job elapsed | — | skipped |
| **pages-review** | Job elapsed | — | skipped |

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/623#issuecomment-7873818112).

## Run 50532797788 — actual promotion candidate build phases, workers, models and operations

Total build pipeline time: **180.75 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 8.77 |
| docker_pull | 8.12 |
| forge_wheel | 8.77 |
| docker_inspect | 0.05 |
| docker_run | 171.97 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **165.22 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `df8029e4a563e295d5f5e8d91e2c19c0b8228f6f`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 149.93 | passed |
| 2 | 31 | 132.54 | 164.87 | passed |
| 3 | 26 | 132.20 | 150.57 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 42.98 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 34.24 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 31.31 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 20.82 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel-tube | 20.70 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 19.72 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel | 17.32 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 13.45 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 13.33 | 0 | 0 | 0 | 8 |
| guide-rail-square | 12.67 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 12.16 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 11.55 | 0 | 0 | 0 | 0 |
| hub75-screen | 10.21 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 10.18 | 0 | 0 | 0 | 0 |
| latch | 9.73 | 0 | 0 | 0 | 0 |
| hub75-panel | 8.94 | 0 | 1 | 6 | 1 |
| mft-guide-rail-800 | 8.77 | 0 | 0 | 0 | 0 |
| mft-work-surface-assembly | 7.55 | 0 | 0 | 0 | 0 |
| simple-mft | 7.51 | 0 | 1 | 92 | 1 |
| wall-hook | 6.58 | 0 | 1 | 4 | 1 |
| guide-rail-square-base | 6.54 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube-receiver | 6.27 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 5.30 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 5.23 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v1 | 5.18 | 0 | 0 | 0 | 8 |
| mft-worktop-805 | 5.04 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 4.67 | 0 | 0 | 0 | 0 |
| busprint-mount-assembly | 4.40 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 4.35 | 0 | 0 | 0 | 0 |
| star-knob | 4.22 | 0 | 1 | 1 | 1 |
| busprint-drill-template-right | 3.73 | 0 | 1 | 12 | 1 |
| mft-rail-corner-bracket | 3.59 | 0 | 1 | 10 | 1 |
| corner-bracket-chamfer | 2.90 | 0 | 1 | 8 | 1 |
| busprint-drill-template | 2.78 | 0 | 1 | 24 | 1 |
| mft-wood-guide-stop-front | 2.75 | 0 | 1 | 6 | 1 |
| wood-leddisplay-v2 | 2.72 | 0 | 0 | 0 | 11 |
| busprint-mount | 2.69 | 0 | 1 | 12 | 1 |
| busprint-mount-right-clamp | 2.67 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-corner-right-tube | 2.67 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge | 2.63 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp | 2.53 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-center | 2.49 | 0 | 0 | 0 | 0 |
| mft-cross-rail-259-5 | 2.47 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 2.46 | 0 | 1 | 12 | 1 |
| benchdog-clamp | 2.38 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 2.36 | 0 | 0 | 0 | 0 |
| plastic-enclosure-pi | 2.31 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 2.29 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 2.22 | 0 | 0 | 0 | 0 |
| corner-bracket | 2.19 | 0 | 1 | 8 | 1 |
| corner-bracket-sharp | 2.09 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.97 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 1.91 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 1.88 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 1.86 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 1.80 | 0 | 0 | 0 | 0 |
| bolted-flange | 1.79 | 0 | 1 | 14 | 1 |
| bracket | 1.70 | 0 | 1 | 4 | 1 |
| guide-rail-makita | 1.69 | 0 | 0 | 0 | 0 |
| hub75-tube-clamp-male | 1.58 | 0 | 1 | 2 | 1 |
| hub75-frame-coupler-corner-left | 1.56 | 0 | 0 | 0 | 0 |
| hinge | 1.54 | 0 | 0 | 0 | 0 |
| sheet-metal-bracket | 1.43 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 1.39 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.38 | 0 | 1 | 6 | 1 |
| mft-wood-guide-stop-rear | 1.35 | 0 | 1 | 6 | 1 |
| guide-rail | 1.24 | 0 | 0 | 0 | 0 |
| csg-cube | 1.13 | 0 | 0 | 0 | 0 |
| mft-fence-stop | 1.11 | 0 | 0 | 0 | 0 |
| simple-box | 1.01 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 0.96 | 0 | 0 | 0 | 1 |
| sample-plate | 0.92 | 0 | 1 | 6 | 1 |
| mft-rail-straight-coupler | 0.91 | 0 | 0 | 0 | 0 |
| vent-plate | 0.86 | 0 | 0 | 0 | 1 |
| latch-hook | 0.85 | 0 | 0 | 0 | 1 |
| plastic-enclosure | 0.85 | 0 | 0 | 0 | 1 |
| plate | 0.84 | 0 | 1 | 8 | 1 |
| mft-wood-rear-strip | 0.77 | 0 | 0 | 0 | 0 |
| mft-fence-stop-assembly | 0.67 | 0 | 0 | 0 | 0 |
| mft-fence-stop-screw | 0.56 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.49 | 0 | 0 | 0 | 0 |
| hub75-frame-tube-10mm | 0.49 | 0 | 1 | 2 | 1 |
| hub75-panel-basic | 0.41 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.39 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 269.10 |
| snapshot | 202 | 0 | 63.72 |
| measure_save | 84 | 0 | 47.65 |
| export_stl | 36 | 0 | 21.70 |
| drawing_artifacts | 4 | 0 | 10.90 |
| baseline_parameter_verification | 81 | 0 | 6.58 |
| load_model | 84 | 0 | 6.27 |
| build_document_reset | 84 | 0 | 2.54 |
| export_step | 84 | 0 | 0.74 |
| joint_baseline | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 28.68 |
| file.export | 120 | 22.41 |
| model.faces | 67 | 6.73 |
| file.new | 84 | 1.79 |
| view.pick | 24 | 0.57 |
| appearance.list | 375 | 0.42 |
| parameters.list | 246 | 0.40 |
| document.revision | 168 | 0.39 |
| component.list | 108 | 0.14 |
| assembly.mass_properties | 45 | 0.12 |
| document.inspect | 84 | 0.08 |
| config.activate | 4 | 0.03 |
| explode.show | 24 | 0.03 |
| material.inspect | 22 | 0.02 |
| explode.list | 12 | 0.01 |
| sheet.flat_pattern | 4 | 0.01 |
| config.table | 2 | 0.00 |
| joint.inspect | 1 | 0.00 |

CPU: AMD EPYC 9V74 80-Core Processor; affinity: 4; CPU limit: max 100000.

Full qualification evidence is reused from 50532005972; its 311.85 s original pipeline is not additional work in this candidate. See #581 for the original measured full-run tables. Timings overlap; no arithmetic sum of worker and nested times is valid.

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/623#issuecomment-7873822568).

## Promotion run [50532797850](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50532797850)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **pages** | Job elapsed | 24 | success |
| ↳ Set up job | Prepare runner | 0 | success |
| ↳ Check out pull request renderer | Retrieve exact revision | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare toolchain | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare toolchain | 1 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Prepare toolchain | 1 | success |
| ↳ Test release navigation with Hugo | Prepare toolchain | 0 | success |
| ↳ Test model license presentation with Hugo | Prepare toolchain | 1 | success |
| ↳ Resolve Pages verification route | Execute named verification or policy check | 0 | success |
| ↳ Record deferred rolling review | Workflow control | — | skipped |
| ↳ Check out only matching durable CAD scope | Retrieve exact revision | 11 | success |
| ↳ Verify matching durable scope | Execute named verification or policy check | 6 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 0 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out pull request renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |
| **pages-render** | Job elapsed | — | skipped |
| **Request trusted publication** | Job elapsed | — | skipped |

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/623#issuecomment-7873830732).

## Promotion run [50533310730](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533310730)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **merge** | Job elapsed | 11 | success |
| ↳ Set up job | Prepare runner | 1 | success |
| ↳ Check out policy source | Retrieve exact revision | 1 | success |
| ↳ Set up Python | Prepare toolchain | 0 | success |
| ↳ Execute repository merge policy | Apply authorized source integration policy | 5 | success |
| ↳ Post Set up Python | Release action resources | 1 | success |
| ↳ Post Check out policy source | Release action resources | 0 | success |
| ↳ Complete job | Finalize runner | 0 | success |

[Original evidence comment](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/623#issuecomment-7873831246).

</details>

<details>
<summary>Permanent MAIN build, rendering and publication</summary>

### Permanent MAIN build — [50533335675](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533335675)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **build** | CI job time | 243 | success |
| ↳ Set up job | Prepare the runner | 2 | success |
| ↳ Check out source | Retrieve the exact source revision | 1 | success |
| ↳ Set up Python | Prepare the Python interpreter | 1 | success |
| ↳ Resolve exact source and evidence layout | Locate source and retained evidence | 2 | success |
| ↳ Install CI runtime dependencies | Install test dependencies | 4 | success |
| ↳ Require exact permanent source | Refuse stale source | 1 | success |
| ↳ Run selected project items | Execute selected tests and CAD work | 210 | success |
| ↳ Summarize CAD verification and performance | Record verification and measured performance | 0 | success |
| ↳ Upload current performance evidence | Retain performance artifacts | 3 | success |
| ↳ Retain stable publication verification decision | Record successful permanent verification | 1 | success |
| ↳ Publish build scope | Publish durable CAD artifacts | 13 | success |
| ↳ Dispatch Pages | Start the separate site renderer | 1 | success |
| ↳ Post Set up Python | Release action resources | 0 | success |
| ↳ Post Check out source | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **ci** | CI job time | — | skipped |
| **catalog-qualification** | CI job time | — | skipped |
| **schedule-qualification** | CI job time | — | skipped |
| **pages-review** | CI job time | — | skipped |

### MAIN renderer — [50533790846](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533790846)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **pages-render** | CI job time | 36 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out exact lane renderer | Retrieve the exact renderer | 1 | success |
| ↳ Check out only matching durable CAD scope | Retrieve generated CAD artifacts | 15 | success |
| ↳ Run actions/setup-python@v7 | Prepare the named tool | 0 | success |
| ↳ Run python -m pip install PyYAML==6.0.2 | Prepare the named tool | 5 | success |
| ↳ Run peaceiris/actions-hugo@v3 | Prepare the named tool | 1 | success |
| ↳ Render independent static scope | Generate and validate the scope website | 6 | success |
| ↳ Upload static Pages package | Retain the static site package | 2 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out only matching durable CAD scope | Release action resources | 0 | success |
| ↳ Post Check out exact lane renderer | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **pages** | CI job time | — | skipped |
| **Request trusted publication** | CI job time | 7 | success |
| ↳ Set up job | Prepare the runner | 0 | success |
| ↳ Send exact completed-run request to MAIN | Request trusted publication of the exact package | 6 | success |
| ↳ Complete job | Finalize the runner | 0 | success |

### Trusted MAIN publication — [50533902031](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533902031)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **publish** | CI job time | 21 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Check out exact trusted publisher | Retrieve the trusted writer | 2 | success |
| ↳ Run actions/setup-python@v7 | Prepare the named tool | 0 | success |
| ↳ Configure Git for the trusted writer | Prepare authorized Git publication | 2 | success |
| ↳ Validate and publish authorized static scope | Validate exact scope and update the generated branch | 13 | success |
| ↳ Post Run actions/setup-python@v7 | Release action resources | 0 | success |
| ↳ Post Check out exact trusted publisher | Release action resources | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **reconcile** | CI job time | — | skipped |

### Pages deployment — [50533956854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50533956854)

| Job / step | Purpose | Seconds | Result |
|---|---|---:|---|
| **build** | CI job time | 8 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Checkout | Retrieve the named revision | 2 | success |
| ↳ Upload artifact | Retain the named output | 2 | success |
| ↳ Post Checkout | Release action resources | 1 | success |
| ↳ Complete job | Finalize the runner | 0 | success |
| **deploy** | CI job time | 9 | success |
| ↳ Set up job | Prepare the runner | 1 | success |
| ↳ Deploy to GitHub Pages | Deploy the generated site | 6 | success |
| ↳ Complete job | Finalize the runner | 1 | success |
| **report-build-status** | CI job time | 3 | success |
| ↳ Set up job | Prepare the runner | 0 | success |
| ↳ Report Build Status | Workflow control (see the linked step) | 0 | success |
| ↳ Complete job | Finalize the runner | 0 | success |

### Permanent MAIN measured build phases, workers, models and operations

Total build pipeline time: **143.24 s**; status: **passed**.

| Build pipeline phase | Seconds |
|---|---:|
| prepare_runtime | 11.18 |
| docker_pull | 9.75 |
| forge_wheel | 11.18 |
| docker_inspect | 0.03 |
| docker_run | 132.05 |
| finalize_plan | 0.01 |

Runtime preparation is wall time; wheel, image pull and inspection are included and may overlap.

Local runtime image: `sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`.

Repository digests: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947`

CAD build and verification time: **128.59 s**; status: **passed**; workers: **3**; SolidCraft process starts: **3**; variants: **84**.

Source: `e01994c5c78ce7f7e939c1a44310e5dfcfb6680b`

Scheduling weights: **77/84** variants covered.

Missing scheduling hints: `guide-rail-square`, `guide-rail-square-base`, `guide-rail-square-jaw`, `mft-wood-front-strip`, `mft-wood-guide-stop-front`, `mft-wood-guide-stop-rear`, `mft-wood-rear-strip`

| Worker | Variants | Estimated s | Actual s | Result |
|---|---:|---:|---:|---|
| 1 | 27 | 132.42 | 113.51 | passed |
| 2 | 31 | 132.54 | 128.38 | passed |
| 3 | 26 | 132.20 | 115.71 | passed |

| Model | Seconds | Edits | Ray RPCs | Rays | Face RPCs |
|---|---:|---:|---:|---:|---:|
| simple-mft-assembly | 31.43 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-qualification-patterned | 26.85 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail-qualification-patterned | 22.98 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube-dovetail | 15.88 | 0 | 0 | 0 | 0 |
| hub75-display-frame-2panel-tube | 15.43 | 0 | 0 | 0 | 0 |
| star-knob-luxury | 15.07 | 0 | 1 | 1 | 1 |
| hub75-display-frame-2panel | 13.31 | 0 | 0 | 0 | 0 |
| wood-leddisplay-v2-detailed | 10.88 | 0 | 0 | 0 | 11 |
| wood-leddisplay-v1-detailed | 10.40 | 0 | 0 | 0 | 8 |
| guide-rail-square | 9.61 | 0 | 0 | 0 | 0 |
| mft-support-frame-assembly | 8.88 | 0 | 0 | 0 | 0 |
| mft-fence-assembly | 8.61 | 0 | 0 | 0 | 0 |
| hub75-screen | 7.94 | 0 | 0 | 0 | 0 |
| hub75-screen-2panel | 7.46 | 0 | 0 | 0 | 0 |
| latch | 7.45 | 0 | 0 | 0 | 0 |
| hub75-panel | 6.74 | 0 | 1 | 6 | 1 |
| hub75-frame-coupler-edge-tube-receiver | 6.06 | 0 | 0 | 0 | 0 |
| mft-guide-rail-800 | 6.05 | 0 | 0 | 0 | 0 |
| simple-mft | 5.82 | 0 | 1 | 92 | 1 |
| mft-work-surface-assembly | 5.78 | 0 | 0 | 0 | 0 |
| wall-hook | 5.54 | 0 | 1 | 4 | 1 |
| guide-rail-square-base | 5.46 | 0 | 0 | 0 | 0 |
| mft-worktop-805 | 4.15 | 0 | 0 | 0 | 0 |
| mft-support-rail-1000 | 3.95 | 0 | 0 | 0 | 0 |
| guide-rail-square-jaw | 3.78 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-edge-tube | 3.54 | 0 | 0 | 0 | 0 |
| busprint-drill-template-right | 3.53 | 0 | 1 | 12 | 1 |
| wood-leddisplay-v1 | 3.46 | 0 | 0 | 0 | 8 |
| busprint-mount-assembly | 3.24 | 0 | 0 | 0 | 0 |
| mft-rail-corner-assembly | 2.92 | 0 | 0 | 0 | 0 |
| mft-rail-corner-bracket | 2.68 | 0 | 1 | 10 | 1 |
| hub75-frame-coupler-edge | 2.53 | 0 | 0 | 0 | 0 |
| corner-bracket-chamfer | 2.48 | 0 | 1 | 8 | 1 |
| busprint-mount | 2.32 | 0 | 1 | 12 | 1 |
| hub75-tube-clamp | 2.32 | 0 | 1 | 2 | 1 |
| wood-leddisplay-v2 | 2.31 | 0 | 0 | 0 | 11 |
| corner-bracket | 2.24 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-center | 2.19 | 0 | 0 | 0 | 0 |
| busprint-drill-template-left | 2.17 | 0 | 1 | 12 | 1 |
| star-knob | 2.14 | 0 | 1 | 1 | 1 |
| busprint-drill-template | 2.13 | 0 | 1 | 24 | 1 |
| mft-cross-rail-259-5 | 2.12 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube | 2.02 | 0 | 0 | 0 | 0 |
| mounting-rail-m8 | 1.76 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-front | 1.73 | 0 | 1 | 6 | 1 |
| plastic-enclosure-pi | 1.72 | 0 | 0 | 0 | 0 |
| flex-bench-dog | 1.72 | 0 | 0 | 0 | 0 |
| mounting-rail-m8-short-length-driven-qualification | 1.67 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right | 1.65 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-right-tube-receiver | 1.65 | 0 | 0 | 0 | 0 |
| benchdog-clamp | 1.63 | 0 | 0 | 0 | 0 |
| corner-bracket-sharp | 1.60 | 0 | 1 | 8 | 1 |
| hub75-frame-coupler-corner-left-tube-receiver | 1.58 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left-tube | 1.56 | 0 | 0 | 0 | 0 |
| mft-rail-support-bracket | 1.52 | 0 | 0 | 0 | 0 |
| bolted-flange | 1.49 | 0 | 1 | 14 | 1 |
| hub75-tube-clamp-male | 1.48 | 0 | 1 | 2 | 1 |
| busprint-mount-right-clamp | 1.47 | 0 | 1 | 6 | 1 |
| guide-rail-makita | 1.39 | 0 | 0 | 0 | 0 |
| busprint-mount-left-clamp | 1.32 | 0 | 1 | 6 | 1 |
| hinge | 1.30 | 0 | 0 | 0 | 0 |
| hub75-frame-coupler-corner-left | 1.26 | 0 | 0 | 0 | 0 |
| mft-wood-guide-stop-rear | 1.14 | 0 | 1 | 6 | 1 |
| bracket | 1.08 | 0 | 1 | 4 | 1 |
| sheet-metal-bracket | 1.07 | 0 | 0 | 0 | 0 |
| mft-bench-dog-installed | 1.04 | 0 | 0 | 0 | 0 |
| csg-cube | 0.95 | 0 | 0 | 0 | 0 |
| mft-rail-straight-coupler | 0.92 | 0 | 0 | 0 | 0 |
| guide-rail | 0.89 | 0 | 0 | 0 | 0 |
| mft-rail-corner-insert | 0.83 | 0 | 0 | 0 | 1 |
| sample-plate | 0.78 | 0 | 1 | 6 | 1 |
| mft-wood-rear-strip | 0.78 | 0 | 0 | 0 | 0 |
| plastic-enclosure | 0.77 | 0 | 0 | 0 | 1 |
| mft-fence-stop-assembly | 0.73 | 0 | 0 | 0 | 0 |
| latch-hook | 0.72 | 0 | 0 | 0 | 1 |
| simple-box | 0.70 | 0 | 0 | 0 | 0 |
| vent-plate | 0.59 | 0 | 0 | 0 | 1 |
| mft-fence-stop | 0.57 | 0 | 0 | 0 | 0 |
| plate | 0.53 | 0 | 1 | 8 | 1 |
| hub75-frame-tube-10mm | 0.45 | 0 | 1 | 2 | 1 |
| mft-fence-stop-screw | 0.43 | 0 | 0 | 0 | 0 |
| mft-wood-front-strip | 0.42 | 0 | 0 | 0 | 0 |
| hub75-panel-basic | 0.40 | 0 | 0 | 0 | 1 |
| mft-right-extension | 0.27 | 0 | 0 | 0 | 0 |

Recorded model phases (inclusive worker seconds; not additive wall time).

| Model phase | Calls | Failures | Total seconds |
|---|---:|---:|---:|
| execute_model | 84 | 0 | 205.93 |
| snapshot | 202 | 0 | 50.21 |
| measure_save | 84 | 0 | 37.74 |
| export_stl | 36 | 0 | 17.26 |
| drawing_artifacts | 4 | 0 | 7.89 |
| baseline_parameter_verification | 81 | 0 | 5.49 |
| load_model | 84 | 0 | 4.48 |
| build_document_reset | 84 | 0 | 1.75 |
| export_step | 84 | 0 | 0.66 |
| joint_baseline | 1 | 0 | 0.01 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Direct SolidCraft RPC | Calls | Total seconds |
|---|---:|---:|
| inspect.interference | 23 | 20.68 |
| file.export | 120 | 17.91 |
| model.faces | 67 | 5.30 |
| file.new | 84 | 1.24 |
| view.pick | 24 | 0.51 |
| parameters.list | 246 | 0.38 |
| appearance.list | 375 | 0.37 |
| document.revision | 168 | 0.27 |
| component.list | 108 | 0.11 |
| assembly.mass_properties | 45 | 0.09 |
| document.inspect | 84 | 0.06 |
| config.activate | 4 | 0.04 |
| explode.show | 24 | 0.02 |
| material.inspect | 22 | 0.02 |
| explode.list | 12 | 0.01 |
| sheet.flat_pattern | 4 | 0.00 |
| joint.inspect | 1 | 0.00 |
| config.table | 2 | 0.00 |

CPU: Intel(R) Xeon(R) 6975P-C; affinity: 4; CPU limit: max 100000.

</details>
