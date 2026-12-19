# CI and GitHub Actions

Start with [Repository and CI Architecture](../site/content/architecture.md) for the architecture, flowcharts, selection decisions, rationale and implementation/test map. This manual explains operation, local commands and evidence details.

Root `ci.yml` defines branch roles, toolchain pins and execution settings. Root `build.yml` selects work for a matching branch; model-local `ci.yml` defines the model sources, variants, dependencies and verification groups. The same build pipeline serves CI and local use.

The temporary reduced-catalog freeze ended with Change 0111 after complete
catalog qualification. Promotion #385 restored the trusted MAIN renderer
and ordinary stable build publication. Change 0115 restores automatic Pages
dispatch for successful ordinary permanent builds. Changes 0194–0195 replace
centralized rendering and rolling TEST with branch-local static packages and
a MAIN-only publisher. MAIN accepted the new route in #513 and the delivery
repair in #522. EXP retains its independent renderer.

## Workflow responsibilities

The YAML files bootstrap the existing module that owns the policy. Keep GitHub event conditions, job permissions and artifact transport in YAML; put executable business rules and reusable code in the module with tests.

| Workflow / job | Trigger and input | Output and authority | Module |
| --- | --- | --- | --- |
| ci.yml / verify (ci) | PR to DEV, MAIN or EXP; exact head, work request or promotion evidence | Tests, CAD report and candidate artifacts; read-only | ci, build |
| ci.yml / pages-review | Explicit same-repository TEST request; exact attempt's CAD output | Static TEST package; read-only | pages, build preview evidence |
| ci.yml / build | Permanent branch push or ordinary dispatch; exact source and previous ordinary evidence | Matching build scope and Pages dispatch; contents/actions write | ci, build |
| ci.yml / schedule-qualification | Ordinary DEV event; exact event SHA | Independent impacted qualification dispatch; actions write | ci orchestration |
| ci.yml / qualification | DEV qualification request; exact source and scope | Immutable independent evidence; read-only | ci, build |
| pages.yml / verify (pages) | Site PR; candidate renderer and matching durable scope or TEST route | Read-only Pages tests and preview | pages, ci route |
| pages.yml / render | MAIN, DEV or EXP dispatch; exact lane renderer and matching build plan | Static package; read-only | pages |
| pages.yml / notify-publisher | Successful permanent render | Exact run, attempt and renderer dispatch to MAIN; actions write only | GitHub event transport |
| pages-independent-candidate.yml / render | DEV Pages PR; exact candidate and DEV scope | Read-only diagnostic static package | pages |
| pages-publish.yml / publish | Authorized producer completion or explicit exact-run dispatch on MAIN | One validated scope in gh-pages (TEST includes its index); contents write | pages |
| pages-publish.yml / reconcile | MAIN schedule, review event or authorized dispatch | TEST index and receipt-owned cleanup; contents write | pages |
| test-publication.yml / notify | Same-repository PR lifecycle event | Read-only notification; no candidate checkout | GitHub event transport |
| release-preview.yml / preview | Explicit owner request on MAIN; model and version | Validated candidate ZIP; read-only | ci, build release |
| release-model.yml / preflight | Explicit confirmed owner request; exact MAIN and model/version | Validated source/build pair; read-only | ci release |
| release-model.yml / publish | Successful preflight and approved request | Append one stable release package; contents write | ci, build release |
| release-model.yml / distribute | Successful publish; exact release commit | Stable ZIP asset; contents write | ci release distribution |
| release-model.yml / refresh-pages | Successful distribution | MAIN renderer dispatch; actions write | GitHub event transport |
| release-distribution.yml / distribute | Owner requests distribution of existing stable model version on MAIN | ZIP asset; contents write | ci release distribution |
| release-distribution.yml / refresh-pages | Successful distribution | MAIN renderer dispatch; actions write | GitHub event transport |
| merge-policy.yml / merge | Maintainer merge command | Authorized merge and exact CI dispatch; contents/PR/actions write | merge-policy |
| branch-cleanup.yml / post_merge | Merged PR event | Lease-protected deletion of eligible temporary branch; contents write | branch-cleanup |
| branch-cleanup.yml / sweep | Schedule or authorized sweep | Delete exact integrated heads; archive exact closed unmerged heads; explicit owner retirement; contents write | branch-cleanup |
| branch-cleanup.yml / audit | Explicit audit | Inventory report; read-only | branch-cleanup |

