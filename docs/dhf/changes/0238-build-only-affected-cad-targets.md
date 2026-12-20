# Change 0238 — Select individual CAD targets

| | |
| --- | --- |
| Status | Implementation in progress; draft PR #638 |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Let the developer select the targets. Do not introduce target dependency declarations. |
| Issue | [#10 — CI performance](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Example | [MFT PR #637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/637) |
| DEV base | `dfd817046b4b63489b244a64320944d56295e304` |

## 1. Problem

CI builds every variant of a selected model owner. The MFT worktop and fit gauge change therefore built 25 targets, although only six were selected by the engineering impact assessment. The [successful run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50617331506) took 129.11 s in the build pipeline.

The developer already knows which models have changed and which assemblies use them. Let the developer specify those targets directly in the existing work request. CI executes that request; it does not need to discover the same design dependencies again.

## 2. Change 1 — build.yml

Before:

```yaml
modules: []
models: [simple-mft, simple-mft-assembly, mft-fixing-gauge]
tasks: [build]
verification: full
output: {scope: test}
```

After, for integration of the MFT change (branch and schema unchanged):

```yaml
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

During design, the developer first requests only `simple-mft` by editing the existing branch-local `build.yml`:

```yaml
modules: []
models: []
targets: [simple-mft]
tasks: [build]
verification: full
output: {scope: test}
```

Keep the existing `schema` and `branch` fields. If this build or verification fails, correct the source and repeat the focused request. After it passes, the developer edits the same `build.yml` to include the remaining affected targets. Before requesting /merge, the developer reviews the changes and includes all affected targets in the final request. The final exact-head checks must cover the complete reviewed list; an earlier focused success alone is not sufficient. CI does not advance the selection or edit `build.yml` itself. The selected list is part of the reviewed PR. CI does not infer a complete target dependency graph.

R1. Add optional `targets`, containing existing variant IDs. Require `models: []` when `targets` is present. Reject an empty, duplicate or unknown target selection and a selection without the build task. Existing owner requests and `models: all` retain their meaning. Keep existing generated-artifact execution dependencies; if their required variants cannot be narrowed, include those inputs as before.

**No changes to model-local ci.yml, ModelVariant, model ownership, or dependency declarations.**

## 3. Change 2 — Pass the target list to the existing build plan

```mermaid
flowchart LR
    A["build.yml"] --> B["CI: validate target IDs"]
    B --> C["Find their existing owners"]
    C --> D["Build: create rows for selected targets"]
    D --> E["Existing workers and verification"]
    E --> F["Existing publication"]
```

Add one optional field to `BuildSelection` in CI `config.py`:

```python
targets: tuple[str, ...] | None = None
```

The existing model inventory already contains every unique variant ID and its owner. No new inventory is required. `model_selection` resolves the owners needed for a target request without expanding all their geometry variants.

Add the same optional keyword argument to Build `pipeline.execute` and `plan.resolve_plan`:

```python
selected_targets: tuple[str, ...] | None = None
```

Change the existing loop in `resolve_plan`:

```python
for model in selected:
    for variant in sorted(model.variants, key=lambda item: item.id):
        if selected_targets is not None and variant.id not in selected_targets:
            continue
        # Existing plan-row construction remains unchanged.
```

| File / function | Concrete change |
| --- | --- |
| CI `config.py: load_build` | Read and validate `targets`. |
| CI `selection.py: model_selection` | Resolve requested target IDs to owners; preserve the exact target list, including required generated inputs. |
| CI `runner.py: execute` | Pass `selected_targets=selection.targets` to Build. |
| Build `pipeline.py: execute` | Forward `selected_targets` to the plan builder. |
| Build `plan.py: resolve_plan` | Validate the IDs and filter the existing variant loop. |
| CI `workflow.py: _require_review_request` | Use the same target list to validate the TEST output. |
| CI `review_reuse.py: reuse_review` | Require matching target IDs as well as the existing reuse checks. |
| CI `promotion.py` | Reject a partial target plan as complete catalog evidence, even if it includes every owner ID. |

R2. The executed plan must contain exactly the requested target IDs and required generated inputs. Keep the existing verification profiles and worker scheduling. Log the resulting target IDs. No additional Ready workflow or automatic import parser.

## 4. Change 3 — Carry the reviewed selection into permanent DEV

The merge command already checks the PR CI result. It does not need a new verification workflow.

After merge, ordinary DEV and independent DEV currently select owners from their respective last successful revisions. To avoid expanding the same reviewed work request back to 25 targets, allow these existing selectors to use the accepted target list in the following case:

```mermaid
flowchart TD
    A["Exact DEV merge revision"] --> B{"One accepted PR with explicit targets?"}
    B -- No --> F["Existing owner impact selection"]
    B -- Yes --> C{"Only this merge since successful baseline?"}
    C -- No --> F
    C -- Yes --> D{"Exact PR tree and model-only scope verified?"}
    D -- No --> F
    D -- Yes --> E["Use reviewed target list"]
    E --> G["Existing DEV verification and publication"]
    F --> G
```

R3. In CI `__main__.py:_selection` and `qualification_selection`, reuse the merged PR's explicit list only when:

- The existing history functions prove that the respective successful baseline is the merge's parent.
- GitHub identifies one merged same-repository PR targeting DEV with that exact merge SHA. The accepted PR head tree matches the merged tree.
- The work request belongs to that PR head branch, its exact-head CI succeeded, and the maintainer accepted the PR.
- The existing changed-path selection identifies only model work. The selected target owners cover the existing affected-owner set. There are no toolchain or shared software changes.

Use the existing Git and GitHub history helpers to resolve this identity. If any condition fails, use the existing automatic selection. Never apply a stale work request to later merges.

The reviewed target list is an engineering decision, not an automatically proven dependency closure. Keep the existing independent DEV verification; run the selected targets with the existing required profiles. Do not treat PR evidence as independent DEV evidence. MAIN and EXP rules remain unchanged.

## 5. Change 4 — Publication

R4. In TEST, the existing renderer must show only the requested public target rows, retaining the physical-owner page and filtering its variant groups. The complete-owner rule remains for ordinary model selections. Keep Build `publish.py:_merge_plan` and `_update_scope`. They already merge and copy individual target IDs. Update only the rebuilt targets and retain unchanged files and their original source IDs. If a necessary unchanged output is missing, reject the partial publication or build the missing target. Keep the complete active inventory and current promotion requirements.

## 6. R5 — CI evidence in the engineering review (reporting only)

The author must document every CI run and rerun in the step or PR delivery review, with the reason for the run, exact revision and configuration, requested and executed targets, verification, actual durations, result and reason for any retry or configuration change. Include failed, cancelled, superseded and software-only runs. The review must reproduce each distinct `build.yml` and link to the exact `ci.yml` and relevant model-local configuration.

Use the existing CI logs, Git revisions and artifacts as evidence. Record unavailable evidence explicitly. The review is the retained engineering record. No change to CI evidence retention, no new archive, no new workflow and no change to MAIN publication is required. Follow the [existing delivery review standard](../../../.agents/skills/change-report-authoring/SKILL.md#7-final-engineering-review).

## 7. Acceptance tests

| Test | Expected result |
| --- | --- |
| T1 (R1) | Select one target in an owner with 22 variants. The plan contains one target, not 22. Invalid IDs and conflicting selectors fail. Existing owner/all requests work unchanged. |
| T2 (R2) | The first MFT design request builds only `simple-mft`. After success, the developer updates `build.yml`; the reviewed integration request builds the six named targets above, with full checks. No extra rail or fence targets are built. |
| T3 (R2) | TEST output contains the requested targets and necessary generated inputs. Reject a missing or unexpected row. A partial plan cannot create a complete promotion receipt. |
| T4 (R3) | An accepted model-only squash merge with an exact matching successful parent uses the same target list on DEV. A stale base, intervening merge, unknown PR, failed check or shared software change uses the existing conservative selection. |
| T5 (R4) | The 19 unselected MFT assembly outputs remain byte-identical with their original build provenance. Missing required output cannot pass publication. |
| T6 (R1–R5) | Existing CI, Build, promotion and publication tests pass. Root toolchain changes still select the complete catalog. MAIN and EXP behaviour is unchanged. |
| T7 | Run the MFT use case and record actual executed targets and timings. Expect one initial design target and six integration targets, provided the reviewed scope and permanent baseline conditions hold. |
| T8 (R5) | Review the delivery report against every actual CI run and attempt. Check that the one-target and six-target configurations are distinct, and that failures, retries, actual target results, timings and DEV selection reasons are explained. No new runtime or archive test is required for reporting. |

Before T2, review the actual PR #637 source and verification changes to confirm the six-target list. This is a review of one change, not a new configuration requirement for every model.

## 8. Implementation and rollback

1. Implement Changes 1 and 2, then test explicit target selection.
2. Implement Change 3 using the existing accepted-source and history checks.
3. Collect the existing CI evidence for the delivery review (R5).
4. Test the existing incremental publisher. Run the MFT example first with only `simple-mft`; after success, update the branch-local `build.yml` to the reviewed six-target request and verify it.
5. Update the CI manual and integrate through /merge.

If the exact accepted scope cannot be proved, retain existing owner selection. Revert the bounded code change if selection or publication fails. No new service, dependency graph, model registry, verification profile, or model configuration fields.

## 9. Delivery status

Draft [PR #638](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/638) contains the implementation. Candidate results and run-by-run evidence are recorded in the PR and will be consolidated in the existing delivery review after permanent checks. The reporting clarification removes the previously proposed archival code and MAIN publication changes. No DEV or MAIN merge has been performed.
