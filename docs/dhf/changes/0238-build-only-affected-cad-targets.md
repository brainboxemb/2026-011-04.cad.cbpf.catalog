# Change 0238 — Build only affected CAD targets

| Field | Value |
| --- | --- |
| Status | Proposed — review before implementation |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Correct unnecessary CAD execution during model development and integration. Do not start a general CI redesign. |
| Controlling issue | [#10 — CI and CAD build cost](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Triggering example | [#637 — MFT fixing holes and fit gauge](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/637), [CI run 50617331506](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50617331506) |
| DEV base | `dfd817046b4b63489b244a64320944d56295e304` |
| Dependencies | Existing model inventory, build selection, verification profiles, build plan, generated files and promotion proof. Change 0237 is a separate model change. |

## 1. Summary and objective

When an engineer changes one CAD part, CI must build that part and the targets that actually depend on the change. Today CI selects a model owner and builds every target under that owner, even if most are unrelated. This change will correct the selection and reuse of CAD results within the existing CI architecture. It must not remove necessary verification or repeat a completed check solely because a change is merged.

The objective is to reduce unnecessary execution, not to make the CAD kernel faster.

## 2. Problem

The MFT worktop is being corrected to include four underside M8 fixing holes and 30 mm corner cuts. A separate two-handed fit gauge is being added. The other rail parts and fence parts are not being redesigned.

The work request for PR #637 selected three model owners and explicitly requested full verification. CI expanded those owners into 25 CAD targets. Run 50617331506 passed all 25; its reported total build pipeline time was 129.11 seconds. The earlier run 50615098544 spent 114.55 seconds on CAD build and verification and 129.03 seconds on the build pipeline. These are historical observations, not a before/after comparison of this proposed change.

| Requested owner | Targets executed |
| --- | ---: |
| `simple-mft` | 1 |
| `simple-mft-assembly` | 22 |
| `mft-fixing-gauge` | 2 |
| Total | 25 |

The request was unnecessarily broad, but a narrower owner list alone cannot solve the problem. The assembly contains both affected worktop targets and independent rail, fence and support targets.

## 3. Current behaviour and intended behaviour

A **model owner** is a model directory with a local `ci.yml`. It owns one or more **CAD targets**. A target is one named build result, such as a worktop, bracket or complete assembly. A **verification profile** defines which checks run for a selected target. A **reused result** is a previously generated file and its verification evidence, whose inputs still match the required target.

| Current behaviour | Intended behaviour |
| --- | --- |
| The work request selects owner IDs. | The work request may select individual target IDs within the existing inventory. |
| A selected owner expands to every variant in the build plan. | CI builds only the required targets. The owner remains responsible for its targets. |
| A change to a dependency can select every target under the consuming owner. | CI follows the actual target dependencies. Unaffected siblings do not run. |
| Every selected target can receive the same full verification profile. | Determine the required profile separately from the target selection. Keep the existing profile definitions. |
| A merge may repeat work that already has valid evidence. | Reuse valid evidence and generated files when they satisfy the current requirements. Execute missing or invalid work. |
| A broad selection is hard to explain. | Report why every target runs, is reused or is excluded. |

### 3.1 Where the current implementation selects too much

```mermaid
flowchart TD
    A["Work request: three model owners"] --> B["CI selects owners and expands owner dependencies"]
    B --> C["Build plan expands every variant of each owner"]
    C --> D["25 CAD targets"]
    D --> E["Full verification of all 25"]
```

The current `BuildSelection.models` field contains owner IDs. The CI module's `model_selection` function expands owner dependencies. The Build module's `resolve_plan` function then loops over every variant of each selected owner. These three steps explain the observed selection; the parallel worker scheduler does not decide which targets are needed.

### 3.2 Required selection flow

```mermaid
flowchart TD
    A["Changed files and requested work"] --> B["Determine target inputs and affected targets"]
    B --> C{"Are the input relationships known?"}
    C -- No --> D["Include uncertain targets conservatively"]
    C -- Yes --> E["Include affected targets and their consumers"]
    D --> F["Determine required verification for each target"]
    E --> F
    F --> G{"Valid result and required evidence already exist?"}
    G -- Yes --> H["Reuse result with original evidence"]
    G -- No --> I["Build or verify the target"]
    H --> J["Report selection and verify required coverage"]
    I --> J
    J --> K{"All required checks passed?"}
    K -- No --> L["Report failure; do not accept the change"]
    K -- Yes --> M["Complete CI; start separate publication if requested"]
```

An explicit development request can select a smaller set for design feedback. It cannot override the required impact coverage for integration. Unknown dependencies must cause additional checks, not silent omissions.

## 4. Use cases

| ID | Situation | Required execution |
| --- | --- | --- |
| UC1 | Create a new standalone part | Build and verify the new target. Do not build unrelated owners. |
| UC2 | Change one part in an owner with several targets | Build the changed target and its affected consumers. Keep valid results for unaffected siblings. |
| UC3 | Change shared part code used in an assembly | Build the part and the assembly targets that import or otherwise consume the changed code or data. |
| UC4 | Change only one target's verification contract | Repeat the affected checks. Reuse generated geometry only if the existing checks can safely use it. Otherwise build that target again. |
| UC5 | Change shared geometry, toolchain or an unknown input | Include all targets that may be affected. Keep the existing full-catalog requirement for toolchain changes. |
| UC6 | Open or update a development PR | Run the requested design checks. Before integration, prove that all required affected targets have adequate evidence. |
| UC7 | Merge into DEV | Accept the checked revision. Reuse evidence that is valid for the integrated inputs and required profile; run only missing work. Keep ordinary DEV and independent verification as separate decisions. |
| UC8 | Promote DEV to MAIN | Preserve the complete promotion requirement. Reuse previously accepted evidence only where the existing promotion rules permit it. Do not substitute a partial development result for a full result. |
| UC9 | Publish a TEST preview or update permanent output | Publish the requested or complete required inventory as appropriate. Reuse unchanged target files without replacing their provenance. Do not rebuild other targets solely for website generation. |

### 4.1 Concrete MFT acceptance case

For the specific worktop and fit-gauge change, the expected source impact is:

```mermaid
flowchart LR
    W["Worktop geometry and checks"] --> A["simple-mft"]
    W --> B["mft-worktop-805"]
    W --> C["mft-work-surface-assembly"]
    C --> D["simple-mft-assembly"]
    G["New gauge geometry and checks"] --> E["mft-fixing-gauge"]
    G --> F["mft-fixing-gauge-right"]
```

| Target | Design feedback request | Integration coverage |
| --- | --- | --- |
| `simple-mft` | Yes | Yes |
| `mft-fixing-gauge` | Yes | Yes |
| `mft-fixing-gauge-right` | Yes | Yes |
| `mft-worktop-805` | On request | Yes |
| `mft-work-surface-assembly` | On request | Yes |
| `simple-mft-assembly` | On request | Yes |
| Other 19 MFT assembly targets | No | Reuse if unchanged and evidence is valid |
| Unrelated catalog models and general software modules | No | No work for this model-only change, unless another declared input requires it |

The expected outcome is three targets for a focused design request and at most six newly executed targets for integration, given valid existing results for the other 19 and no additional input changes. The six target IDs are the proposed acceptance oracle. The source of the worktop, work-surface assembly, complete assembly and independent support frame was inspected at DEV. Before implementation, check every remaining target's source, verification helpers, shared configuration and execution inputs against the exact PR #637 delta. Record that inventory in the test fixture. Do not hard-code MFT names in the selector or accept a six-target count by ignoring a real dependency.

## 5. Requirements

| ID | Requirement |
| --- | --- |
| R01 | CI must select CAD targets by their unique existing variant IDs, without duplicating the owner inventory. |
| R02 | A source or configuration change must select every target whose effective geometry, export or verification inputs change. |
| R03 | CI must include transitive consumers of a changed target or shared input, and exclude unrelated siblings when their inputs are known. |
| R04 | An explicit target request must reject unknown IDs and duplicates. It must not silently bypass integration coverage. Existing owner requests and `all` must continue to work. |
| R05 | If an input relationship cannot be proved, CI must include the uncertain targets. Root toolchain changes must retain complete catalog coverage. |
| R06 | CI must determine the verification profile independently of the selected target set. It must retain the existing baseline, focused, regression and full definitions and integration requirements. |
| R07 | CI may reuse a target result only after proving matching effective inputs, toolchain, required verification profile and artifact integrity. A failed, missing or insufficient result must not satisfy acceptance. |
| R08 | Reuse must retain the actual source revision, result and file identity. CI must never claim that a reused target was rebuilt or reverified at the current revision. |
| R09 | A PR and its permanent DEV successor must cover the required target set without repeating valid work simply because a squash merge changed the commit ID. Independent DEV checks must still have their required independent evidence. |
| R10 | MAIN promotion, EXP isolation, parked owners, explicit full requests, qualification-only targets and existing merge checks must retain their current guarantees. |
| R11 | Partial CAD execution must not delete unchanged targets or overwrite another publication scope. Retired targets must still be removed deliberately. TEST previews must follow existing failed-preview and fallback rules. |
| R12 | CI must log each selected, reused and excluded target, its reason, required verification profile and evidence where applicable. |
| R13 | The MFT example in section 4.1 must not execute the 19 unchanged assembly targets when the stated evidence and input conditions hold. |

## 6. Proposed implementation within the existing architecture

Keep the existing owner discovery, central CI selector, Build module, build plan, workers and publishers. Do not introduce a new service, a parallel selection framework or a second model registry.

| Existing component | Proposed change |
| --- | --- |
| Model-local `ci.yml` and Build configuration | Allow target-specific input and dependency declarations on the existing variant records. Keep owner-wide defaults for shared or uncertain inputs. Validate references using the existing inventory. Use existing source and verification declarations wherever sufficient. |
| `cad_model_ci.config.BuildSelection` | Extend the existing work request with an optional target selection. Proposed spelling: `targets: [target-id, ...]`; owner selection remains compatible. Define the allowed combinations in the configuration tests. |
| `cad_model_ci.selection` | Determine affected target IDs from changed paths and expand target dependencies. Reuse existing path matching and conservative owner impact rules. |
| `cad_model_build.plan.resolve_plan` | Resolve only the executable target rows and identify required existing rows for reuse. Separate logical coverage from execution. Preserve execution dependencies and build order. |
| Existing result and publication modules | Validate and carry forward unchanged results and provenance. Reuse existing plan, input comparison, artifact integrity and promotion mechanisms. Extend them only where their current owner-level checks are insufficient. |
| Current CI manual and tests | Document the supported work request and actual selection rules. Add the use cases as acceptance tests. Keep workflow orchestration unchanged unless a proven interface change requires it. |

The exact input boundary must include transitive Python imports, declared shared data, effective target configuration, parameter and verification files, reference files and generated inputs. Compare target-local configuration changes separately from owner-wide changes. A declaration is not by itself proof that an undeclared file has no effect; validate the applicable source relationships. Where a relationship cannot be established, retain the conservative owner selection. Do not add a new Python parser just to guess dependencies.

Build and verification are different operations. Where existing evidence supports rechecking geometry without rebuilding it, use that existing path. Where it does not, rebuild only that target. The design must document which existing result types are sufficient at each stage before changing execution.

## 7. Verification plan

These checks are planned, not completed.

| Check | Covers | Method and independently expected result |
| --- | --- | --- |
| V01 — Explicit request | R01, R04 | Fixture with two owners and multiple targets. Request one target; only that target enters the execution plan. Reject duplicate and unknown IDs. Owner and all requests retain existing expansion. |
| V02 — Target-local and shared changes | R02, R03 | Change a target entrypoint, target-specific configuration, shared helper, and a shared verification helper separately. Compare the selected IDs to a manually defined expected set. |
| V03 — Assembly chain | R03, R05 | Fixture with a part, subassembly, complete assembly and independent sibling. Select the three consumers of the change, not the independent sibling. Missing or unresolved dependency data must include the uncertain set. |
| V04 — Configuration and pins | R02, R05, R10 | Change only a variant's export setting, then an owner-wide setting, then the root toolchain. Expect the variant, all affected owner targets, and all active targets respectively. |
| V05 — Profiles and evidence | R06, R07 | Exercise matching inputs with sufficient evidence; changed source, changed verification, changed runtime, failed check, missing artifact and insufficient profile. Only the matching sufficient case may reuse the prior evidence. |
| V06 — Identity and inventory | R08, R11 | Compare actual file hashes and original evidence before and after a partial update. Unchanged siblings remain byte-identical with their original source IDs. Removed targets disappear only through the existing retirement path. |
| V07 — PR and merge | R04, R09 | Use exact Git commits and a squash merge. A narrower development run cannot satisfy missing integration checks. A valid unchanged result can survive the commit ID change. A changed base or missing independent evidence selects the necessary remaining work. |
| V08 — Existing lanes | R10, R11 | Run existing MAIN promotion, EXP, parked-owner, full-request, qualification-only, TEST authorization and failed-preview tests. Required verification and scope isolation must not change. |
| V09 — MFT selection | R12, R13 | Use the exact #637 changed paths and independent target-input inventory. A focused request executes three targets; integration selects the six named targets and reuses the 19 unchanged targets with valid evidence. Exercise a deliberately changed rail helper and a missing prior result to prove the selection expands when required. Inspect actual plan rows and CAD execution, not only printed selection messages. |
| V10 — Actual CI and performance | R09, R12, R13 | Run the focused candidate and integration scenario on GitHub Actions. Verify counts of targets built, verified and reused, required coverage, and actual artifact/receipt identity. Record all job and nested phase times, runner conditions, and queue delay. Compare like profiles and equivalent timing boundaries. The required work reduction is 25 to at most 6 for the stated MFT integration case; do not invent a wall-clock target. |

Existing software verification remains mandatory for the changed CI and Build modules. Their current module-wide impact rules may select the full catalog in permanent DEV. The implementation candidate must first run the focused infrastructure tests and the existing test project where it proves the selection behaviour. Do not suppress the existing permanent gates merely to demonstrate a faster candidate.

## 8. Out of scope

No new CI framework, worker scheduling changes, runtime upgrade, CAD geometry edits, reduced tolerances, weakening of full promotion requirements, general documentation rewrite, or redesign of Pages authorization. NRK and the isolated EXP workflow remain untouched. Fix the target granularity first; review other CI issues separately.

## 9. Rollout

1. Review and agree this change request before modifying production code.
2. Establish the exact MFT target dependency and input inventory. Verify what existing result-reuse functions already support. Define the expected selection fixtures before implementing the selector.
3. Extend the existing configuration and selector. Test explicit selection, changed paths, dependencies and unknown-input fallbacks.
4. Connect target selection to the existing build plan and result reuse. Verify the complete output inventory and provenance, including failure and retirement paths.
5. Execute the focused infrastructure tests and actual MFT acceptance case. Verify that required checks run, that unchanged targets do not run unnecessarily, and that unchanged files remain intact.
6. Integrate through the existing /merge procedure. Verify ordinary and independent DEV, then MAIN promotion and publication through existing gates. Record actual measured results in a separate delivery review.
7. Update the existing CI manual and architecture page to describe the accepted implementation. Do not turn this change request into a running log.

## 10. Risks and rollback

| Risk | Control and detection |
| --- | --- |
| A target dependency is omitted | Validate declarations and use conservative fallback. Negative tests deliberately change shared inputs. |
| A previously successful result is stale | Match effective inputs and required profile; verify artifact integrity and original evidence. Reject invalid reuse. |
| Partial publication removes siblings | Compare complete before/after target inventory and file hashes. Keep existing scoped publication authorization. |
| Smaller PR scope weakens integration | Validate required coverage separately from the development request. Preserve exact PR checks and independent DEV verification. |
| Performance claim is misleading | Report execution counts and comparable timings separately. Distinguish eliminated work from faster equivalent work. |

If any required target is skipped or output loses provenance, stop integration. Restore the existing owner-based selection by reverting the bounded implementation through the normal merge process. Existing generated results must remain available until replacement verification succeeds.

## 11. Open questions

- [ ] Confirm the exact affected target set and all verification dependencies for PR #637; the six-target oracle is conditional on this audit.
- [ ] Identify which existing result and promotion proof formats can be reused without changes. Define any necessary extensions before implementation.
- [ ] Confirm that the proposed target request syntax fits the existing configuration contract.
- [ ] Agree acceptance of the proposed requirements before implementing them.

## 12. Source references

- [Current CI configuration parser](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dfd817046b4b63489b244a64320944d56295e304/modules/ci/src/cad_model_ci/config.py)
- [Current owner selection and dependency expansion](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dfd817046b4b63489b244a64320944d56295e304/modules/ci/src/cad_model_ci/selection.py)
- [Current Build plan expansion](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dfd817046b4b63489b244a64320944d56295e304/modules/build/src/cad_model_build/plan.py)
- [MFT assembly target inventory](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dfd817046b4b63489b244a64320944d56295e304/models/assemblies/simple_mft_assembly/ci.yml)
- [Change 0223 — existing CI architecture audit, finding A4](0223-ci-architecture-boundary-audit.md)
- [CI manual](../architecture/ci.md) and [verification contract](../architecture/verification.md)