### Retire temporary branches

Comment `/cleanup-branches` as repository owner to run the default-branch
sweep. It deletes exact merged heads and archives exact closed unmerged PR
heads. The scheduled sweep uses the same policy. Accepted DEV and EXP merge dispatches remove only integrated heads; historical retirement runs on MAIN. Both write jobs share one repository-wide queue so overlapping requests cannot compete for the same Git refs. Use the Branch cleanup
workflow's audit mode for a read-only inventory.

A branch without a PR, or a head changed since its PR closed, is not
automatically retired. After inspecting it, the repository owner can post
one comment containing exact branch names and full current commit SHAs:

```text
/retire-branches
issue/example 0123456789abcdef0123456789abcdef01234567
```

All unmerged retirements use one atomic Git push: create
`archive/branches/<branch>/<SHA>` and delete the exact branch. A moved head,
open PR using the branch as head or base, protected branch, or existing
conflicting archive prevents removal. Reports identify each result. The
archive tag is not a release. To resume an archived experiment:

```sh
git fetch origin tag archive/branches/issue/example/0123456789abcdef0123456789abcdef01234567
git switch -c issue/example archive/branches/issue/example/0123456789abcdef0123456789abcdef01234567
```

Do not overwrite or delete archive tags during ordinary cleanup. A recreated
branch with an existing archive is retained for explicit review. Workflows
cannot atomically lock PR metadata with Git ref updates; do not reopen or
create a PR for a branch while it is being retired.

### Git checkout and source proof

Pages starts with depth 1 and no tags at the exact renderer SHA. The Pages history module restores that SHA's ancestry to preserve Git-derived modification dates and permanent source checks. It does not retrieve the history of build, gh-pages or other unrelated branches. A successful current TEST preview skips both fallback checkouts; an unavailable public preview first uses its previous review, then the matching DEV variant. The trusted static writer and TEST lifecycle each retrieve only the current gh-pages tip with depth 1. They retain source and build commit ancestry, verify the current staged tree and push a direct child without force. The static writer requests `blob:none` for build history, retrieving only the exact build plan blob on demand for the SHA-256 proof; source history and current Pages trees are explicitly unfiltered. An unsupported Git filter is logged and transfers full history without weakening proof. Each writer fetch and plan read records its mode or scope, revision and elapsed time. Read-only jobs do not persist checkout credentials.

All initial checkouts declare depth 1, no tags, an explicit source revision or generated branch, and credential policy. Ordinary candidate CI needs only its submitted head. Promotion and permanent CI retrieve exact source ancestry through `cad_model_ci.history`. Qualification also retrieves the immutable dispatch revision and proves that the requested source is its ancestor. Release preparation retrieves the required MAIN and build ancestries; distribution retrieves the release ancestry. An incomplete required history fails rather than weakening a gate. Generated scope checkouts are sparse and capture the resulting immutable revision. The ordinary CAD build writer requests a blob-filtered fetch of the current generated build tip with depth 1 through a dedicated local remote alias. Its sparse linked worktree materializes only the target scope (DEV and TEST for legacy rolling reviews). The alias stays available for lazy blob retrieval and leaves ordinary origin fetches unfiltered. A server that ignores the filter is reported; the same scope checks and update still apply. A shallow local tracking-ref refresh permits retry after another writer advances the branch; the remote push is never forced. Only a confirmed absent remote branch permits orphan initialization. Historical MAIN-output reuse retains full ancestry proof. Fetch, worktree and push durations are logged. EXP has an independent historical source and workflow set; changes to its live paths require a separate compatible transfer.

`cad_model_ci.workflow_evidence` declares the performance, PR verification and independent qualification artifact paths. Actions receives the original path patterns as multiline outputs; it preserves the archive layout and attempt-qualified artifact names. `cad_model_ci.release_workflow` owns release identity validation, typed job outputs and summaries, replacing duplicated shell and jq handling. The former one-off independent receiver job is retired; its historical tests and evidence remain.

