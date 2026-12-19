# Catalog model manual

This guide explains how to open, configure and build a catalog model.
For CI commands, integration and publication, see the [CI manual](ci.md).
For the workflow design, see [Repository and CI Architecture](../../../site/content/architecture.md).
Root `ci.yml` is the authoritative dependency and execution configuration.
The snapshot label identifies an upstream milestone, not a package directory.

## Model import paths

The root `ci.yml` owns the ordered model module search directories:

```yaml
execution:
  native_workers: 3
  import_paths:
    - models/**/cbpf
```

These are repository-relative directory patterns, resolved in the CAD worker from the repository working directory. `*` and `**`
are supported. The build plan retains the patterns; each existing Forge
session receives them once. Do not modify PYTHONPATH or add package wrappers.
Reusable modules must have recognizable unique lowercase snake_case filenames.
Model owner and group directories use the same convention. Keep public IDs and
physical labels unchanged. Name model classes and reusable modules after the
physical component or assembly (for example, `MountingRailM8` in
`mounting_rail_m8.py`), not an implementation strategy
such as `LengthDriven`. Parametric behavior belongs in the model's parameters
and documentation. Use a distinguishing suffix only for a genuinely distinct
supported representation or physical variant. Ordinary model
entrypoints remain `model.py` and are not imported as a library.
For local CLI use from the repository root, pass
`--import-path "models/**/cbpf"`. Keep dependency IDs in the model-local
`ci.yml`; presentation-only `model.yml` is not a loader configuration.

## Local bootstrap

Run after cloning or whenever the pinned CBPF source changes:

```powershell
.\bootstrap.ps1
python -m cbpf --help
```

Bootstrap checks the installed VCS commit; the SolidCraft runtime is separately
verified in CI. Use the documented public API from the exact pinned CBPF
revision. Historical catalog commits retain their original SCPF or Forge DEV
distribution, source and verification.

## Qualifying a new CBPF pin

On a temporary dev-targeted branch, update `dependencies.forge.version` and
the accepted milestone in root `ci.yml`. Use the immutable accepted upstream
commit, not a moving branch. Select the complete catalog and full verification:

```yaml
schema: 1
branch: chore/cbpf-pin-qualification
modules: all
models: all
tasks: [test, build]
verification: full
```

Keep the independent geometry and parameter contracts unchanged unless an
approved model-design change explicitly requires different evidence. Record
the exact upstream and consumer qualification before integration. The older
SCPF release-only qualification override is not the active CBPF pin contract.

## Review a candidate model

