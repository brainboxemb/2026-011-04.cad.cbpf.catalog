# CI and GitHub Actions

Start with [Repository and CI Architecture](../site/content/architecture.md) for the architecture, flowcharts, selection decisions, rationale and implementation/test map. This manual explains operation, local commands and evidence details.

Root `ci.yml` defines branch roles, toolchain pins and execution settings. Root `build.yml` selects work for a matching branch; model-local `ci.yml` defines the model sources, variants, dependencies and verification groups. The same build pipeline serves CI and local use.

The temporary reduced-catalog freeze ended with Change 0111 after complete
catalog qualification. Promotion #385 restored the trusted MAIN renderer
and ordinary stable build publication. Change 0115 restores automatic Pages
dispatch for successful ordinary permanent builds. Rolling TEST publication
uses the separate trusted MAIN workflow after completed PR CI
(Changes 0151, 0158 and 0160). EXP source reconciliation is tracked in #383.

## Workflow responsibilities

| Workflow | Trigger | Responsibility | Writes |
| --- | --- | --- | --- |
| ci.yml / ci | PR to dev or main | Verify exact PR head using selected scope | Artifacts only |
| test-publication.yml / test-output | Completed CI for an explicit TEST request | Check and publish the selected review candidate | build/test, dispatch Pages |
| ci.yml / build | Permanent dev/main/exp push or explicit ordinary dispatch | Build selected models and publish | build/dev, build/main or isolated build/exp; dispatch stable Pages on success |
| ci.yml / schedule-qualification | Permanent DEV build event | Dispatch independent impacted qualification, without waiting for publication | Actions dispatch only |
| ci.yml / catalog-qualification | Explicit qualification dispatch on DEV | Full or impacted regression verification at exact immutable source SHA | Artifacts only |
| pages.yml | Site PR or explicit dispatch | Build and verify website from prepared CAD output | gh-pages on dispatch only |
| release-preview.yml | Explicit owner dispatch on MAIN | Prepare verified CAD model release candidate ZIP | Artifacts only |
| release-model.yml | Confirmed owner dispatch on MAIN | Publish one verified stable model version | release only |
| merge-policy.yml | Maintainer merge command | Apply repository merge policy | Source branches as authorized |
| branch-cleanup.yml | Merge or explicit cleanup | Remove merged temporary branches | Temporary branches only |

The normal PR check remains named `ci`. Qualification has no dependency
on publication and never runs Pages. DEV builds can be superseded, but
qualifications of different immutable SHAs remain independent. MAIN promotion
can reuse complete independent DEV evidence. Exact-source evidence has
priority. An earlier ancestor is eligible only when Git proves that changes
are confined to numbered change reports, their Markdown index or the ignored
work request in root `build.yml`. The promotion receipt identifies the new
source; the retained full plan and results keep their original source.
The same check is repeated before MAIN publication. The full archive is staged
outside the CAD build scope and installed only after the stable baseline succeeds.
For ordinary MAIN CI, an exact merged-promotion receipt can also permit reuse
of the previous complete MAIN publication. The workflow reads the small Git
metadata first. It checks the original completed plan, public inventory,
artifact bytes, permitted source changes and the actual Docker image against
the full promotion proof. All software tests still run. With valid unchanged
output, the generated MAIN tree stays untouched and the model source remains
the original build source. The decision and full proof are retained as an
Actions artifact, and Pages renders using the current MAIN source. A changed
MAIN tree or source after selection rejects publication; a sibling-only update
does not. Missing or incomplete proof keeps the ordinary baseline or full
fallback. A known changed runtime image invalidates the earlier full proof
and selects fresh full CAD verification. This is implemented and tested in
`cad_model_ci.promotion`, not guessed from a successful build. The existing PR, build and qualification gates remain. TEST requires the original dispatch actor and the rerun initiator to be the personal repository owner. The trusted MAIN Pages assembly is activated through normal promotion.

## Read the code by responsibility

