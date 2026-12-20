---
title: "Repository and CI Architecture"
type: docs
description: "How the catalog discovers, builds, verifies, integrates and publishes CAD models."
---

This is the engineering description of the catalog, not a development log.
For operational commands and reports use the [CI manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/architecture/ci.md).
For model requirements use [Model verification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/architecture/verification.md).
Implementation links point to DEV.

## 1. Repository ownership

The architecture follows the [model-project template](https://github.com/brainboxemb/template.cad.model-project) and the [original SCPF catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft). CBPF is a different CAD dependency, not a reason to duplicate the model inventory.

| Input | Responsibility |
| --- | --- |
| Root [ci.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/ci.yml) | Branch names, output branches, dependency pins, execution and directory roots. |
| Root [build.yml](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/build.yml) | Tasks and selection for a matching work branch. Not a model registry. |
| Module-local ci.yml | Module identity, watched files and change impact. Tests live with the module. |
| Model-local ci.yml | Model identity, sources, variants, dependencies, activation and qualification cases. |
| Model-local model.yml | Presentation only: titles, descriptions, model status and maturity, displayed sources and views. |
| Model source, verify/ and reference/ | Construction, independent requirements, checks and reference provenance. |
| Generated build branch | CAD artifacts and plans; not a source branch. |
| Generated gh-pages branch | Rendered website; never builds CAD. |

```mermaid
flowchart TD
    C["ci.yml: project configuration"] --> D["Discover module and model ci.yml files"]
    W["build.yml or Git change history"] --> S["CI: selection and evidence"]
    D --> S
    S --> T["Module-owned Python tests"]
    S --> B["Build: CBPF + SolidCraft"]
    B --> V["Model verification and exports"]
    V --> R["Reports and build plan"]
    R --> P["Build publisher"]
    P --> G["build/main or build/dev"]
    G --> H["Branch-local Pages: Hugo + verified source"]
    H --> Z["gh-pages"]
```

| Module | Responsibility and implementation | Tests |
| --- | --- | --- |
| CI | [Select, execute and retain evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/__main__.py) | [Selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_selection.py), [qualification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_qualification_selection.py) |
| Build | [CAD pipeline](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/src/cad_model_build/pipeline.py), [publication](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/src/cad_model_build/publish.py) | [Configuration](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/tests/test_config.py), [publication](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/tests/test_publish.py) |
| Pages | [Permanent renderer](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_render.py), [TEST renderer](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_review.py), [trusted static publisher](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_publish.py) | [Scope rendering](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/tests/test_scope_render.py), [TEST preparation](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/tests/test_scope_review.py), [workflow boundaries](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/tests/test_site_contract.py) |
| TEST lifecycle | [Build preview evidence](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/src/cad_model_build/test_preview.py) and [trusted TEST index](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_index.py) | [Review producer](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/tests/test_scope_review.py); [publisher and index tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/dev/modules/pages/tests) |
| Merge policy | [Authorize, merge and dispatch](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/src/cad_model_merge_policy/__main__.py), [branch policy](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/src/cad_model_merge_policy/policy.py) | [Policy](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/tests/test_policy.py) |
| Branch cleanup | [Retire inactive working branches](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/branch-cleanup/src/cad_model_branch_cleanup/service.py) | [Service](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/branch-cleanup/tests/test_service.py) |

MAIN is the catalog scope intended for Google Search. The Hextra head hook uses the existing build scope to emit a Googlebot noindex directive on DEV, EXP and TEST pages. The trusted TEST index has the same directive; non-production pages remain publicly readable. The central sitemap lists the MAIN catalog sitemap, not the other scopes.

CI depends on build, not the reverse. Pages consumes generated artifacts, not the CAD engine. The build adapter can capture additional images of named model configurations in the existing modeling session. It restores the original row before continuing; it does not create another model variant. Workflow YAML declares triggers, permissions, checkout, module invocations and artifact transport. Tested Python modules own selection, identity validation, provenance, assembly and publication policy. Workflow and module changes must update this architecture and the CI manual together.

### Toolchain configuration

Root `ci.yml` pins CBPF by immutable commit, SolidCraft by image and version, and the worker and import-path settings. The isolated EXP branch has its own source and request. Configuration is not a model registry.

### Full and targeted requests

Full work-branch example (replace the branch with the actual branch):

```yaml
schema: 1
branch: issue/123-example
modules: all
models: all
tasks:
  - test
  - build
verification: full
```

CI/Pages documentation example:

```yaml
schema: 1
branch: issue/123-example
modules:
  - ci
  - pages
models: []
tasks:
  - test
```

Use lists for genuine subsets or deliberate parked-owner investigations only. All is resolved at execution by discovery, excluding parked model owners. Selected owners expand into declared variants and internal qualification cases. Internal cases are checked but never published. DEV and MAIN ignore the stale work-branch build file. EXP uses the persistent explicit request described in section 3.7.

Implementation: [load_build and full_selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/config.py), [discovery and select](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/items.py), [project and model inventory](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/src/cad_model_build/config.py). Tests: [config](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_config.py), [selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_selection.py).

## 2. Source branches and end-to-end execution

Main is accepted source, dev is development, and exp is an isolated experiment lane. Temporary branches use configured prefixes.
The maintainer-authorized /merge workflow owns the merge method: temporary to DEV or EXP is squash; DEV to MAIN is a merge commit; MAIN to DEV is only for actual MAIN-only content. EXP never merges into DEV or MAIN, and permanent source lanes do not merge wholesale into EXP. Transfer accepted experimental changes using a fresh DEV-based change and independent qualification. Never merge generated branches into source.

```mermaid
flowchart TD
    A["Temporary branch / PR"] --> B["Read-only CI at exact PR head"]
    B --> C{"Required checks passed?"}
    C -- No --> F["Correct the failure"]
    C -- Yes --> M["Maintainer /merge"]
    M --> D["DEV merge SHA"]
    D --> E["Ordinary DEV build"]
    D --> Q["Independent DEV qualification"]
    D --> K["Branch cleanup"]
    E --> G["Publish build/dev if plan exists"]
    Q --> R["Immutable qualification evidence"]
    R --> U["DEV to MAIN promotion PR"]
    G --> U
    U --> X{"Complete valid evidence?"}
    X -- Yes --> Y["Baseline CAD + all module tests"]
    X -- No --> Z["Full CAD + all module tests"]
    Y --> N["Approved MAIN merge"]
    Z --> N
    N --> O["MAIN build and publication"]
    O --> P["Separate matching Pages renderer"]
    P --> S["gh-pages"]
```

The ordinary DEV build and independent qualification run separately. Each permanent branch renders its own website after a successful ordinary build. An explicitly requested TEST review uses the exact candidate CAD output, even when verification fails. The trusted MAIN publisher accepts static packages only.

## 3. Workflow execution

### Workflow inventory and checkout policy

The [CI manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/architecture/ci.md#workflow-responsibilities) lists every workflow job, its trigger, inputs, outputs, module owner and write authority. The [checkout audit](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/changes/0205-workflow-architecture-audit.md) records measured performance, remaining exceptions and tests. The default is an exact immutable SHA, depth 1, no tags and no persisted credentials for read-only jobs. A job that needs ancestry must retrieve only the required source history; a generated-data checkout must read only its requested scope. Do not fetch unrelated branches merely to resolve one revision.

| Job type | Source history required | Generated data |
| --- | --- | --- |
| Ordinary PR verification | Exact head; promotion and unmatched report-only proof additionally need exact ancestry | Candidate artifacts only |
| Ordinary permanent CI / qualification | Exact source ancestry; qualification also retrieves the immutable dispatch revision and proves ancestry | Matching durable build scope where required |
| Pages PR, permanent and TEST renderer | Exact head initially; restore only renderer ancestry for model dates and proof | Matching build scope; TEST falls back only for missing public previews |
| Trusted Pages writer | Exact MAIN source; full producer/source and generated build commit ancestry; blob-filtered build history with exact plan blob | Fully materialized current gh-pages tip; validated package and plan digest, sibling proof and non-forced update |
| Release preview, publish and distribution | Exact MAIN, generated MAIN and release ancestry as needed | Selected stable package only |
| Merge and cleanup | Exact policy source; remote refs and API evidence | None |

Every initial checkout on this DEV/MAIN implementation declares depth 1, no tags, the required revision and credential policy. CI retrieves source ancestry only for promotion, permanent execution and independent qualification. Release preparation retrieves the exact MAIN and build ancestries; distribution retrieves the exact release ancestry. The EXP implementation is independently maintained; compatible corrections require a separate transfer and verification.

### 3.1 PR verification — ci

```mermaid
flowchart TD
    A["PR event"] --> B["Checkout exact head SHA"]
    B --> C["Resolve work selection"]
    C --> D["Run selected module tests"]
    D --> E{"CAD selected?"}
    E -- Yes --> F["Build and verify selected owners"]
    E -- No --> G["Report selected tests"]
    F --> G
    G --> H["Retain evidence"]
    H --> T{"Explicit TEST request?"}
    T -- Yes --> V["Read-only TEST renderer; see 3.5"]
```

| Step | Input → output | Why / failure |
| --- | --- | --- |
| Checkout | PR head SHA → exact source | Test submitted source, not a moving branch. |
| Prepare and select | Python, root and local config → selection | Matching work file limits scope. For an unmatched same-repository docs PR to DEV, proven report-only paths select only the existing documentation layout checks, without full module suites or CAD. All other unmatched requests fall back to full inventory. |
| Execute | Modules, owners, profile → results and plan | Run module tests first; run CAD only when build task and models are selected. Fail on failed checks. |
| Retain | Completed results, SHA and attempt → artifacts | The CI module declares the retained evidence inventory; Actions transports those exact paths. Full candidate evidence is not independent permanent qualification. |
| Promotion PR | DEV → MAIN → required full proof or baseline with verified reuse | All module tests; fallback to full CAD if complete independent proof is unavailable. |

Code: [entry point](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/__main__.py), [runner](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/runner.py), [promotion](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/promotion.py). Tests: [runner](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_runner.py), [workflow boundaries](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_workflows.py), [promotion](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_promotion.py). A separate Pages PR check is read-only. Same-repository DEV Pages changes retain one diagnostic static package using the permanent scope renderer, together with the existing release and license tests. MAIN-target and fork PRs retain the matching durable preview. No diagnostic package is authorized for publication.

### 3.2 Source integration — merge-policy.yml

```mermaid
flowchart TD
    A["Maintainer /merge"] --> B["Validate actor, PR, branch and checks"]
    B --> C{"Allowed and qualified?"}
    C -- No --> D["Reject"]
    C -- Yes --> E["Merge via configured method"]
    E --> F["Verify base ref advertises merge SHA"]
    F --> G["Dispatch ordinary CI with exact SHA"]
    F --> H["Dispatch branch cleanup"]
```

| Step | Input → output | Why / failure |
| --- | --- | --- |
| Validate | Command, actor, PR and branches → permitted method | No direct agent merge; reject unauthorized or unsupported integration. |
| Merge | Accepted PR → merge result SHA | Enforce branch policy. |
| Bind dispatch | Merge result SHA and remote ref → CI request | DEV implementation waits up to ten ref checks; no dispatch on stale ref. A completed merge is not rolled back; report and recover with exact source. |
| Cleanup dispatch | Merged source → branch-cleanup workflow | Independent from CAD build. |

Code: [workflow](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/.github/workflows/merge-policy.yml), [dispatch](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/src/cad_model_merge_policy/__main__.py), [branch policy](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/src/cad_model_merge_policy/policy.py); tests: [policy](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/tests/test_policy.py). Issue-comment dispatch uses the default branch; promotion #385 activated the corrected dispatcher.

### 3.3 Ordinary permanent build — build

```mermaid
flowchart TD
    A["DEV or MAIN push / dispatch"] --> B["Require exact source"]
    B --> C{"DEV?"}
    C -- Yes --> D["Last successful ordinary DEV baseline"]
    C -- No --> E["All active owners; check receipt"]
    D --> F["Select changed items and impact"]
    F --> G["Tests and baseline CAD if selected"]
    G2["Tests and required CAD profile"]
    G --> H{"Completed build plan?"}
    E --> X{"Complete unchanged published MAIN output?"}
    X -- Yes --> Y["All module tests; retain existing output"]
    X -- No --> G2
    Y --> I
    H -- No --> I["No CAD publication"]
    H -- Yes --> J["Check freshness and completion"]
    J --> K["Publish durable scope"]
    I --> L{"Proved report-only DEV and deployed output current?"}
    L -- Yes --> M["Retain website"]
    L -- No --> N["Dispatch Pages"]
    K --> N
```

| Step | Input → output | Why / failure |
| --- | --- | --- |
| Guard | Request, event SHA, checkout, live ref → verified identity | Reject mismatch before selection. |
| Select | Successful ordinary DEV ancestor + diff, or MAIN inventory → scope | DEV incremental, MAIN all active owners; missing safe history means full selection. |
| Execute | Selected items and profile → results and plan | DEV baseline; MAIN full unless exact receipt permits baseline. Ordinary MAIN may retain a complete earlier build when the same receipt, immutable generated tree, permitted source changes and actual image all agree. |
| Publish | Completed plan, host report and live ref → build branch commit | No plan means no CAD publication. Verified MAIN reuse instead rechecks source and generated MAIN tree and retains the original scope. Other builds check plan digest, source, pins and mode; preserve sibling scopes. The ordinary writer requests a blob-filtered depth-1 fetch of the current generated tip through a dedicated local remote alias. A sparse worktree reads only the target scope (DEV and TEST for legacy rolling reviews); sibling tree IDs and ordinary origin fetch configuration are preserved. Historical MAIN-output reuse retains full ancestry. DEV updates selected output; MAIN replaces entire scope. Competing writes retry from the latest tip; pushes are never forced. |
| Dispatch | Successful ordinary permanent build → matching branch Pages workflow | Read-only matching renderer. Independent qualification does not publish. Only historical sources predating the trusted publisher use the compatibility route. |

Code: [source guard](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/workflow.py), [ordinary history](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/history.py), [selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/selection.py), [publisher](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/src/cad_model_build/publish.py). Tests: [guard](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_workflow.py), [history](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_history.py), [publication](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/tests/test_publish.py). Cancelled DEV runs do not advance the successful ordinary baseline.

### 3.4 Independent DEV qualification — schedule-qualification and catalog-qualification

```mermaid
flowchart TD
    A["Permanent DEV event"] --> B["Require request SHA = event SHA"]
    B --> C["Dispatch impacted qualification"]
    C --> D["Checkout immutable SHA; verify ancestry"]
    D --> E{"Full requested or no safe qualified ancestor?"}
    E -- Yes --> F["All active owners; full checks"]
    E -- No --> G["Select impacts since qualified ancestor"]
    G --> H["Direct owners full; eligible consumers regression"]
    F --> I["Execute selected checks"]
    H --> I
    I --> J["Retain exact scope, report and evidence"]
    J --> K{"All active owners and full checks?"}
    K -- Yes --> L["Eligible independent promotion bundle"]
    K -- No --> M["Partial/regression evidence only"]
```

| Step | Input → output | Why / failure |
| --- | --- | --- |
| Schedule | DEV event and matching SHA → impacted dispatch | Independent of build/publication; mismatch fails. |
| Validate | Exact requested SHA and dispatch ancestry → immutable checkout | The CI module validates the checkout, retrieves the required ancestry and refuses unrelated history. Historical qualification can finish after DEV advances. |
| Select | Successful qualified ancestor, not ordinary baseline → impacted scope | Failed/cancelled runs do not advance qualified history. Manual full or unsafe history selects all. Pure pin updates use catalog regression. |
| Execute | Selected owners → independent evidence | Direct owners full; eligible unchanged consumers regression, otherwise full fallback. Omit redundant publication PNG previews, retain required exports, drawings and design evidence. |
| Retain | Selection, source, completed plan and reports → immutable artifacts | Never writes build or Pages. Only complete full model proof can support promotion. |

Code: [qualification_selection, model_selection and verification_mode](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/__main__.py), [qualified history](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/history.py), [retain_dev_qualification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/promotion.py); tests: [selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_qualification_selection.py), [bundle integrity](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_promotion_bundle.py).

### 3.5 Pages — independent producers and trusted publisher

```mermaid
flowchart TD
    A["MAIN / DEV / EXP"] --> B["Own durable CAD scope + own renderer"]
    C["Explicit TEST PR"] --> D["Exact PR CAD output + own renderer"]
    D --> J{"Missing public preview?"}
    J -- Yes --> K["Prior review then accepted DEV fallback"]
    J -- No --> E
    K --> E
    B --> E["Static package and file manifest"]
    E --> F["Trusted MAIN publisher"]
    F --> G["Authorized scope in gh-pages"]
    H["PR state changes / schedule"] --> I["TEST index and cleanup"]
    I --> G
```

| Step | Input → output | Why / failure |
| --- | --- | --- |
| Resolve | Matching durable scope or exact PR output | No unrelated model scope or central renderer is required. The Pages module restores only the exact renderer ancestry. |
| Render and verify | Own renderer → static package with manifest | Read-only; retain source, renderer and generated evidence, exact review links and local CAD files for TEST. |
| Publish | Trusted workflow/run/attempt, archive and manifest → one destination | Only MAIN writes; rejects stale identity and unsafe files, preserves siblings, retries competing non-force updates. TEST installs its package and reconciles the index in one commit. |
| Reconcile | Current PR metadata and publisher receipts → TEST index | List titles, mark stale previews, remove only closed receipt-owned reviews. |

Ordinary builds dispatch their own branch, except for a proved report-only DEV push or exact merge-policy bot dispatch with current deployed output. A change to the trusted publisher triggers all three permanent renderers once. The TEST renderer is a read-only PR CI job. The current public preview requires no fallback checkout, even when verification fails. A missing public preview enables the prior-review and DEV fallback checkouts. The publisher never reruns candidate CAD or Hugo and
does not interpret the candidate's build schema. Failed verification does
not hide generated previews; failed builds retain the prior review or
matching DEV artifact with actual provenance, or show unavailable.
TEST is independently addressable at /test/pr-N/; navigate by title at
/test/. Lifecycle cleanup is independent of source branch cleanup.
See [CI manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/architecture/ci.md) for ordering and authorization.

Code: [permanent renderer](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_render.py), [review renderer](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_review.py), [trusted publisher](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_publish.py), [index](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/pages/src/cad_model_pages/scope_index.py).

### 3.6 Branch cleanup — branch-cleanup.yml

```mermaid
flowchart LR
    A["Merged PR or scheduled / authorized sweep"] --> B{"Active or protected?"}
    B -- Yes --> K["Keep"]
    B -- No --> C{"Exact integrated head?"}
    C -- Yes --> D["Delete with Git lease"]
    C -- No --> E{"Exact closed PR or explicit retirement?"}
    E -- Yes --> F["Atomically archive tag and delete branch"]
    E -- No --> K
```

The existing post-merge path and accepted DEV/EXP dispatches remove exact integrated heads. Both write jobs share one repository-wide queue; audit remains independent. The scheduled
and authorized default-branch sweep also retires exact closed unmerged PR
heads, preserving each original commit under an archive tag in the same
atomic Git push. No-PR and advanced/reused heads require an explicit owner
request with their exact SHA. Branches used by an open PR as head or base,
permanent/generated branches and unknown prefixes are retained. The audit
is read-only. Report failures and continue other eligible items; never
report an unsuccessful deletion as success. Archive tags are not product
releases. See the [CI manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/architecture/ci.md)
for retirement and recovery commands. Code: [service](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/branch-cleanup/src/cad_model_branch_cleanup/service.py);
tests: [service](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/branch-cleanup/tests/test_service.py)
and [Git lease](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/branch-cleanup/tests/test_github.py).

### 3.7 Isolated EXP execution

```mermaid
flowchart TD
    A["Temporary PR targeting EXP"] --> B["Persistent branch: exp selection"]
    B --> C["Read-only exact-head verification"]
    C --> D["Authorized squash into EXP"]
    D --> E["Exact EXP checkout and source guard"]
    E --> F{"One active selected owner; full or regression?"}
    F -- No --> G["Reject CAD publication"]
    F -- Yes --> H["Build and verify selected owner"]
    H --> I["Replace build/exp only"]
    I --> J["EXP renderer → static /exp/ package"]
```

EXP uses the same CI runner, build pipeline and publisher. A matching
`build.yml` uses `branch: exp`, explicit module/model lists and full or
regression verification for CAD. Exactly one model owner is active and
selected; its public variants and internal qualification cases are verified.
Software-only requests remain possible and produce no CAD plan. A temporary
PR to EXP uses the persistent request, retains its actual temporary source
ref and SHA with explicit EXP base routing, and never publishes. After squash,
the request still matches. Ordinary EXP CI checks exact source freshness
and replaces the whole EXP output scope, excluding internal cases and
preserving MAIN, DEV and TEST. It never schedules DEV qualification or
retains promotion evidence. EXP dispatches its own renderer and the trusted MAIN publisher replaces only
/exp/. The current historical EXP source still uses older checkout and release
logic, which must be adapted without merging another permanent source lane. No direct source
reset or history rewrite is part of the restoration.

Implementation: [CI selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/__main__.py), [publication](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/src/cad_model_build/publish.py), [merge policy](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/src/cad_model_merge_policy/policy.py). Tests: [EXP selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_verification_mode.py), [isolated real Git publication](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/tests/test_publish.py), [merge policy tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/merge-policy/tests/test_policy.py).

### 3.8 Model release — preview, publication and distribution

Release identity is the selected public target ID by default, not its source
owner. A target package contains that target's original CAD output and any
declared generated execution inputs. Source dependencies and full proof remain
owner-based. An explicit family selection retains the complete family package
without assigning separate versions to its parts. Package IDs and versions
remain immutable; Pages shows individual releases on the matching target.

```mermaid
flowchart TD
    A["Owner request on MAIN"] --> B["Exact MAIN and selected generated revision"]
    B --> C["Validate model package and evidence"]
    C --> D["Read-only candidate ZIP"]
    C --> E{"Confirmed stable publication?"}
    E -- Yes --> F["Append immutable version to release branch"]
    F --> G["Validate and distribute original package ZIP"]
    H["Owner distribution retry"] --> G
    G --> I["Request current MAIN Pages renderer"]
```

The workflows authorize the owner, declare read/write permissions and connect the jobs. The [release workflow adapter](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/release_workflow.py) binds the checkout and selected source/build identities and emits Actions outputs. The existing release modules own package validation, immutable Git publication and verified ZIP distribution. A release retry cannot overwrite different package bytes. No release operation builds CAD. The read-only preview has no write permission; stable publication and distribution require explicit confirmation. See the [CI manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/architecture/ci.md#prepare-a-model-release) for operator commands and the corresponding tests under modules/ci/tests.

## 4. Selection decisions and verification profiles

```mermaid
flowchart TD
    A["Changed paths"] --> B{"Root ci.yml changed?"}
    B -- Yes --> F["All active owners and modules"]
    B -- No --> C{"Watched module with impact: full?"}
    C -- Yes --> F
    C -- No --> D{"Watched module with impact: models?"}
    D -- Yes --> G["Matching modules and all active owners"]
    D -- No --> E["Select matching modules and owners"]
    E --> H["Propagate source impacts to consumers"]
    G --> H
    H --> I["Apply verification profile"]
    F --> I
```

This diagram covers changed-path selection after resolving the relevant baseline. Qualification first handles the pure-pin exception. Explicit PR requests and MAIN have their own rules.

| Rule | Current behavior and reason |
| --- | --- |
| Root ci.yml | Full selection: global configuration can affect every model. Pure-pin independent qualification has a regression shortcut. |
| [CI module](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/ci.yml), impact: full | All modules and active owners; conservative because selection, tests and proof are shared. The read-only TEST renderer is a CI job and uses the Pages module. Pages owns the TEST lifecycle notifier and its tests; the older rolling CAD staging module is retired. The CI module still selects all active owners on permanent DEV when changed. |
| [Build module](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/ci.yml), impact: models | Matching modules and all active owners; shared execution or verification can affect every model. |
| Other module, self | Matching module tests; explicit extra watches allowed. |
| Model source/config | Matching active owner plus downstream consumers; geometry can change indirectly. |
| Owner-local model.yml and page.md | Presentation only, unless a model explicitly declares a dependency on that file. Pages owns the presentation checks. |
| Owner-local verify/ and recognized sidecars | Owner only; verification inputs are not geometry imports. Unknown owner files and explicit external watches stay conservative. |
| Root docs and stale build.yml only | No automatic DEV CAD selection. Site changes select Pages tests. |

Implementation: [changed_selection and expand_model_dependents](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/selection.py); tests: [impact, discovery and dependency selection](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_selection.py).

| Profile | Where used | Coverage |
| --- | --- | --- |
| baseline | Ordinary DEV and eligible reuse paths | Nominal geometry and parameter baseline, not full proof. |
| focused | Explicit work-branch request | Model-owned Python checks in selected scope. |
| regression | Named groups and eligible unchanged impacted consumers | Nominal checks and named cases; full fallback without a group. |
| full | New/changed models, activation, independent qualification and stable fallback | All declared checks including independent references and required saved-state behavior. |

Explicit focused/regression/full temporary DEV selections are exact; select additional consumers deliberately. Baseline selections and explicit TEST review output expand dependencies automatically. Model-local verification.model and verification.regression define the test sets. The actual build plan records each variant's profile.

## 5. CAD pipeline and evidence reuse

The same [pipeline](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/build/src/cad_model_build/pipeline.py) is used locally and in CI. Resolve the inventory and variants, prepare the pinned CBPF wheel and configured container image concurrently, start SolidCraft, schedule the CAD batch across configured workers, verify and export each variant, and finalize the plan and completion report. Failed checks cannot produce successful completion. Independent qualification omits only redundant publication previews. Model-specific verification belongs to the model, not repeated API mechanism testing.

```mermaid
flowchart TD
    A["Exact DEV promotion source"] --> B{"Complete independent full bundle valid?"}
    B -- Yes --> C["Reuse design proof + all module tests + baseline CAD"]
    B -- No --> D["Full CAD + all module tests"]
    C --> E["Successful promotion receipt"]
    D --> E
    E --> F{"MAIN merged tree, pins and inventory match?"}
    F -- Yes --> G["Baseline MAIN build and publication"]
    F -- No --> H["Full MAIN verification and publication"]
```

Reuse validates the actual source and tree, pins, active owners and variants, independent result files and completed plan digest. Exact independent evidence has priority. An earlier DEV ancestor can supply full evidence only when Git proves that changes are confined to regular numbered change reports, their Markdown index, the ignored root work request or isolated modifications of existing Pages Python sources/tests, site content Markdown and the CI manual/live plan. For the latter, require a clean exact target tree, the established import layout and the normal dependency selection to report no affected CAD owners and only Pages (or documentation). Unknown paths, new/deleted Pages files, workflow/configuration and file mode changes remain ineligible. The original source, plan and results remain unchanged; the promotion receipt identifies the new source separately. Both promotion and stable publication recheck this relationship. Required model-test groups and saved-motion evidence must be complete. An independent run can use a smaller module-test subset if it fully covers every active model; promotion runs all module tests itself. Ordinary successful build, PR evidence, partial regression and missing or expired archives do not replace independent full proof. The actual profile and origin are retained. Code: [promotion implementation](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/src/cad_model_ci/promotion.py); tests: [bundle tests](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/modules/ci/tests/test_promotion_bundle.py).

## 6. Publication data boundaries

```mermaid
flowchart LR
    A["Accepted source SHA"] --> B["CAD plan + artifacts"]
    B --> C["build/main and build/dev"]
    C --> D["Exact generated revision"]
    E["Matching branch renderer"] --> F["Static scope package"]
    D --> F
    F --> P["Trusted MAIN publisher"]
    P --> G["Verified gh-pages scope"]
```

Generated scopes contain complete public output, not a second registry. Incremental DEV retains unchanged active rows with their actual earlier build source. Qualification-only cases never appear as public rows. Pages uses exact plan source and generated revision with the matching branch's own renderer. Only the trusted MAIN publisher writes static scope files. The superseded whole-site writer is retired. The permanent renderer and trusted writer reject dirty source inputs at their respective exact revisions. A website-only change can render existing CAD output without SolidCraft. A proven internal-report-only DEV push or exact merge-policy bot dispatch retains the deployed scope only when the published renderer, unchanged build revision and successful deployment establish current output and no release branch exists. Missing proof or a manual dispatch retains the normal render route. An isolated TEST description edit may reuse the original successful CAD artifact from the same review. The current review page must retain the actual earlier CAD source and run; uncertain evidence falls back to the requested build. The [CI manual](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/dhf/architecture/ci.md) explains commands, publication constraints and report interpretation.

## 7. Performance and verification rationale

Start with the actual selection and verification profile, then inspect the CI job summary, build plan, verification report and performance reports. Compare identical source, toolchain, cases, profile and runner conditions. CAD batch time includes generation, verification and exports; pipeline time also includes runtime preparation. Complete CI includes setup, tests, evidence and any publication work. Parallel job and worker times overlap.

Conservative impact selection protects shared verification requirements. Narrow it only when tests establish equivalent coverage and fail-closed behavior. Do not remove independent checks to reach a timing target. Historical performance evidence belongs in [DHF delivery reviews](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/dev/docs/dhf/history/reviews) and the [open performance issue](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10).