The normal PR check remains named `ci`. Qualification has no dependency
on publication and never runs Pages. DEV builds can be superseded, but
qualifications of different immutable SHAs remain independent. MAIN promotion
can reuse complete independent DEV evidence. Exact-source evidence has
priority. An earlier ancestor is eligible only when Git proves that changes
are confined to numbered change reports, their Markdown index, the ignored
work request in root `build.yml`, or isolated modifications of existing Pages
Python sources/tests, site content Markdown and the CI manual/live plan.
For the latter, the current clean target tree and normal dependency selection
must show no affected CAD owners and only Pages (or documentation). Added,
deleted, executable or symlinked Pages paths, workflow/configuration changes
and unfamiliar inputs remain ineligible. The promotion receipt identifies the new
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
`cad_model_ci.promotion`, not guessed from a successful build. The existing PR, build and qualification gates remain. The trusted publisher verifies the TEST producer's original actor, rerun initiator and exact same-repository review identity. The trusted static publisher is activated through normal promotion.

## Read the code by responsibility

| Module | Responsibility |
| --- | --- |
| modules/ci | Read config, choose items, history, qualification and promotion evidence |
| modules/build | Model configuration and inventory, CAD build and export, model verification, generated build publication |
| modules/pages | Website generation, validation and publication |
| modules/test-publication | Retained earlier TEST publication policy and tests; current independent TEST generation uses build preview evidence and the Pages scope modules |
| modules/merge-policy | Source integration policy |
| modules/branch-cleanup | Temporary branch cleanup |

The build module owns project and model configuration. CI loads the project and inventory, selects the requested owners, runs software tests and passes the same configuration and selected models to the build pipeline. SolidCraft runs in its managed container. Standalone build CLI calls use the same pipeline and load configuration when it is not supplied. CI depends on build; build does not depend on CI.

`cad_model_ci.workflow` provides small CLI adapters for workflow outputs:
TEST output detection, Pages route, exact candidate source and readable
qualification scope. The same module checks exact permanent and qualified
source ancestry before CAD selection. Their behavior is covered by ordinary unit tests.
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
a passed result and either a real SolidCraft parameter edit or, for a fixed
product, an explicit saved nominal observation for each selected test. Explicit
test groups must match the checked-out owner configuration and build plan.
A missing or inconsistent report falls back to fresh full verification.
A shared assembly report may list results in SolidCraft parameter-edit order.
This checks the completeness of the recorded CAD verification evidence; it does not
rerun the model's design assertions on the host.

## Publication boundaries

Permanent ordinary builds must match the requested merge source, workflow event, checkout and current remote branch before selection. Independent qualification uses the same requested source; historical explicit qualification retains its immutable source. Successful ordinary permanent builds dispatch their own read-only Pages renderer after publication. A change to the MAIN publisher requests all three renderers once. A compatibility route remains for historical checkouts that predate the publisher. EXP publication remains restricted to a complete full/regression build of its single active owner from the exact EXP ref and replaces only build/exp.

An explicit TEST request selects the candidate's public model owners and their variants, not a second copy of the complete catalog. Its build plan must match the exact PR source. Change 0160 separates TEST export from model verification. A complete preview can be visible with passing, failing or unfinished verification. A failed build retains the previous artifact of that review (or the matching DEV variant), with its actual source and toolchain. A new variant without output has a status-only page. CI still fails when a model fails. Permanent and merge gates are unchanged. Qualification-only models and unrelated baseline reports do not become public review models.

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

### Local website verification and independent publication

Hugo mounts the build plan, command JSON and model source files directly.
Both source and renderer input paths must be clean at their recorded Git
revisions before and after rendering. The destination must not overlap a
source checkout or CAD scope. A permanent renderer consumes only its
matching generated scope. To render a local read-only preview without CAD:

```bash
PYTHONPATH=modules/pages/src python -m cad_model_pages.assemble \
  --repo . --build-root /path/to/generated-checkout \
  --destination build/pages/preview --scope dev \
  --base-url https://example.test/catalog/
```

A sparse generated checkout of just the selected scope is sufficient.
The historical complete assembly command (without --scope) is a local
diagnostic only; it checks every committed scope and never publishes.
The permanent producer uses `cad_model_pages.scope_render` to build a
versioned static package, retaining model source, renderer source,
generated commit, plan digest and release evidence. Links use immutable
generated commits. Website-only changes need not rebuild CAD.