| Module | Responsibility |
| --- | --- |
| modules/ci | Read config, choose items, history, qualification and promotion evidence |
| modules/build | Model configuration and inventory, CAD build and export, model verification, generated build publication |
| modules/pages | Website generation, validation and publication |
| modules/test-publication | Check a selected TEST request and stage its CAD files |
| modules/merge-policy | Source integration policy |
| modules/branch-cleanup | Temporary branch cleanup |

The build module owns project and model configuration. CI loads the project and inventory, selects the requested owners, runs software tests and passes the same configuration and selected models to the build pipeline. SolidCraft runs in its managed container. Standalone build CLI calls use the same pipeline and load configuration when it is not supplied. CI depends on build; build does not depend on CI.

`cad_model_ci.workflow` provides small CLI adapters for workflow outputs:
test output detection, Pages route, exact rolling source and readable
qualification scope. Their behavior is covered by ordinary unit tests.
`cad_model_build.publish --permanent` encapsulates the existing permanent
publication rule, including the stable receipt and no-plan case.
The workflow uses straightforward module commands, not inline programs.

## Prepare a model release

After this workflow reaches MAIN, the repository owner can open **Actions →
Prepare CAD model release → Run workflow**, select branch `main`, and enter
the model owner ID and intended numeric version (for example
`simple-mft-assembly` and `1.0.0`). Download the ZIP from the completed
run's artifacts. This is a preview, not a production release: the ZIP
uses version `1.0.0-exp.1` and includes the source, public CAD files,
component files, verification evidence and manifest.

The workflow automatically selects the exact current MAIN source and its
matching generated MAIN scope. If MAIN changes or the generated scope
changes during preparation, start a new preview. If the ordinary MAIN
build is incomplete or its retained proof cannot be validated, the
preview fails. A DEV, EXP or TEST-only generated update does not change
the identity of an otherwise identical MAIN scope. A matching retained
full promotion proof may support a baseline MAIN build; a reused older
MAIN source is not yet supported.

The workflow has read-only repository permissions. It never writes
`release` or `release-exp`. The separate production workflow requires an explicit confirmed request. Normal builds do not create releases.

## Publish a model release

After the production workflow reaches MAIN, open **Actions → Release CAD model → Run workflow** on branch `main`. Enter the model owner ID and numeric version, and select the confirmation checkbox. The read-only job validates the exact MAIN source and generated files. The separate write job rechecks the same pair and appends the immutable package to `release/models/<owner>/<version>/`. The first accepted request creates the generated branch. The run summary links to the exact release commit. An identical request is a no-op; a changed package at an existing version is refused.

The repository owner must choose the model and version. Do not release a model on an ordinary build or promotion. The model and software license scopes are described in [LICENSE.md](../LICENSE.md). Existing packages are never modified to apply a later license notice.

## Local verification

From the repository root with Python 3.12 and PyYAML 6.0.2:

```bash
PYTHONPATH=modules/ci/src:modules/build/src python -m unittest discover -s modules/ci/tests
PYTHONPATH=modules/build/src python -m unittest discover -s modules/build/tests
PYTHONPATH=modules/pages/src python -m unittest discover -s modules/pages/tests
```

For CAD checks see [Model verification](verification.md).
CI prints readable scope and performance summaries, model assertion names,
status and edit counts. The public build plan describes the complete catalog. The separate
`completed-build-plan.json` retains the exact executed plan for the latest
host report, including verification-only cases and excluding inherited rows.
The model-phase table summarizes existing timed
operations (including reference import, comparison and parameter edits)
with call and failure counts. Phase and RPC sums are inclusive worker
seconds, not elapsed pipeline time; phases can nest and workers overlap.
Absent phase data is not a measured zero. Detailed machine evidence
is retained as downloadable artifacts, not dumped into authored YAML.
Full qualification evidence for a model with a `joint_motion` contract
includes both the nominal SolidCraft joint baseline and the complete saved-motion
report, including every declared drive state, the selected edited reopen,
initial reopen and stable identity. Missing or incomplete joint reports
invalidate the promotion bundle; older incomplete bundles fall back to full
qualification. No additional CAD operation is needed for evidence retention.
Investigate the failed job and assertion before changing selection or
tolerances. A qualification does not publish. A Pages failure is not a CAD
qualification failure. Integrations use the normal `/merge` rule.

