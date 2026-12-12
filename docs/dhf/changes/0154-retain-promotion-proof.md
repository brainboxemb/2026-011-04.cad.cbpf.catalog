# Change 0154 — Keep full promotion evidence through the MAIN build

| Field | Value |
| --- | --- |
| Status | Draft |
| Author | ChatGPT, at maintainer request |
| Decision | Correct the lifetime of retained promotion evidence |
| Issue | #259 — redundant documentation CI |
| Infrastructure | i005 |
| Base revision | `f81f4b6c618740a18435150df9eedfb4cb8795d8` |
| Dependencies | Existing promotion and build modules; Changes 0152–0153 |

## Summary

The MAIN workflow downloads full promotion evidence into the build directory before starting a baseline CAD build. The build clears that directory, so the evidence disappears. Keep it outside the directory until the build succeeds, then install it alongside the generated output.

## Problem

The published MAIN build at source `e44dfef2d9e7398a1840abab584f92ed1b49c87b` records successful reuse of PR #443. Its generated branch revision `4998136bffa5741c269feccd7546e508fc7156c1` contains the reuse decision but no `main/qualification/` archive. The implementation downloads the archive before calling the build pipeline. The pipeline deletes the entire namespace at the start of each build. Existing tests simulate artifact download and validation without running this cleanup step.

## Behaviour

| Current | Intended |
| --- | --- |
| Download full proof directly below the MAIN build scope. | Stage proof separately below the root build directory. |
| Baseline build deletes the scope, including the proof. | Baseline build clears only its own scope; the proof survives. |
| Publication contains the reuse decision but not the original proof. | After a successful build, publish the decision and original proof together. |
| Missing initial proof requires a full build. | Same fallback; invalid staged proof after execution prevents publication. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Validate and stage the exact promotion bundle outside the scope cleared by CAD execution. |
| R2 | Install the retained proof only after a successful MAIN baseline build, at the exact checked-out stable revision. |
| R3 | Revalidate the staged bundle and refuse to replace an existing proof. The publisher must reject a reuse decision with a missing or mismatched retained receipt. |
| R4 | Retain the original full proof byte-for-byte; do not relabel the new baseline model checks as full. |
| R5 | Leave missing initial proof, full fallback, all model requirements and TEST publication unchanged. |

## Out of scope

Skipping CAD builds, recovering earlier lost archives, changing generated scope format, and changing the merge policy.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Real build cleanup | R1, R2 | Download the complete fixture, invoke the existing output cleanup, reconstruct a successful baseline fixture and retain the proof. | Staged proof survives; the final archive exists only after retention. |
| Failure cases | R3 | Missing, modified, mismatched and already installed proof; changed stable source; failed build. | No successful installation or publication. |
| Existing and earlier-source reuse | R4 | Compare original full plan/result bytes before and after retention, including the Change 0153 path. | Identical bytes and separate baseline scope. |
| Publication boundary | R3, R4 | Run the existing publisher against a disposable Git remote with missing, mismatched and valid retained receipts. | Invalid reuse changes no scope. A valid archive is copied to MAIN with the original full proof and separate baseline plan. |
| Regression | R5 | Existing CI and build module tests. | All pass; no CAD execution selected on the work branch. |

## Rollout

1. Reserve this change and select CI and build module tests.
2. Stage the proof outside the namespace in the existing promotion module.
3. Retain the staged proof after successful execution; test against the actual cleanup helper.
4. Integrate DEV after exact candidate and permanent gates permit. Verify a later authorized MAIN publication independently.

## Risks and rollback

A failed baseline build must not publish the staged evidence. A failed post-build validation must fail the workflow before publication. A normal revert restores the prior implementation. Existing permanent impact rules remain in force.

## Open questions

- [ ] Verify the archive in the generated branch after the next authorized MAIN promotion.
- [ ] Investigate historical recovery of the missing archives separately; do not rewrite historical output.

## Evidence

Observed generated MAIN scope: no qualification archive at the revision above. The source inspection identifies a concrete cleanup defect. Initial candidate `bcf6f620043815aab49b0da6fd738f038165b763`, [run 48972514877](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48972514877): CI 158 tests (1.257 s) and build 309 tests (4.576 s) passed; no CAD selected. Added publication-boundary check in follow-up; final candidate test pending.
