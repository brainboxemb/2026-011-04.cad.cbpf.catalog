# Agent guidance

## Purpose

This repository owns the standalone CBPF CAD model catalog. The original SCPF
catalog is a separate repository and must not be changed by this project's work.

It uses the accepted architecture from
`brainboxemb/template.cad.model-project`. Do not reintroduce CI, build or Pages
patterns from the historical repository when the template already owns that
behavior.

Models and Python capabilities use the same ownership pattern: each item has
its own directory, configuration and tests/verification.

## Mandatory Forge model-authoring skill

Before designing, writing, modifying or reviewing any CAD model source,
read [Forge model authoring](.agents/skills/forge-model-authoring/SKILL.md)
and follow its five-step workflow. Read the file explicitly even when the
agent environment does not automatically discover repository skills.
Read the pinned CBPF model-authoring guide, applicable public API records
and examples as instructed by the skill before proposing code.

Treat CBPF as a declarative parametric CAD language hosted in Python,
not as an ordinary Python geometry problem. Source quality is a separate
acceptance criterion; a successful geometry build is not sufficient.
Identify missing API capabilities upstream rather than hiding workarounds
in model code. The skill complements, and does not replace, the existing
development and qualification policy.

## Mandatory change-report authoring skill

Before creating, updating or reviewing any numbered change record, read
[Change report authoring](.agents/skills/change-report-authoring/SKILL.md).
Read it explicitly, even when skills are not automatically discovered.
Follow its structure, plain engineering English rules and mandatory review
before committing. Keep technical references separate from the explanation.
The same requirements apply to changes written by an agent.
Before writing or revising a final delivery review, apply section 7 of the
same skill. Explain the engineering outcome, verification and acceptance
before listing evidence. A running work log is not a final review.

## Start work

Before changing anything:

1. read `docs/notes/plan.md` and the [development policy](docs/dhf/architecture/development-policy.md); for CI, build or Pages work also read [Repository and CI Architecture](site/content/architecture.md); reserve the numbered change before implementation;
2. create/switch to a short-lived branch from `dev`; never target the former
   SCPF repository's `exp` lane;
3. update root `build.yml.branch` to the exact branch name;
4. select only the required modules/models; use `modules: all` and `models: all` for the whole discovered active inventory, not a duplicate list of IDs;
5. select only the required tasks;
6. keep generated output below `build/`.

## Controlled delivery

Use [numbered change records](docs/dhf/changes/README.md), catalog-local
stepNNNN for functional delivery, and iNNN for infrastructure. Follow
[development policy](docs/dhf/architecture/development-policy.md) for
scope, checkpoints, and [post-acceptance reviews](docs/dhf/history/reviews/README.md).
The upstream dependency step in ci.yml is not a catalog step. No new milestone
or snapshot is created for a retrospective.

## Engineering quality

Follow the shared [Python coding style](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/python-coding-style.md)
and [engineering principles](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/engineering-principles.md).
For maintained verification, use the Stepdown Rule, document the independent
design contract and test purpose, and keep historical evidence separate from
current model requirements. See [verification](docs/verification.md).
Do not introduce a second specification or test framework just for cleanup.

## Model source readability

Review actual model code, not just its verification. Use physical product
names, clear dependency ownership and the Stepdown Rule. Write concise
English docstrings and inline comments that explain construction intent.
Include compact ASCII diagrams in model sources where the coordinate frame,
profile section, pattern stations, clearances or assembly layout are otherwise
hard to understand. Label the real dimensions or parameter names, and keep
the drawing consistent with the code. Straightforward operations do not need
redundant comments. Keep single-use sketch profiles in their owning
construction method; do not extract lists of Path2D elements merely to
call them once. Keep build() readable as the top-level mechanical construction sequence.
Extract cohesive component-local methods for meaningful engineering steps even
when called only once. Keep each step's sketch, symmetry and material operation
together. Keep simple CAD calls inline; avoid both oversized build() methods
and fragmented one-use element lists. Use separate functions for actual reuse
or necessary mathematical calculations. External verification documents cannot substitute for
readable model source. Record concrete source improvements or justified
retention separately from verification results.