Independent DEV qualification uses the existing full CAD verification
runner without duplicating ordinary publication-only model PNG previews.
The resolved plan records `publication_previews: false`; publication rejects
such a plan. STEP/STL exports, SolidCraft drawings, explicit exploded-view
snapshots and previews for generated-artifact dependencies remain enabled.
Ordinary PR, DEV and MAIN builds still create the complete publication
previews; promotion may reuse only full independent design evidence,
not publication artifacts.

## Model tests and regression

| Activity | Verification |
| --- | --- |
| Ordinary development build | Baseline: nominal geometry and parameters. |
| New or changed model | Full: nominal checks, all parameter tests, and other declared checks. |
| Unchanged affected downstream model | Regression: nominal checks and the model's named regression tests; full fallback for models without them. |
| CAD toolchain version update only | Regression for all active models; full tests for models without named regression cases. |
| Other project configuration or shared test infrastructure changes, missing history, stable promotion | Full qualification. |

The independent impacted DEV job builds directly changed owners in full
mode and unchanged downstream consumers in regression mode. A pure change
to the pinned CBPF/SolidCraft versions also runs catalog regression.
Changes to any other project settings, model or test files cannot use this
pin-only shortcut. Both groups
use the same SolidCraft build batch. The build plan records the actual mode for each
model. A mixed regression run cannot create a full promotion receipt.
Assembly, joint, reference and existing YAML edit/reopen checks are unchanged.

To try the shorter tests for a particular model on a development branch,
set `verification: regression` in its matching root `build.yml`, with the
desired model IDs. Use `verification: full` to qualify the complete model.
Full also runs the named regression tests. No additional workflow is needed.

## Maintenance standard

Keep job permissions visible in YAML. Prefer explicit, stable job names and
short, named steps. Put conditional domain logic in a tested module, not
shell heredocs or copied scripts. Do not introduce a second runner, generated
workflow files or a new job merely to reorganize code. Any further removal
of workflow jobs or qualification gates requires a demonstrated equivalent
policy, including exact-source evidence and independent qualification.

In the CBPF build pipeline, `ci.yml` is the only dependency-pin source.
A matching `build.yml` must not contain legacy `qualification.forge.ref` overrides,
and the current build CLI does not offer `--forge-ref`. For historical SCPF
replay, use the historical checkout and its own runner instead.

Qualification reuse requires a completed full verification scope and the
complete selected Python test inventory. The model check report must contain
a passed result and at least one SolidCraft parameter edit for each selected test. Explicit
test groups must match the checked-out owner configuration and build plan.
A missing or inconsistent report falls back to fresh full verification.
A shared assembly report may list results in SolidCraft parameter-edit order.
This checks the completeness of the recorded CAD verification evidence; it does not
rerun the model's design assertions on the host.

## Publication boundaries

Permanent build publication is enabled after the complete qualified inventory is restored. Ordinary builds must match the requested merge source, workflow event, checkout and current remote branch before selection. Independent qualification uses the same requested source; historical explicit qualification retains its immutable source. Successful ordinary permanent builds dispatch the trusted MAIN Pages workflow after the publisher returns successfully. EXP publication is restricted to a complete full/regression build of its single active owner from the exact EXP ref. It replaces only build/exp, never DEV, MAIN or TEST. The active stable dispatcher is restored; the existing divergent EXP branch must still be reconciled before live use. The offline scope tests check that full replacements of
main, dev or exp preserve all sibling scopes. A rolling test review candidate
requires an explicit matching temporary-branch build selection and a build
plan at the exact checked-out SHA. It never uses EXP as a temporary source.
A rolling scope combines the active public models from the durable dev
baseline and the candidate; it retains each model's actual build source.
Change 0160 separates TEST export from model verification. A complete preview
is visible with a passing, failing or unfinished verification result. A failed
build shows its failure and retains the prior preview from the same review
branch (or the DEV baseline); a new variant without output has a status-only
page. CI still fails when a model fails. Permanent build and merge gates remain
unchanged.
Run-level reports describe only the latest candidate run, not the entire
mixed durable inventory. Qualification-only models and unrelated baseline
qualification reports do not become public review models.

