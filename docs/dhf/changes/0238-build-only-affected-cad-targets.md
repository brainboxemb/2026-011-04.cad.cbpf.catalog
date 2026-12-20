# Change 0238 — Select individual CAD targets in CI

| | |
| --- | --- |
| Status | Proposed; no code changes yet |
| Date / author | 2026-12-20 / ChatGPT at maintainer request |
| Decision | Change CAD selection from whole model families to individual build targets. |
| Issue | [#10 — CI performance](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Example | [MFT PR #637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/637) |
| DEV base | `dfd817046b4b63489b244a64320944d56295e304` |

## 1. Problem and required result

The MFT worktop and new fit gauge changed. CI built 25 targets, including 19 unchanged rail and fence targets. The successful [run 50617331506](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50617331506) took 129.11 s in the build pipeline. The cause is the selection of an entire model family, not the CAD worker scheduler.

Keep the existing model families, verification profiles, build pipeline and publication. Change which targets enter the pipeline.

| Use case | Before | After |
| --- | --- | --- |
| Develop worktop and gauge | 25 CAD targets | 3 explicitly requested targets on a draft PR |
| Integrate the same change | All 25 | 6 affected targets, subject to the input checks below |
| Publish DEV | Replace the selected families' output | Replace only rebuilt targets; retain unchanged files |
| Change the CAD toolchain | All active targets | Unchanged |

## 2. Change A — Work request (build.yml)

**Before**

```yaml
modules: []
models: [simple-mft, simple-mft-assembly, mft-fixing-gauge]
tasks: [build]
verification: full
output: {scope: test}
```

**After — draft design request**

```yaml
schema: 1
branch: feature/mft-underside-m8-fixings
modules: []
models: []
targets: [simple-mft, mft-fixing-gauge, mft-fixing-gauge-right]
tasks: [build]
verification: full
output: {scope: test}
```

R1. Add optional `targets`, a list of existing variant IDs. Require `models: []` when it is present in a work request. Reject unknown or duplicate IDs and target requests without a build task. Existing owner requests, including `models: all`, retain their meaning. EXP and MAIN do not accept partial target requests.

R2. A draft DEV PR executes the requested targets and necessary generated inputs. A ready DEV PR must also execute the affected targets determined from its exact base-to-head changes. It may not omit affected targets by listing fewer IDs. Keep the requested verification profile for development; require full checks for the affected targets of a target-mode ready PR. No new verification profile.

## 3. Change B — Model configuration (model-local ci.yml)

Today `dependencies` and `watch` apply to the entire owner. Add optional fields to each existing variant: `dependencies` (subset of the owner's dependency IDs) and `watch` (additional repository-relative input paths or globs).

**Before — excerpts from simple_mft_assembly/ci.yml**

```yaml
dependencies: [simple-mft, guide-rail, mounting-rail-m8, flex-bench-dog]
variants:
  - id: mft-worktop-805
    source: cbpf/parts/worktop.py
  - id: mft-rail-corner-bracket
    source: cbpf/parts/rail_corner_bracket.py
```

**After — proposed fields; existing camera and artifact settings stay**

```yaml
dependencies: [simple-mft, guide-rail, mounting-rail-m8, flex-bench-dog]
variants:
  - id: mft-worktop-805
    source: cbpf/parts/worktop.py
    dependencies: [simple-mft]
    watch:
      - models/assemblies/simple_mft_assembly/cbpf/mft_materials.py
  - id: mft-rail-corner-bracket
    source: cbpf/parts/rail_corner_bracket.py
    dependencies: []
    watch:
      - models/assemblies/simple_mft_assembly/cbpf/mft_rail_corner_bracket.py
      - models/assemblies/simple_mft_assembly/verify/parts/rail_corner_bracket/**
```

These are excerpts illustrating the interface, not the final dependency inventory. Confirm each variant's complete imports, shared verification helpers and data before narrowing it.

R3. Add to `ModelVariant`:

```python
dependencies: tuple[str, ...] | None = None
watch: tuple[str, ...] | None = None
```

The existing Build configuration parser reads these fields once. An omitted field inherits the conservative owner rule. An explicit empty list means no additional input of that kind. A target always watches its entrypoint and the matching `.expected.yml` and `.verify.py` files. Shared source files, reference files and imported verification helpers must be declared in its watch list. Existing owner dependencies remain the release and execution dependency contract.

R4. Only narrow an owner when its variant input declarations have been reviewed as complete. For an undeclared file within an affected owner's input scope, include the whole owner. Use the existing owner-wide rule for changes to common settings, unknown configuration, activation or unreviewed inputs. For changes limited to one variant's configuration, compare the old and new parsed variant fields and select only that variant. Do not compare YAML line numbers. No new Python import parser.

## 4. Change C — Selection and execution

### Data passed between modules

```mermaid
classDiagram
    class ModelConfig {
        id
        variants
        dependencies
        watch
    }
    class ModelVariant {
        id
        source
        dependencies : optional tuple
        watch : optional tuple
    }
    class BuildSelection {
        models
        targets : optional tuple
        verification
        full_models
        full_targets : tuple
    }
    ModelConfig "1" *-- "1..*" ModelVariant
    BuildSelection ..> ModelVariant : selects by id
```

R5. Add `targets: tuple[str, ...] | None = None` and `full_targets: tuple[str, ...] = ()` to `BuildSelection`. Internally, `models` remains the selected owner IDs; `targets` narrows their variant rows. `None` means all variants of those owners. For mixed regression, `full_targets` identifies directly changed targets; existing `full_models` continues to work for whole-owner selections.

### Selection algorithm

```mermaid
flowchart TD
    A["Read exact changed paths and work request"] --> B{"Global or unknown impact?"}
    B -- Yes --> C["Existing conservative selection"]
    B -- No --> D["Find affected owners using existing rules"]
    D --> E{"Owner has complete target declarations?"}
    E -- No --> F["All variants of affected owner"]
    E -- Yes --> G["Match target inputs and dependency changes"]
    G --> H["Add required generated input targets"]
    F --> H
    C --> H
    H --> I["Select required verification profile"]
    I --> J["Build only selected target rows"]
    J --> K["Report completed checks"]
```

R6. Modify the existing selector, not add another selector. For each affected owner, match changed regular paths against target inputs; expand source impacts using variant dependency declarations. A verification-only change does not propagate as a geometry change. A dependency whose generated output is required must also be present in the execution plan. Where the required generated input cannot be narrowed, include its whole owner. Log selected IDs and the reason for each selection. Apply the same target impact rules to ordinary DEV and independent DEV verification.

### Exact software changes

Paths below are relative to the named Python package under `modules/`.

| File / function | Required code change |
| --- | --- |
| CI `config.py: load_build` | Parse `targets`; enforce R1. |
| Build `config.py: _variant_list, read_models` | Parse and validate R3 fields. Keep one owner and variant inventory. |
| CI `selection.py: changed_selection, model_selection` | Implement R4–R6; preserve owner fallback. Compare old/new parsed configurations when narrowing a configuration edit. |
| CI `__main__.py: _selection, qualification_selection, main` | Pass the exact comparison revisions to the selector; resolve target requests to owners. Use existing `history.exact_pr_changes` for ready PRs. Print actual target IDs and full overrides. |
| CI `runner.py: execute` | Pass `selected_targets=selection.targets` and `full_targets=selection.full_targets` to Build. |
| Build `pipeline.py: execute` | Forward these two arguments to `resolve_plan`. |
| Build `plan.py: resolve_plan` | Validate selected target IDs and emit rows only for them. Assign the full profile using existing owner overrides or the new target overrides. Retain the existing owner ordering and row fields. |
| CI `workflow.py: _require_review_request` | Pass the identical target selection to `resolve_plan` when checking the TEST artifact. Reject any missing or unexpected target row. |
| CI `review_reuse.py: reuse_review` | Check exact selected target IDs as well as owners before reusing a previous TEST artifact. Keep existing presentation-only reuse conditions. |
| CI `promotion.py: retain_dev_qualification, retain_full_dev_candidate, write_receipt` | Do not treat all selected owner IDs as proof of all targets. Require complete expected target coverage before retaining a full-catalog receipt. Keep the existing bundle checks. |
| `.github/workflows/ci.yml` | Add `ready_for_review` to PR events, alongside opened, synchronize and reopened. Ensure the ready check supersedes the draft check. |
| Merge policy `__main__.py` | Refuse a draft PR and require the successful ready check for target-mode requests. Verify the current head and base coverage before accepting; reject stale coverage. |

**Build plan — essential change:**

```python
# Current
for model in selected:
    for variant in sorted(model.variants, key=lambda item: item.id):
        # Create plan row for every variant.

# Proposed
for model in selected:
    for variant in sorted(model.variants, key=lambda item: item.id):
        if selected_targets is not None and variant.id not in selected_targets:
            continue
        # Create the same plan row for this target.
```

The two new optional keyword arguments of `pipeline.execute` and `resolve_plan` are `selected_targets: tuple[str, ...] | None = None` and `full_targets: tuple[str, ...] = ()`. The current calls remain valid. Generated-input expansion happens before the plan is created.

## 5. Change D — Keep existing publication

R7. The existing `publish.py:_merge_plan` already merges rows by target ID, and `_update_scope` copies only the candidate targets. Reuse these functions without redesign. Ensure the expected active inventory is still complete; keep the original source revision and toolchain of unchanged rows. If a necessary unchanged DEV output is missing, include that target in the build or reject the publication. Never relabel older evidence as newly executed.

```mermaid
flowchart LR
    A["Previous DEV: complete output"] --> C["Existing incremental publisher"]
    B["Current build: affected target rows only"] --> C
    C --> D["Complete DEV: replaced affected rows, unchanged siblings retained"]
```

R8. Preserve independent DEV verification and complete MAIN promotion checks. This change avoids rebuilding unaffected siblings; it does not introduce new cross-run acceptance receipts or transfer a PR's full evidence into an independent DEV run. Ordinary DEV retains its baseline profile. Independent DEV retains full checks for directly changed targets and regression for eligible unchanged affected consumers. Keep current TEST authorization, EXP isolation, parked-owner behaviour and retirement. Cross-run reuse of affected-target verification is outside this first fix.

## 6. Acceptance tests

For the actual [MFT change](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/637/files), the proposed affected set is:

| Target ID | Draft request | Ready impact |
| --- | --- | --- |
| simple-mft | Build | Full |
| mft-fixing-gauge | Build | Full |
| mft-fixing-gauge-right | Build | Full |
| mft-worktop-805 | — | Full |
| mft-work-surface-assembly | — | Full |
| simple-mft-assembly | — | Full |
| Other 19 assembly targets | — | — |

The three assembly consumers follow from the worktop source imports and their changed verification contracts. The assembly's changed `ci.yml` adds a snapshot only to `mft-worktop-805`. Confirm the remaining 19 input closures before accepting this table. It assumes their previous results are present and valid.

| Test | Expected result |
| --- | --- |
| T1 — parser and plan (R1, R3, R5) | Request one target in a multi-target owner: exactly one row. Unknown or duplicate ID rejected. Legacy owner/all requests unchanged. |
| T2 — draft and ready PR (R2) | MFT draft plan contains the three requested IDs. Ready event produces the six affected IDs with full checks. Missing impact coverage or stale base cannot merge. |
| T3 — source and verify changes (R4, R6) | Worktop change selects its three assembly consumers and the standalone part. A rail-only helper change selects its actual users. A target-local verify change does not trigger geometry consumers. Unknown input selects the conservative owner set. |
| T4 — configuration change (R4) | Change only one variant's snapshot: select that variant. Change a common owner setting: select the whole owner. Change root toolchain: retain complete catalog coverage. |
| T5 — execution and TEST (R5–R7) | Plan, executed target IDs and uploaded TEST plan match. Reject a missing/extra row or missing generated input. Existing failure and fallback cases remain green. |
| T6 — DEV merge (R7, R8) | Incremental output retains all 19 unchanged targets byte-for-byte, with their original source IDs. Missing unchanged output cannot pass. Ordinary and independent DEV select the required affected targets with their existing profiles. |
| T7 — full proof (R8) | A partial target set covering every owner still cannot create a complete promotion receipt. Existing MAIN, EXP and release tests pass. |
| T8 — actual CI (R2, R6–R8) | Replay the MFT candidate; inspect actual execution, not just selected IDs. Three draft and six ready targets if the stated inputs hold. Record CAD batch, pipeline, CI job and publication durations separately. No unrelated CAD or general module tests in the model-only PR. |

Add tests to the existing CI selection/configuration/workflow suites, Build plan/configuration/publication suites and merge-policy suite. No second CI test harness. The infrastructure change itself must run its required software tests and existing permanent gates; the current full-impact rules may select all catalog models for that delivery.

## 7. Implementation order and rollback

1. Confirm all MFT variant inputs and the expected target list. Approve this request.
2. Implement A and B; test parsing, compatibility and dependency refusal.
3. Implement C; prove exact execution and ready-PR coverage.
4. Verify D using the existing incremental publisher; run the MFT acceptance tests.
5. Update the existing architecture and CI manual, then integrate through /merge.

If a target is wrongly excluded, the plan loses output, or a partial result authorizes promotion, reject the candidate. Revert the bounded code change to restore owner-based selection. Do not change CAD geometry, tolerances, runtime, scheduler, website architecture or release policy.

**Open:** final review of the 22 assembly target input declarations and the exact implementation of the ready-check coverage record. The example YAML, interfaces and tests above specify the proposed changes; no production implementation or new measurements are claimed.