For a matching work-branch `build.yml`, request `output: {scope: test}`
along with the build task and the appropriate verification profile. The exact
same-repository DEV PR gets a separate review at `/test/pr-N/`, listed under
`/test/`. The renderer is read-only. The trusted MAIN publisher verifies and
installs the selected package, including its index. Failed checks are shown
with their actual evidence; an earlier available preview is identified by its
original source. Independent qualification never publishes.
See [CI and GitHub Actions](ci.md#independent-test-reviews).

## Model verification layout

The model owner has sibling `cbpf/` (modeling source), `verify/` (expected
results, Python checks and reports), `reference/` (independent reference
assets) and, when retained, `scpf/` (historical source).

For `cbpf/model.py`, use `verify/model.expected.yml` and
`verify/model.verify.py`. Mirror variant subdirectories exactly:
`cbpf/edge/tube.py` maps to `verify/edge/tube.expected.yml` and
`verify/edge/tube.verify.py`. The loader rejects obsolete JSON expectations and source-adjacent sidecars.
See [Verification](verification.md) for the authoring contract, field definitions,
examples, local commands and failure diagnostics. No compatibility fallback
or duplicate test execution.
Shared test helpers live in `verify/`, not the CAD import search path.
Keep the current design contract in `verify/verification.md`; accepted delivery reviews belong in DHF history. Reference STEP
paths remain owner-relative and Git-blob pinned.

## Model identity and legacy URLs

For a public model rename, change its model-local `ci.yml` id, dependent
owner ids, work-branch selections and native scheduling weights together.
Generated build plans and artifact directories use the new id automatically;
publication removes inactive ids from each rebuilt scope.

Declare old public page slugs in the corresponding presentation metadata
(`model.yml`, or its variant entry), for example:

```yaml
aliases: [old-model-id]
```

Aliases are sibling model slugs, not paths or build ids. Hugo creates a
redirect in each published website scope, and Pages verification checks its
target and rejects conflicting aliases. Historical commits and pinned
geometry references keep their original identifiers. Old direct links to
generated build-branch files are not redirects; use their immutable commit
URLs for historical evidence or the new model page for current artifacts.

## Independent STEP reference assets

Each owner stores all retained STEP files in `reference/` (variant
subdirectories are allowed). Its `reference/README.md` records the origin,
exact Git blob, source and artifact revision or oracle run, toolchain,
known timestamps and reproduction procedure. A model's
`*.expected.yml` references the file with an owner-relative path such as
`reference/corner/left-reference.step`. The loader checks the path and
pinned Git blob; no fallback to source-adjacent STEP files exists.
Generated builds remain under `build/`.

For historical production output, use a separate checkout of the exact
historical catalog revision, Python 3.12 and Docker. Use the model-local
README's source and build revisions, model ID and pinned image digest.
A recorded digest alone does not pin the replay: in the disposable checkout,
set the historical runtime image to its original `tag@sha256:...` reference
if supported by that runner (the V1/V2 production runner accepts this form).
Where supported, pass the exact Forge commit via `--forge-ref` instead of
relying on a release tag. Keep the original checkout changes uncommitted.
If the runner does not support immutable references, verify the resolved
commit and pulled image digest before accepting any replay evidence.
Run the historical build runner (`PYTHONPATH=modules/build/src python -m
cad_model_build --repo . --namespace main --model <id>`) without
publishing. For diagnostic oracles, use the exact source revision and
historical run's selected build/entrypoint. Compare geometry against the
unchanged retained asset. Never copy candidate output over the reference.
Historical archive retrieval is distinct from a fresh native replay.

## Item impact

Item-local `ci.yml` may declare:

```yaml
impact: self
```

or:

```yaml
impact: models
```

or:

```yaml
impact: full
```

Items can add extra watched paths:

```yaml
watch:
  - .github/workflows/ci.yml
```

Model ids are discovered from model roots; they are never centrally listed in
Python.

### Model group priority

A directory above one or more model roots may define build ordering:

```yaml
schema: 1
kind: group
priority: 20
```

Models inherit the nearest ancestor group. Lower values build first; equal
values are ordered by physical owner id. If no group exists, priority `1000`
is used.

The catalog group ordering is:

```text
basic          10
components     20
subassemblies  30
assemblies     40
```

Priority controls ordering only. It does not imply a model dependency and does
not propagate selection.

### Model dependencies

A model that consumes another physical model owner declares that relationship
explicitly in its own `ci.yml`:

```yaml
dependencies:
  - hub75-panel
  - corner-bracket
```

Dependencies name physical owner ids, not build-variant ids. Unknown, self and
cyclic dependencies are invalid.

Automatic source/configuration selection and baseline work selections expand over downstream dependents. Explicit focused/regression/full work selections are exact; select affected consumers deliberately. A change to a reusable
component therefore also rebuilds every consuming assembly. An automatic
change to the owner-local `verify/` directory selects that owner without
propagating to consumers.
These are test-only inputs, not model source. External watches and unknown
inputs remain conservative; explicit focused/full work selections are exact. The build plan orders selected dependencies before
their consumers; directory priority and owner id remain the deterministic order
among models that are otherwise ready.

## Model builds

Root `ci.yml` pins the complete qualified CAD toolchain:

- CBPF repository and exact immutable source commit;
- released SolidCraft runtime image and exact SolidCraft version.

Model-local `ci.yml` owns build execution. A minimal processed model declares
its id and Forge source. The primary `model.png` uses the normal SolidCraft
snapshot view unless the model explicitly owns a primary review camera.

The primary camera is optional and separate from additional named snapshots:

```yaml
snapshot:
  camera:
    target: [0, 0, 160]
    yaw: -0.24
    pitch: 0.20
    distance: 920
    fov: 0
```

Only optional build extras belong in the model config, for example STL or
additional named snapshots:

```yaml
schema: 1
id: simple-box
builder: forge
source: cbpf/model.py
process: true

artifacts:
  - stl

snapshots:
  - name: top.png
    camera:
      target: [0, 0, 5]
      yaw: 0
      pitch: -1.55
      distance: 90
      fov: 0
```

If `snapshot` is omitted, the primary `model.png` uses SolidCraft's default
camera. If `snapshots` is omitted, no additional named PNGs are rendered.
Additional snapshots may provide their own camera independently of the primary
snapshot camera.

A physical model root may own multiple build variants. CI still selects the
physical owner once; the build plan expands all of its variants. Pages presents
a multi-variant root as one physical owner with the variants underneath it.
Existing variant detail URLs remain stable.

Owner-level `title`, `tagline` and `description` are optional presentation
metadata. `variant_groups` may group build-variant ids on the owner page:

```yaml
title: Guide Rail
tagline: Guide-rail family with multiple interface profiles
description: Shared guide-rail component family.
variant_groups:
  - title: Standard
    variants: [guide-rail]
  - title: Alternatives
    variants: [guide-rail-makita]

variants:
  guide-rail:
    title: Guide Rail
    tagline: Standard profile
    description: Standard guide-rail profile.
    parameters: 800 mm
  guide-rail-makita:
    title: Guide Rail — Makita
    tagline: Makita profile
    description: Makita-compatible profile.
    parameters: 800 mm
```

`variant_groups` is presentation-only and follows variant ids from `ci.yml`.
A variant may appear in at most one declared group. Variants not listed in a
group remain visible under `Other variants`. Without owner-level presentation
metadata, Pages falls back deterministically to the first declared variant.

The build configuration remains:

```yaml
schema: 1
id: guide-rail
builder: forge
process: true

variants:
  - id: guide-rail
    source: cbpf/model.py
  - id: guide-rail-makita
    source: cbpf/makita.py
```

`source` and `variants` are mutually exclusive. Owner-level `artifacts` and
`snapshots` apply to every variant. Variant output is stored by variant id,
while the plan also records the physical owner id.

## Build outputs

The build module discovers owners, expands their selected variants and writes
the exact build plan. The pinned CBPF/SolidCraft pipeline generates SC, STEP,
model images and declared optional STL, snapshot or drawing outputs. It records
model and verification evidence alongside the generated files. Current
output is written below `build/` in the checkout. Successful permanent
source builds write only the corresponding scope in the generated build
branch (`main/`, `dev/`, `exp/`). TEST packages are per PR and do not replace
a permanent build scope. See the [CI manual](ci.md#publication-boundaries)
for publication and evidence reuse.

## CAD workers and performance

CBPF uses the root `ci.yml` setting:

```yaml
execution:
  native_workers: 3
```

The supported range is 1–4; omitting the setting defaults to 1.
More than one worker requires the Forge DEV snapshot adapter. All workers
share one pinned Docker runtime and version probe, but each has a persistent
build session and an independent verification session. Selected dependency-
connected variants stay in the same worker in topological order; independent
groups are allocated longest estimated duration first. Output paths remain
exclusive to each variant, and incomplete or failed batches cannot publish.

Every CAD run provides a CI job summary and a downloadable
`cad-performance-<run-id>-<attempt>` artifact containing current reports when available:

- `performance.json`: CAD build and verification time, requested/effective workers,
  CPU metadata, model phases and direct RPC counts/timing;
- `host-performance.json`: wheel, compile (release adapter), Docker pull/run
  and total build pipeline time;
- `native-batch-sessions.json`: actual process starts and session evidence.

Phase/RPC times are inclusive; summed worker times overlap and must not be
interpreted as elapsed wall time. Compare exact pins, model inventories and
runner environments before attributing differences to implementation changes.
Initial CI checkouts use depth 1; the owning modules retrieve the required ancestry.

## Pages presentation

Pages uses the metadata in owner-local `model.yml`, the build identity in
`ci.yml` and the matching generated build plan. It never runs CAD. The
permanent source branches render their independent scopes, and TEST previews
are PR-specific. The trusted MAIN publisher writes authorized static scopes.

The primary model layout is shared. Model-specific additions use optional
`page.md` for background prose and declarative `extra_views` in metadata for
reference/build images. An optional `source_files` list displays supplementary
model-local Python files after the selected entry point from `ci.yml`:

```yaml
source_files:
  - cbpf/geometry.py
  - cbpf/helpers.py
```

Owner-level files apply to every variant; a variant's presentation metadata can
append its own list. The order is preserved and repeated paths (including the
entry point) are displayed only once. Paths are relative to the physical model
directory and must refer to existing Python files within it. Each file is shown
with its original path, syntax highlighting, copy button and GitHub link.
This is presentation-only; it does not change Forge execution or build identity.

Extra-view kinds distinguish ownership explicitly:
`url` renders a normal external provenance/reference link, `asset` renders a
source-owned local presentation asset, and `build` renders a durable generated
snapshot. Remote images used visually on a model page must be acquired once,
downscaled to an appropriate review size, stored beside the model source and
referenced through `asset`; the generated page must not depend on a remote
image URL. Do not add model-name branches to shared Hugo templates.

## Scheduling weights

`modules/build/native-weights.json` contains scheduling hints, not cached
test results. Refresh both profiles using successful full and baseline
native performance JSON for the same exact source, toolchain and complete
case inventory. For example, from the downloaded Actions artifacts:

```sh
PYTHONPATH=modules/build/src python -m cad_model_build.native_weights \
  --full full/performance.json --baseline baseline/performance.json \
  --full-run 47802925845 --baseline-run 47805991295 \
  --output modules/build/native-weights.json
```

Qualification-only cases are included. Missing weights are reported in
parallel performance evidence; do not make a new variant's default weight
permanent. Use current complete evidence rather than treating historical timing hints as acceptance. Worker count and verification gates are separate decisions.