## Documentation for users

Write user-facing documentation in plain, accessible engineering English.
Address the engineer who wants to use or understand the product, not an
architecture review board. Use familiar engineering terms, short direct
sentences, concrete dimensions, examples and tables where they help.
Explain technical terms only when needed. Avoid inflated language,
abstract architecture jargon, bureaucratic wording and unnecessary detail.

A model verification specification must begin with a model description and tell
the reader what is checked, the
independently expected result, how to check it, and the pass/fail limit.
It must be usable without reading the test code or the development history.
Explain why the selected method is appropriate where that helps the reader.
Keep research, benchmarking, test-framework analysis, implementation
discussions and verification results in their own technical records,
not in the user-facing verification specification. Link those records when useful
instead of repeating them. Do not turn a verification specification into a
verification of the verification process.

Use the same plain engineering language in code comments and docstrings.
When introducing a project-specific class or helper, briefly explain what
it does, what it works on and what it returns when that is not obvious
from its name. Do not expect the reader to know internal terminology.

Before submitting documentation, read it as an engineer unfamiliar with
the implementation. Prefer a short, useful document over an exhaustive
account of the work performed.

### Timing terminology

Use concrete engineering terms in documentation, CI summaries and user reports.
Do not use the expressions "native execution", "native time", or the Dutch
"native uitvoering" as timing labels. They do not identify the measured work.

- **CAD build and verification time**: elapsed time of the CAD batch inside
  the container, including model generation, applicable checks and exports.
- **Total build pipeline time**: elapsed time of the build pipeline, including
  dependency preparation, container image retrieval and container execution.
- **CI job time**: elapsed time of the complete GitHub Actions job.
- Name individual operation timings explicitly, for example parameter-change
  time, STEP comparison time or drawing export time.

State the scope of each measurement. Do not equate CAD batch time with pure
SolidCraft kernel calculation time or imply that the program runs directly on
the host OS. Machine-readable field names and historical logs remain unchanged.

## Continuous work and reporting

When the maintainer requests an uninterrupted work block, treat the requested
duration (normally about 30 minutes) as an active-work target, not a reporting
interval. Continue the agreed task through implementation, review,
qualification, and integration wherever the available execution session allows.

- Do not end a work block merely to report progress, a completed subtask, a
  started CI run, or a pending result. Continue with useful independent work
  while CI runs; do not restart CI without a technical reason.
- Keep a concise work log for the final report: actual actions, timestamps
  where available, changes, qualification results, interruptions and their
  reasons, and unresolved blockers. Distinguish active work, elapsed time,
  and automated CI time; never invent labor duration or count overlap twice.
- Report at the end of the agreed work block or when the agreed deliverable is
  complete. Interrupt earlier only for a decision genuinely requiring the
  maintainer, a material blocker with no useful remaining work in scope, or
  an actual execution/session limit. Do not send routine status-only updates
  unless explicitly requested.
- If the execution environment forces an early return, state the actual
  limitation in the report. Do not confuse an active work block with
  unattended background work or promise work beyond available execution.

Do not widen the agreed scope or manufacture work just to fill the target
duration. Maintain the normal qualification and merge gates throughout.

## Branch model

