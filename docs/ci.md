# CI and GitHub Actions

Start with [Repository and CI Architecture](../site/content/architecture.md) for the architecture, flowcharts, selection decisions, rationale and implementation/test map. This manual explains operation, local commands and evidence details.

Root `ci.yml` defines branch roles, toolchain pins and execution settings. Root `build.yml` selects work for a matching branch; model-local `ci.yml` defines the model sources, variants, dependencies and verification groups. The same build pipeline serves CI and local use.

This manual describes the isolated EXP implementation. For current DEV/MAIN
and independent TEST reviews, use the [DEV CI manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/ci.md).
Historical centralized rendering and the rolling TEST writer were superseded by Changes 0194–0198.

## EXP checkout and publication contract

The active EXP source keeps S121 and SolidCraft 0.57.0. Its persistent work request selects only Bolted Flange. The initial checkouts declare depth 1, no tags, exact source revision and credential policy; restore required ancestry through the CI or Pages module. The CI evidence adapter preserves the original artifact layout. The EXP pilot and permanent renderer read only the matching generated scope; the MAIN publisher is the only Pages writer. The historical rolling TEST job is frozen and must not be enabled. Experimental release remains a separate explicit accepted request; ordinary builds never release. Branch cleanup uses the accepted lease-protected module. See Change 0206 for the exact transfer and verification.

## Workflow responsibilities

| Workflow / job | Trigger and input | Output and authority | Module |
| --- | --- | --- | --- |
| ci.yml / verify (ci) | PR to EXP; exact candidate SHA and persistent EXP request | Read-only module/CAD results and attempt-specific artifacts | ci, build |
| ci.yml / build | Permanent EXP push or explicit dispatch; exact current EXP SHA | Replace only build/exp, then dispatch EXP Pages; contents/actions write | ci, build |
| ci.yml / release-exp | Explicit accepted EXP dispatch with a new release request; successful build prerequisite | Append immutable package to release-exp; contents write | build release_request, release_publish |
| pages-scope-pilot.yml / scope-pilot | Same-repository EXP Pages PR | Read-only independent renderer tests and static package | pages |
| pages.yml / render | EXP dispatch; exact renderer and matching build/exp | Read-only static package and manifest | pages |
| pages.yml / notify-publisher | Successful EXP render | Exact completed run request to MAIN; actions write only | GitHub event transport |
| pages.yml / verify | Historical DEV/MAIN site PR compatibility | Read-only requested-scope verification | pages, ci route |
| merge-policy.yml / merge | Authorized maintainer command | Source integration and exact CI dispatch | merge-policy |
| branch-cleanup.yml / post_merge, sweep, audit | Merged PR, authorized or scheduled cleanup, explicit audit | Lease-protected temporary branch cleanup or read-only inventory | branch-cleanup |

The shared CI workflow also retains DEV-only independent qualification jobs and
a disabled historical `publish-test` job. They are not EXP execution routes.
Only the trusted MAIN publisher installs static packages in gh-pages. EXP never
runs the current DEV TEST renderer or publishes a review directly.

## Read the code by responsibility

| Module | Responsibility |
| --- | --- |
| modules/ci | Read config, choose items, history, qualification and promotion evidence |
| modules/build | Model configuration and inventory, CAD build and export, model verification, generated build publication |
| modules/pages | Website generation, validation and publication |
| modules/merge-policy | Source integration policy |
| modules/branch-cleanup | Temporary branch cleanup |

The build module owns project and model configuration. CI loads the project and inventory, selects the requested owners, runs software tests and passes the same configuration and selected models to the build pipeline. SolidCraft runs in its managed container. Standalone build CLI calls use the same pipeline and load configuration when it is not supplied. CI depends on build; build does not depend on CI.

`cad_model_ci.workflow` provides small CLI adapters for workflow outputs:
exact source history, qualified-source proof, Pages routing and readable
qualification scope. Historical TEST adapter functions remain for compatibility. Their behavior is covered by ordinary unit tests.
`cad_model_build.publish --permanent` encapsulates the existing permanent
publication rule, including the stable receipt and no-plan case.
The workflow uses straightforward module commands, not inline programs.

## Local verification

From the repository root with Python 3.12 and PyYAML 6.0.2:

```bash
PYTHONPATH=modules/ci/src:modules/build/src python -m unittest discover -s modules/ci/tests
PYTHONPATH=modules/build/src python -m unittest discover -s modules/build/tests
PYTHONPATH=modules/pages/src python -m unittest discover -s modules/pages/tests
```

For CAD checks see [Model verification](verification.md).
CI prints readable scope and performance summaries, model assertion names,
status and edit counts. The model-phase table summarizes existing timed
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

On the current EXP CBPF runner, `ci.yml` is the only dependency-pin source.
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

Permanent build publication is enabled after the complete qualified inventory is restored. Ordinary builds must match the requested merge source, workflow event, checkout and current remote branch before selection. Independent qualification uses the same requested source; historical explicit qualification retains its immutable source. Successful EXP builds dispatch the independent EXP renderer after build publication. The trusted MAIN publisher receives its static package. EXP publication is restricted to a complete full/regression build of its single active owner from the exact EXP ref. It replaces only build/exp, never DEV, MAIN or TEST. The active independent renderer is retained; compatible workflow changes are verified on the separate EXP source. The scope tests verify that publication preserves sibling scopes. The live Change 0206 acceptance also compares Git trees before and after the EXP build and Pages updates. The current DEV TEST reviews are separate static packages under /test/pr-N/; they do not depend on the disabled EXP rolling writer.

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

Hugo consumes the recorded model source, build plan and generated artifacts.
Use a separate, clean generated-branch checkout containing the selected scope.
The Pages module restores exact source ancestry to preserve Git-derived
modification dates and verify that the generated model source is an ancestor
of the renderer. It never runs CAD.

To create the same read-only static package as the EXP renderer:

```bash
PYTHONPATH=modules/pages/src python -m cad_model_pages.scope_render \
  --repo . --build-root /path/to/generated-checkout \
  --destination build/pages/package --scope exp \
  --renderer "$(git rev-parse HEAD)" \
  --base-url https://example.test/catalog/
```

The generated checkout may be sparse with only exp materialized. Each
package records the exact renderer SHA, CAD source SHA, generated commit,
plan digest and file manifest. The model source may precede the renderer
when only the website changes. The destination must be new and must not
overlap source or generated inputs. Both remain clean at their recorded
revisions. The trusted MAIN publisher verifies the package and replaces
only /exp/; it does not rerun Hugo or CAD.

For a local read-only preview of an existing durable scope, the legacy
`cad_model_pages.assemble --scope exp` command also reads only that scope.
Complete multi-scope assembly remains a historical local diagnostic and
requires all committed scopes; it is not the permanent publication route.

### Historical rolling TEST

The frozen EXP workflow retains the older rolling TEST proposal as historical
code. It cannot publish a review. For its original design see
[the immutable pre-transfer manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dc9c21a91863bb3752b3060b9729449b4935406d/docs/ci.md).
Current reviews belong to the independently rendered DEV TEST route documented
in the DEV manual. Do not enable the old writer.

### Build pipeline timing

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