The MAIN publisher checks trusted GitHub workflow, repository, exact
run/attempt, successful producer and upload, current renderer and source,
archive size and SHA-256, safe extraction and the full static file manifest.
It does not interpret candidate CAD configuration or run candidate Python.
It checks the intended directory and unrelated Git blobs, rejects stale
receipts and retries competing non-force updates. MAIN owns the root
except reserved sibling scopes; DEV owns /dev/ and EXP owns /exp/.

### Independent TEST reviews

Request TEST output in a same-repository DEV PR's matching build.yml:

```yaml
schema: 1
branch: issue/123-model
modules: []
models: [star-knob]
tasks: [build]
verification: full
output: {scope: test}
```

Keep incomplete models on a draft PR. The ordinary CI builds the exact
candidate; a read-only review job runs after it and packages the selected
public model pages and referenced CAD files under the review's own cad/
URL. The publisher independently verifies that the exact PR remains open,
its head matches, and the repository owner authored/triggered the request
and rerun. Cancelled or mismatched runs and CI without a package do not
publish. Failed verification does not hide completed exports; failed
builds retain earlier artifact provenance or show unavailable output.

Visit /test/ and select the PR title. Each /test/pr-N/ is independently
published. The index links the PR and exact CI attempt, and marks a preview
stale if its source differs from the current head. Closing or merging the
PR removes its receipt-owned preview and entry, whether its source branch
still exists or not. A TEST package and its index are staged in one Git
transaction, with the same receipt-owned cleanup and freshness checks.
Lifecycle events request index reconciliation;
a periodic sweep repairs missed events. The publisher preserves unrelated
directories and fails closed on incomplete metadata. The superseded rolling
TEST website and durable build scope were retired on 2026-12-16 after live
verification of the replacement. Their Git history remains available. Use
`/test/` for current reviews; do not use old rolling URLs.

An identical package attempt is a no-op; ordering is per destination,
not global TEST order. The original source and toolchain remain visible
even if a newer review uses older CAD. The trusted publisher does not
execute candidate code. Same-origin static HTML is not browser isolation;
TEST remains restricted to owner-authorized same-repository reviews.
The legacy test-publication module remains historical compatibility code. Normal qualification and permanent publication gates are
unchanged.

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
      - name: open.png
        configuration: Open
  - id: example-part
    source: cbpf/parts/part.py
    artifacts: [stl]
    snapshots: []
```

This produces separate editable SC, STEP and PNG files for both targets,
and an STL for the part without applying the assembly's exploded view to it.
Use `configuration: Open` to capture a named configuration declared by the
model's `configure()` call. The renderer activates the row, captures the image,
and restores the original row. The saved model and exports remain in the
original position. A configuration and exploded view cannot share a snapshot.
Use a complete explicit camera or the default camera for configured images.
An open or closed position does not need its own public variant.

## Distribute a published model release

After this workflow reaches MAIN, the repository owner can open **Actions → Distribute CAD model release → Run workflow** on `main`. Enter an already published model ID and numeric version and confirm distribution. The command reads the package from its introducing commit on `release`, verifies the manifest, and attaches `<owner>-<version>.zip` to GitHub Release `cad-<owner>-v<version>`. It does not rebuild CAD or create a model package. A repeated request verifies the existing download; it never replaces it. If upload fails before publication, retry the same request. An incompatible existing tag or asset must be investigated, not overwritten.

## Automatic release delivery

A confirmed **Release CAD model** request on MAIN publishes the verified package, distributes the ZIP of that exact package, and dispatches the MAIN Pages workflow. The release summary records the package commit and ZIP download. This does not rebuild CAD. If distribution fails, the package remains published: use **Distribute CAD model release** with the same model and version to resume. Successful recovery also dispatches Pages. The Pages renderer checks published asset metadata and the original release tag before adding a ZIP link; if that metadata is unavailable it retains the source and CAD links without a ZIP link. The distribution workflow verifies the downloaded ZIP bytes; Pages does not download and hash every asset again.

## Model license and attribution

`LICENSE.md` records the approved scope: CC BY-NC-SA 4.0 for original catalog-owned designs, and MIT for repository-owned Python infrastructure. `LICENSE.policy.json` summarizes that notice for Pages and new release manifests. The model page reads the policy from its exact source revision and links to the original source and official terms. New packages retain both files and record the same policy under `licensing` in `manifest.json`. Historical sources without the policy remain unlabelled by this mechanism. Third-party rights and specific applicable notices remain unchanged; the policy does not certify third-party provenance.