Catalog restoration (#178, Changes 0111–0115): the complete qualified
inventory is restored and the stable renderer accepted by #385. Successful
ordinary permanent builds dispatch their own Pages renderer after the trusted
publisher is activated on MAIN (Changes 0194–0195). Until activation, retain
the legacy MAIN dispatch. Independent TEST publication uses a read-only
renderer at the exact owner-authorized same-repository DEV PR head. A generated
preview is independent of its verification result. A failed build retains the
last preview with its actual source revision, or shows that none exists.
Independent catalog verification never publishes. Incomplete models may be active only on a review PR; do not activate
unaccepted models on permanent lanes.

Permanent source branches are `main`, `dev` and `exp`. MAIN and DEV retain
their ordinary verification policy. EXP is an isolated experiment lane;
its current historical source must be reconciled with accepted infrastructure
before activating it. Do not reset or force-push EXP. Keep exactly one active
model owner on an experimental CAD request, with full or regression
verification; other owners stay process-disabled.

Required integration:

- short-lived branch -> `dev` or `exp`: squash;
- `dev` -> `main`: merge commit when promoting accepted development;
- `main` -> `dev`: merge commit only when `main` contains actual content
  that is not already present on `dev`, for example a stable-branch hotfix.

### Mandatory merge execution rule

This repository deliberately does **not** let an agent choose the merge method.

For every source-branch integration above, an agent MUST post `/merge` on the
pull request and let `.github/workflows/merge-policy.yml` perform the merge.

An agent MUST NOT:

- call GitHub's direct merge API;
- enable or use auto-merge;
- use a UI merge as a fallback;
- manually choose squash, merge or rebase.

If `/merge` fails, stop the integration and repair the merge-policy path.
Never bypass the policy. This rule exists specifically to prevent an agent from
selecting the wrong merge method.

Do not create a `main` -> `dev` PR merely to copy the promotion merge
commit back into `dev`. Never merge EXP into DEV or MAIN, or merge an entire
permanent source lane into EXP. Deliver proven experimental changes as a fresh,
DEV-based change, with its normal independent qualification.

Temporary branches use only configured prefixes from root `ci.yml`.

After a successful same-repository short-lived PR is merged into `dev` or `exp`, its
exact integrated source head may be removed by `modules/branch-cleanup` if no
open PR uses it as head or base. The scheduled sweep also retires an exact
closed, unmerged same-repository PR head by atomically creating an archive tag
and deleting its working branch with an exact Git lease. Advanced/reused and
no-PR heads require an explicit owner retirement request with branch and full
SHA. Preserve their original commits in the same archive namespace. Never
remove an active or unarchived unmerged head.

`main`, `dev` and `exp` are never cleanup candidates.

The generated `build` branch is not a source branch. It stores generated
technical output for the permanent source scopes and is never a cleanup
candidate.

The generated `gh-pages` branch is also not a source branch. Each permanent
branch renders its own scope from the corresponding durable CAD output.
TEST reviews use `/test/pr-N/` with a title-based index at `/test/`. The
trusted MAIN publisher installs only an authorized static package and
preserves sibling scopes. Never merge generated branches into source.

## Migration discipline

Place active CBPF modeling Python in `cbpf/` only. Put model-owned expected
results, Python checks, shared verification helpers and verification reports in
owner-local `verify/`, mirroring the relative source path below `cbpf/`.
Use human-readable `*.expected.yml` for independent static expectations and
`*.verify.py` for necessary behavioral checks. Follow [verification.md](docs/verification.md).
Do not add synthetic CAD model roots or copy generated observation JSON into source. Keep retained historical SCPF files in `scpf/` until their model is
migrated; do not rename a historical source just to change its branding.
The neutral builder schema and upstream `cbpf.forge` module are unchanged.

The former exp lane in `brainboxemb/2026-011-02.cad.solidcraft` is the historical
source of migration evidence and independent production geometry. The standalone
catalog owns all new CBPF model work. Preserve immutable reference blobs and
original issue/PR links. Do not copy changes back to the SCPF catalog.

Use directory groups for ordering: basic 10, components 20, subassemblies 30,
assemblies 40. Priority is ordering only, not a dependency mechanism.
Presentation stays in model-local `model.yml`. Use human-readable model
and variant titles with spaces and consistent capitalization (for example,
`Corner Bracket`, `Basic HUB75 Screen (2-Panel)`). Keep Python identifiers
and physical CAD definition names distinct from these labels; preserve real
product names and established acronyms. Source/build identity stays in
model-local `ci.yml`. Add verification or dependencies through explicit
supported contracts, not repository-local exceptions.

## Completed model migration report

After each model migration is accepted (including the permanent dev gate),
record the retrospective under the numbered delivery in
`docs/dhf/history/reviews/`. Keep the model-local `verify/verification.md`
as the current design contract; link historical model evidence rather than
maintaining a second active qualification document. Record exact PR,
commit, upstream pin and CI evidence, CAD build and verification time and total build pipeline time per run,
elapsed timestamps where available, changes required, errors and avoidable
work, unresolved limitations, and concrete improvements for the next model.
Never infer active labor from elapsed time or count overlapping tasks twice.
Do not mark unfinished/parked diagnostics as completed. Keep reports concise,
retain independent geometry evidence and consolidate product-specific checks
before running CI; generic API mechanism tests belong upstream.

## Model source and reference ownership

Independent designs own their own local component/subassembly definitions.
Do not import design-specific geometry from another final assembly just to
avoid duplication. Reuse an existing generic component only where it
represents the same design intent. Do not introduce a shared screen or
subassembly merely because two assemblies have similar geometry.

Every CBPF model owner must have `cbpf/proj.yml` for Remote. Use schema 1 for a single public CI entry, or schema 2 named targets for multiple public variants in CI order. Exclude qualification-only entrypoints. Use portable relative import directories for local helpers and declared transitive model dependencies, ordered as in catalog CI. The existing CI inventory check enforces this convention. Project descriptors do not grant execution permission.

Root `ci.yml` defines `execution.import_paths: [models/**/cbpf]`. In CAD
model authoring sources use `from cbpf import *` (the public API is limited
by CBPF's `__all__`). Use short ordinary module imports from these configured
roots. Reusable Python module filenames use unique, recognizable lowercase
snake_case (e.g. latch_hook.py). Classes use PascalCase; preserve established
physical names and acronym spelling. Functions and variables use snake_case;
fixed constants use UPPER_SNAKE_CASE. Check case-folded reusable module names
across all flat import roots. Do not retain duplicate aliases for a renamed
module. Model owner and group directory names also use lowercase snake_case (e.g.
wood_leddisplay_v1). Keep public model IDs, URLs and physical display labels
unchanged when renaming source paths. Preserve established acronym and version
spelling in physical classes and labels, such as HUB75, MFT and V1/V2;
filenames and directory names use their lowercase equivalents. Do not spell out
repository-relative `models.components...cbpf` imports. For shared design
dimensions use a module import and qualify the constants, rather than a
long list of imported names. Verification/tooling imports remain explicit. Keep
model entrypoints `model.py` and avoid importing them as libraries.
Keep explicit owner dependencies in model-local `ci.yml`.

Place independent reference assets in the owner-local `reference/`
directory, separate from active Python geometry and historical SCPF
sources. New expectation contracts use owner-relative `reference/...`
paths and pin the Git blob. Keep source and toolchain provenance, exact
artifact/source revisions, evidence-backed timestamps, configuration,
retrieval and regeneration instructions in `reference/README.md`.
Never replace an independent reference with candidate output. Reproduce
in a separate location; distinguish byte retrieval, geometry regeneration
and verified results, recording unknown provenance honestly.

## Workflow maintenance

GitHub Actions YAML files describe orchestration only: triggers, permissions,
checkout, module commands and artifacts. Keep executable policy in the existing
Python modules with unit tests; do not embed Python programs in workflow YAML.
Every initial checkout must explicitly declare ref, fetch-depth: 1,
fetch-tags: false, and the required credential policy. Source checkouts use
the exact event or requested commit; generated inputs use the required sparse
scope. Restore necessary exact commit ancestry through a tested module,
never an all-refs fetch. Keep the workflow/job inventory in docs/ci.md and
the architecture synchronized with the implementation. Regression tests must
enforce these boundaries. Read [Repository and CI Architecture](site/content/architecture.md) for workflow steps, selection decisions, evidence reuse and implementation/tests. See the [CI manual](docs/ci.md) for local commands and reports. Qualification never publishes or dispatches Pages.

## CI selection modes

CI has three modes.

### Work branch / PR

If `build.yml.branch` matches the actual branch, use its explicit
module/model/task selection.

If it does not match, ignore `build.yml` and run full. A stale build file is
not a CI failure.

### process-disabled model owners

A model-local `ci.yml` may set `process: false` to park that physical owner.

The owner remains discoverable and dependency-validated. A matching work-branch
`build.yml` may explicitly select it for focused work. Normal/full/incremental
automatic selection on permanent lanes excludes it, and dependent expansion
must not automatically re-add it.

### model-local qualification cases

A model owner may declare `qualifications` alongside `source` or `variants`.
Each case uses the ordinary `{id, source}` contract (optionally `snapshot`),
with a globally unique internal ID and an independent model-local expectation.
The normal selected-owner build executes these cases and records their native
evidence; they are not public product variants and never enter a generated
build scope or Pages catalog. Keep public IDs under `variants` only. A parked
owner remains parked for automatic selection, including its qualification cases.

### CBPF verification split

Model tests own independent design assertions and reference geometry.
Generic API, native engine and serialization mechanism qualification belong
to CBPF/runtime. Do not duplicate those checks per model or repeat a native
edit solely to evaluate another assertion on the same state. Keep model-local
persistence checkpoints only where they protect a distinct design risk;
preserve all independently required design-state checks.

Verification requirements must be SMART: identify the actual product and
state, observable quantity or behavior, independent expected value and
acceptance tolerance, applicable limits, and the gate at which it must
be demonstrated. Initial qualification of a new or substantially changed
model may require more extensive exploration and boundary evidence than
routine requalification of an unchanged design. Requalification must
demonstrate the relevant accepted requirements and affected risks at the
new source/toolchain; it need not repeat historical feasibility research.
See the distinction in [verification.md](docs/verification.md).

Test infrastructure is not frozen. Improve or replace a framework when
it makes the tests simpler to author, understand, maintain or execute and
demonstrably supports the required evidence. Prefer one coherent
architecture over parallel implementations. Do not introduce workarounds
for missing or defective public CAD capabilities; address the owner of the
defect. Verification requirements and tolerances may evolve for documented
design reasons, never merely to make CI green or meet a timing target.

Use baseline, focused, regression or full according to the
[selection and verification policy](site/content/architecture.md#4-selection-decisions-and-verification-profiles).
Full model qualification is required for activation and new SolidCraft
capability. Explicit focused/regression/full work-branch selections are
exact; include affected consumers deliberately. Keep verification-only
files out of model geometry imports. Do not block unrelated work on an
independent qualification, but inspect the actual evidence before promotion.

### dev and main

DEV and MAIN ignore work-branch `build.yml`. EXP and its temporary PRs
instead use the persistent matching `branch: exp` request, with explicit
module/model selection and one active owner for CAD. EXP never participates
in independent DEV qualification. Follow the independent
ordinary-build and qualification baselines and exact promotion-evidence
rules in the architecture. Missing or unsafe evidence falls back to full.
Never treat a successful ordinary build as independent qualification.

## Build output

Successful permanent-branch model builds publish to the generated branch
configured by `ci.yml.generated.build_branch`.

The generated branch contains complete build scopes:

```text
dev/
  build-plan.json
  models/
main/
  build-plan.json
  models/
```

PR/work-branch CI has read-only source permissions. A same-repository DEV PR
may request TEST output in its matching `build.yml`. After CAD CI, including
failed model checks, a separate read-only PR job renders its own selected
models and packages referenced CAD files. After cutover, `pages-publish.yml`
authenticates the exact owner-authorized run and copies the static files; it
never executes candidate code or merges source. `test-publication.yml` only
notifies the trusted index reconciler of review lifecycle changes.
Incremental
`dev` publication replaces only rebuilt model directories and preserves other
active model output. `main` is full and replaces its complete scope.

## Pages

Hugo/Hextra presentation lives below `site/`.

The page data boundary is explicit:

- `model.yml`: presentation metadata;
- `ci.yml`: build/source identity and variants;
- generated `build/main`: accepted model artifacts;
- optional model-local `page.md`: additional background prose;
- optional model metadata `extra_views`: additional reference/build views;
- optional model metadata `source_files`: model-relative Python sources displayed after the selected entry point.

Shared layouts must not branch on model names. Model-specific content belongs in
model-owned metadata/resources. Pages never runs Forge or SolidCraft.

Pages runs separately from permanent CAD CI. Successful ordinary permanent
builds dispatch branch-local `pages.yml` after publication and finish without
waiting. The first accepted MAIN build after cutover dispatches all three
permanent renderers once. Renderers are read-only and use their own code and
matching generated scope. The MAIN-only `pages-publish.yml` verifies the
exact run, package digest, file inventory and current source identity; it
changes only the authorized destination in `gh-pages` using non-force Git
updates. TEST lifecycle reconciliation owns the index and removes only
receipt-owned closed reviews. The legacy rolling TEST data is not a PR-owned
preview; retire it explicitly after a replacement is confirmed.

## Item impact

Impact is declared by the item that owns it, not by a central model catalog.

Use the existing module-local and model-local watches and impact settings; see the [selection decisions](site/content/architecture.md#4-selection-decisions-and-verification-profiles) for the exact policy.

An item may add extra watched paths, for example its thin workflow YAML.

## Python modules

Every Python capability is a standalone item:

```text
modules/<id>/
  ci.yml
  pyproject.toml
  src/
  tests/
```

Tests for a capability live under that module. Root-level Python tests are not
allowed.

## Models

Every CAD model is a standalone item below `models/`.

Do not create a central model catalog in Python.

For the standalone catalog, the imported model-owner directory structure
is authoritative. Move Forge sources and independent verification into the
corresponding existing family; do not introduce separate owners for partially
qualified variants or for a different modeling backend. Keep the existing
family variant IDs and use optional modeling features/configurations for
non-default states. Retain unqualified sources and diagnostic evidence without
publishing them as extra products. Do not alter the generated directory contract
to compensate for temporary migration fragmentation.

## Workflows

Workflow YAML stays thin and bootstraps only its owning module.

Normal CI verify/build jobs use ref-scoped concurrency with cancellation so a
newer run supersedes an older build. The DEV qualification scheduler is not in
that concurrency group; full qualification is isolated by exact source SHA.

## External ownership

CBPF compiler/API behavior remains owned by `brainboxemb/lib.py.cad.cbpf`.
The SCPF production library is a separate historical reference.

Normal repository CI/build/merge/cleanup behavior is inherited from the
accepted template architecture and remains local to this repository.

## CBPF consumer pin

The upstream repository is `brainboxemb/lib.py.cad.cbpf` (renamed from
Forge DEV on 2026-12-06). The repository name does not determine the Python
package at an immutable revision. From S83 the historical upstream has one active root package (`src/forge`,
`pyproject.toml`, distribution `forge-dev`). Install from the exact accepted
commit in `dependencies.forge.version`, without a subdirectory. The
`snapshot: stepXXXX` field identifies the milestone in build evidence and
selects the native DEV adapter; it is not a filesystem path. Historical
standalone snapshots are archived upstream on `archive/steps` and tagged
`snapshot/stepXXXX`; resolve an exact commit before pinning. Never use a
moving branch as a consumer pin. Requalify all active catalog owners when changing this pin. Historical SCPF
release installation from `cadlib/` is not the active CBPF toolchain.
The S107 consumer uses distribution and public namespace `cbpf`.
Promotion requires an accepted upstream CBPF namespace revision (#526/#527)
and full catalog qualification at the exact pin. Previous consumer commits retain their
original package and immutable upstream pins. Do not add a package alias,
change an old snapshot, or mix the identity migration with geometry.

## CBPF model authoring boundary

Normal model sources, including imported model helpers, use only documented
public CBPF APIs. Do not import cbpf.frontend, cbpf.ir, cbpf.backend, or
other internal implementation modules, even for typing or temporary fixes.
A missing public capability is an upstream issue, not permission to bypass
it. Keep the affected model or variant unqualified or defer it; never merge
an internal API workaround just to obtain green CI.

## i004 acceptance and temporary publication freeze

The EXP branch retains the isolated experiment and its evidence. Do not merge its tree or temporary selection into DEV. The integrated CI and build modules use one CBPF pipeline with the exact root pin; historical SCPF regeneration belongs to its historical checkout. The historical Change 0021 freeze was superseded by the maintainer-approved Changes 0111–0112 after full catalog qualification. Changes 0151 and 0158 supersede the manual TEST route from Change 0149; follow the current branch and publication rules above. See [CI](docs/ci.md).