The publisher also checks the completed host build report against the exact
candidate plan (SHA-256, source, pins, mode and variant count). A new build
invalidates the previous completion report before writing its plan. Missing,
failed or mismatched evidence cannot publish. This is a build-completion
check, not a substitute for the independent full qualification receipt.
The same completion check is used for qualification reuse, in addition to
all full model evidence checks. An older archive without a matching final-plan
digest is historical evidence only; it cannot satisfy the proposed reuse
contract. The normal fallback is a new full qualification, not acceptance of
an incomplete archive.

### Local website verification and durable assembly

Hugo mounts the build plan, command JSON and model
source files directly. The builder creates temporary configuration and
model history inputs only. It does not copy CAD files or write into
model source. Both source and renderer input paths must be clean at their
recorded Git revisions before and after rendering. Hugo runs without its
persistent source-directory lock file. The pinned Hextra module's
checksums are committed in `site/go.sum`. The Pages destination must not
overlap a source checkout, CAD scope or separate generated Git checkout.

To render an existing generated checkout without running CAD, use:

```bash
PYTHONPATH=modules/pages/src python -m cad_model_pages.assemble \
  --repo . --build-root /path/to/generated-checkout \
  --destination build/pages/assembly \
  --base-url https://example.test/catalog/
```

The assembler reads the MAIN and DEV plans and any committed EXP or TEST
plans. All committed public scopes must be materialized in the generated
checkout; a deleted or sparse-omitted scope is not treated as absent.
The assembler uses temporary Git worktrees at each plan's exact model
source and the current source checkout as the renderer. It never publishes.
No separate source clone is needed per scope.

For read-only PR presentation verification, use the same command with
`--scope dev` or `--scope main` to render only the relevant durable scope
into the requested destination. A rolling `--scope test` preview requires
`--expected-source-sha` matching the actual test plan; it rejects a stale
or unrelated review before rendering. The complete stable assembly does
not need an expected test SHA because it consumes the selected immutable
generated tree. Neither preview nor assembly performs publication.

Each site slice records the model source commit, renderer commit, generated
build commit and exact plan digest in `pages-build.json`. Durable artifact
links use the generated commit instead of a moving branch. The Pages publication preflight requires the renderer of every slice to equal
the exact current stable source. The accepted MAIN model
source must be an ancestor of that stable commit, but does not have to
equal it. Historical CAD remains identified by its own source and generated
build revision. This permits a website-only update without CAD rebuilding.
The preflight was tested using local Git remotes; Change 0112 restores production activation through normal promotion. The stable workflow
must render from trusted source, not a PR checkout.

### Rolling review order

A rolling test publication records the originating CI workflow run ID,
run number and attempt, plus the original candidate plan digest. A newer
run number wins even if an older run finishes later; attempts are ordered
within the same run. An identical attempt is a no-op. The first ordered
publication may replace legacy output without run metadata. A stale
candidate is rejected, including after a non-fast-forward push and retry.
This rule assumes the same CI workflow lineage; a workflow replacement
that resets run numbering requires an explicit migration. The
authorized publication job must pass the trusted workflow's run metadata
using `--review-run-id`, `--review-run-number` and `--review-run-attempt`.
It must invoke the publisher from the separate exact stable checkout using
`--repo <candidate-checkout> --publisher-repo .`. The publication workflow uses
a MAIN-only workflow completion trigger. It obtains the run ID, attempt and
source SHA from GitHub, and finds the PR number in the exact attempt's TEST
artifact name. Ordinary CI without such an artifact is a no-op. It verifies
the open same-repository DEV PR, exact completed CI job and
matching build/output step results, resolves exactly one PR-number/run/attempt artifact ID, and
stages the downloaded files from a separate directory after checking the matching
committed build.yml. It resolves the expected model plan from the committed
configuration and compares it with the final artifact plan, including verified
drawing records. This is a read-only check, not a second CAD build.
The publisher checks both
origins, routing configuration, clean relevant inputs, current source refs
and regular artifact trees. This protects the Git write implementation from
candidate Python imports; the rolling review also refuses to remove any existing
DEV public model. Intentional removal requires an accepted DEV inventory change.
PR-controlled workflows cannot write generated output. The same-repository
PR explicitly requests a review using its committed build configuration.
The trusted publisher rejects foreign, stale, closed or mismatched reviews.
Successful CI is not evidence that arbitrary PR-produced data is trustworthy;
the publisher treats candidate output as data and never executes candidate code.
Repository write access authorizes TEST requests, not MAIN promotion.

