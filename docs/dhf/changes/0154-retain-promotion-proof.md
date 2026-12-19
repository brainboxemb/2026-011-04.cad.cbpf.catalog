# Change 0154 — Keep full promotion evidence through the MAIN build

| Field | Value |
| --- | --- |
| Status | Integrated on DEV and MAIN; historical missing archive not recovered |
| Author | ChatGPT, at maintainer request |
| Decision | Correct the lifetime of retained promotion evidence |
| Issue | #259 — redundant documentation CI |
| Infrastructure | i005 |
| Base revision | `f81f4b6c618740a18435150df9eedfb4cb8795d8` |
| Dependencies | Existing promotion and build modules; Changes 0152–0153 |

## Objective

Preserve the complete original qualification evidence when MAIN publishes a new baseline CAD build using accepted promotion proof.

## Previous situation and problem

An earlier MAIN publication recorded successful reuse of PR #443 but contained no qualification archive. The build pipeline cleared its output namespace after the reuse function had placed the archive there. Existing tests had not exercised this cleanup sequence.

## Implemented changes

The promotion module stages the validated bundle outside the directory cleared by CAD execution. Only after a successful MAIN baseline build does it install the original proof. It revalidates the staged bundle and refuses to replace an existing proof. The publisher separately rejects a reuse decision with a missing or mismatched retained receipt.

The original full proof stays byte-identical and distinct from the newly executed baseline plan. Missing initial proof retains the existing fallback.

## Verification method

Use the actual output cleanup helper, simulated successful and failed builds, real Git histories and a disposable Git remote. Test missing, tampered, mismatched and already installed proof, source movement and publication refusal. Compare the original proof bytes and unrelated scopes.

## Verification results

| Check | Result |
| --- | --- |
| Initial candidate | 158 CI and 309 build tests passed; no CAD selected. |
| Final candidate #448 | 158 CI tests (1.956 s) and 310 build tests (7.819 s) passed; no CAD selected. |
| Ordinary permanent DEV | 54/54; CAD build and verification 111.15 s; total build pipeline 126.99 s. |
| Independent permanent DEV | 54/54; CAD build and verification 226.74 s; total build pipeline 239.74 s. |

The tests demonstrated that the staged archive survives actual build cleanup and that invalid reuse proof prevents publication. Permanent DEV checks passed. The two profiles and different revisions are not a controlled performance comparison.

## Deviations and limitations

The original delivery did not independently verify the qualification archive in a later live MAIN publication. The historical missing archive was not recovered. The fix protects evidence integrity; it does not reduce required CAD execution.

## Conclusion and acceptance

Integrated on DEV in #448 and subsequently included in MAIN promotion #450. The cleanup-order defect and publication refusal were addressed and verified in local integration tests. No model or verification requirement changed.

## Remaining work

If historic recovery is needed, recover original artifacts separately without rewriting generated history. Inspect exact MAIN publication evidence before claiming live archive retention.

## Evidence

Observed MAIN source `e44dfef2d9e7398a1840abab584f92ed1b49c87b`, generated revision `4998136bffa5741c269feccd7546e508fc7156c1`. Initial candidate `bcf6f620043815aab49b0da6fd738f038165b763`: [48972514877](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48972514877). Final `6753b06b6964bdd33c1a57321bdb642ba4dedd7a`: [48972738617](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48972738617). [#448](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/448) merged `8c7f69209fc4f7badcf3c61019028c26ff141d70`; permanent [48972863521](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48972863521) and [48972871972](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48972871972), artifact 16616596036; Pages [48973140648](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48973140648). [Issue #259](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/259); MAIN inclusion [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0fa6017ca7b6de51a35ae99646df92735651ae68/docs/dhf/changes/0154-retain-promotion-proof.md) preserves the complete historical evidence, initial open questions and chronology. Selected PR and Actions metadata and issue #259 were checked during this retrospective. Detailed timings are retained from the historical reports; no historical tests were rerun. Later MAIN inclusion was checked through promotion #450 and Git ancestry; this does not establish every live reuse case.

## Original acceptance contract

The original requirements, verification methods, rollout and rollback controls follow. They describe the original contract, not current outstanding work.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Validate and stage the exact promotion bundle outside the scope cleared by CAD execution. |
| R2 | Install the retained proof only after a successful MAIN baseline build, at the exact checked-out stable revision. |
| R3 | Revalidate the staged bundle and refuse to replace an existing proof. The publisher must reject a reuse decision with a missing or mismatched retained receipt. |
| R4 | Retain the original full proof byte-for-byte; do not relabel the new baseline model checks as full. |
| R5 | Leave missing initial proof, full fallback, all model requirements and TEST publication unchanged. |

### Out of scope

Skipping CAD builds, recovering earlier lost archives, changing generated scope format, and changing the merge policy.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Real build cleanup | R1, R2 | Download the complete fixture, invoke the existing output cleanup, reconstruct a successful baseline fixture and retain the proof. | Staged proof survives; the final archive exists only after retention. |
| Failure cases | R3 | Missing, modified, mismatched and already installed proof; changed stable source; failed build. | No successful installation or publication. |
| Existing and earlier-source reuse | R4 | Compare original full plan/result bytes before and after retention, including the Change 0153 path. | Identical bytes and separate baseline scope. |
| Publication boundary | R3, R4 | Run the existing publisher against a disposable Git remote with missing, mismatched and valid retained receipts. | Invalid reuse changes no scope. A valid archive is copied to MAIN with the original full proof and separate baseline plan. |
| Regression | R5 | Existing CI and build module tests. | All pass; no CAD execution selected on the work branch. |

### Rollout

1. Reserve this change and select CI and build module tests.
2. Stage the proof outside the namespace in the existing promotion module.
3. Retain the staged proof after successful execution; test against the actual cleanup helper.
4. Integrate DEV after exact candidate and permanent gates permit. Verify a later authorized MAIN publication independently.

### Risks and rollback

A failed baseline build must not publish the staged evidence. A failed post-build validation must fail the workflow before publication. A normal revert restores the prior implementation. Existing permanent impact rules remain in force.