Request TEST output in a same-repository DEV PR's matching build.yml with
`output.scope: test` and the build task. Mark a new model active in that
candidate only; keep it on a draft PR until accepted. Run ordinary PR CI.
For example, select one model and request its existing full verification:

```yaml
schema: 1
branch: issue/123-model
modules: []
models: [star-knob]
tasks: [build]
verification: full
output: {scope: test}
```

Use the actual model owner ID and branch. No manual publication command is
needed once Changes 0158 and 0160 are installed on MAIN. Completed CI
with a valid review artifact starts TEST publication; it does not build CAD
again. Failed model checks do not hide completed exports. Failed builds show
the last available preview with its original source, or no preview if none
exists. Cancelled or mismatched runs and CI without a TEST artifact do not
publish. The model detail page links to the exact CI run and attempt.
The publication workflow and its policy belong to the test-publication module.
Isolated changes select that module's tests and no CAD owners on DEV.
Shared CI, build and toolchain changes retain their impact.
The ordinary MAIN reuse and fallback rules described above remain independent of TEST publication.
The Pages workflow is dispatched on MAIN only after successful publication.
Publication jobs on different branches have separate concurrency groups so
ordinary CI cannot displace another branch's pending review. The publisher
checks global review order and retries conflicting Git pushes. TEST is one
rolling review, not a separate website per PR. A newer review may replace
an older review. GitHub's pending-job queue is not an ordered delivery queue.

Runtime preparation creates the wheel from the exact CBPF pin and pulls the
configured Docker image concurrently. The SolidCraft container starts once, only
after both operations succeed. `prepare_runtime` records their combined elapsed
wall time; `forge_wheel` and `docker_pull` overlap and must not be added to it.
No cached wheel or skipped pull is used by the build pipeline. After the pull,
the local image ID and repository digests are recorded in the host report.
Docker runs that local ID rather than resolving the tag again. The configured
tag is unchanged; the recorded identity is evidence for the actual launch,
not a new remote digest pin. The host report also records final drawing
attachment and plan writing as `finalize_plan`; a failed host attempt identifies
its failed stage and exception type. The CI job uses the existing performance summary command to display these
timings and identity in the Actions job summary. The CAD build and verification
time covers the timed batch inside the container. Total build pipeline time
also includes dependency and image preparation and final plan writing. Neither
is the complete CI job time; use the Actions job timestamps for that measurement.
Machine-readable field names and historical logs remain unchanged.

Local CAD output is disposable. Each invocation replaces only its selected
scope below `build/` after resolving the new plan. It does not reuse CAD
files or reports left by an earlier invocation. Other local scopes, source
files and separate generated Git checkouts are not touched. On POSIX the
SolidCraft container runs with the invoking user's UID/GID, so a later build
can replace its output without privileged cleanup. Old root-owned output
from earlier versions may need one-time cleanup by its owner. Durable model
reuse remains the responsibility of publication, not the CAD build.


Historical experiment fixtures and replay commands remain in [EXP CI documentation](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/122ec9e2055ef0308813921fadf8a3e650f93757/docs/ci.md). No EXP-only test harness is installed on DEV.

### Build verification report

Each resolved build writes `build/<scope>/verification-report.md`, including
failed attempts and unstarted selected variants. The existing CI summary and
artifact retention expose the same report. It links the measured evidence,
shows the independent expected geometry and the observed results, records
verification coverage and identifies expensive operations per variant. A
focused run or an unselected model is not full qualification. The report
covers only this build attempt; cross-run latest accepted results remain
tracked by #348. No publication or qualification policy is changed.

### Catalog verification overview

On a clean DEV or MAIN checkout with GitHub CLI access, run:

```bash
PYTHONPATH=modules/ci/src:modules/build/src python -m cad_model_ci.verification_history --branch dev --limit 30
```

The command writes `build/verification-history-dev.md` without building CAD.
It reads up to 100 recent workflow records and their retained artifacts.
Up to four independent workflow records are retrieved concurrently; attempts
within a run remain sequential and results retain the original record order. Each
configured variant appears, including parked variants and variants used only
for qualification. The overview keeps the latest recorded attempt, latest
successful full run and independent full qualification separate, with exact
run/attempt links, dates, source revisions and individual timings. The next
table shows the latest recorded attempt for each verification profile. A run
provenance table gives the exact CBPF pin, configured SolidCraft image and
version, observed runtime digest when retained, and plan SHA-256. Independent
qualification is identified only when its selection matches the resolved owner
and verification profile inventory. An earlier
successful full run is not replaced by a failed or reduced check. The current
owner watches and transitive dependencies determine whether an ancestor's
inputs have changed; missing history and non-ancestor candidates remain
unknown. Earlier completed attempts are read using their own run metadata and exact
attempt-suffixed archives. An older successful full attempt remains visible
when a later rerun fails. Unsuffixed legacy archives are accepted only for
runs with a single attempt. Expired or ambiguous archives are reported, not
inferred. The overview is read-only and does not authorize promotion.
It is an on-demand report, not a durable historical index; automatic refresh
and broader historical retention remain open in #348.

The build verification report lists individual returned parameter-change
commands with requested values, elapsed command time and SolidCraft-reported
recomputed/restored feature counts. These are command latencies, not total
verification times or proof of the physical recomputation scope. Shared
edit observations are not counted twice. Historical evidence without a
per-command duration remains unknown; configuration transitions are separate.

### Family variants and individual part exports

A model owner may use `variants` for an assembly and its individual parts.
Each variant may override the owner's `artifacts` and `snapshots` using the
same syntax as the owner. Omission inherits the owner setting; `[]` clears
it. A variant artifact override also replaces its STL quality/chord settings.
The existing `snapshot.camera` selects its primary view. For example:

```yaml
variants:
  - id: example-assembly
    source: cbpf/model.py
    artifacts: []
    snapshots:
      - name: exploded.png
        exploded_view: Assembly review
  - id: example-part
    source: cbpf/parts/part.py
    artifacts: [stl]
    snapshots: []
```

This produces separate editable SC, STEP and PNG files for both targets,
and an STL for the part without applying the assembly's exploded view to it.

## Distribute a published model release

After this workflow reaches MAIN, the repository owner can open **Actions → Distribute CAD model release → Run workflow** on `main`. Enter an already published model ID and numeric version and confirm distribution. The command reads the package from its introducing commit on `release`, verifies the manifest, and attaches `<owner>-<version>.zip` to GitHub Release `cad-<owner>-v<version>`. It does not rebuild CAD or create a model package. A repeated request verifies the existing download; it never replaces it. If upload fails before publication, retry the same request. An incompatible existing tag or asset must be investigated, not overwritten.

## Automatic release delivery

A confirmed **Release CAD model** request on MAIN publishes the verified package, distributes the ZIP of that exact package, and dispatches the MAIN Pages workflow. The release summary records the package commit and ZIP download. This does not rebuild CAD. If distribution fails, the package remains published: use **Distribute CAD model release** with the same model and version to resume. Successful recovery also dispatches Pages. The Pages renderer checks published asset metadata and the original release tag before adding a ZIP link; if that metadata is unavailable it retains the source and CAD links without a ZIP link. The distribution workflow verifies the downloaded ZIP bytes; Pages does not download and hash every asset again.

## Model license and attribution

`LICENSE.md` records the approved scope: CC BY-NC-SA 4.0 for original catalog-owned designs, and MIT for repository-owned Python infrastructure. `LICENSE.policy.json` summarizes that notice for Pages and new release manifests. The model page reads the policy from its exact source revision and links to the original source and official terms. New packages retain both files and record the same policy under `licensing` in `manifest.json`. Historical sources without the policy remain unlabelled by this mechanism. Third-party rights and specific applicable notices remain unchanged; the policy does not certify third-party provenance.
