# Change 0186 — Let the owner publish an individual CAD model version

| Field | Value |
| --- | --- |
| Status | Implementation candidate |
| Author | ChatGPT, at maintainer request |
| Decision | Provide an explicit manual workflow for production model releases |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `e2918d3359779a3c38b61b4fc4858ed2be3652f2` |
| Dependencies | Changes 0182–0185; permanent DEV acceptance of 0184 required before integration |

## Summary

The repository owner will select a model and a version in GitHub Actions. The workflow will resolve and verify the corresponding MAIN files, then append the package to the release branch. Ordinary builds must never publish a model release.

## Problem

The verified package builder and append-only writer exist, but no production workflow calls them. The owner should not need to enter Git commit identifiers to release a model.

## Behaviour

| Current | Intended |
| --- | --- |
| Manual preview downloads an experimental ZIP | Preview remains read-only; a separate workflow publishes a stable version |
| Stable writer has no entry point | Manual owner request with a model, numeric version and explicit confirmation |
| No production release ref | First authorized release creates it; later requests append versions |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Only a manually dispatched workflow on MAIN, with both actor identities equal to the repository owner and an explicit confirmation, may publish. |
| R2 | A read-only job must resolve the exact current MAIN source and generated scope, and validate a complete stable package before the write job starts. |
| R3 | The separate write job must use the same MAIN revision and selected build commit. It must revalidate the package and freshness before calling the existing publisher. |
| R4 | The writer must preserve earlier versions and all other refs. An identical request must not create another commit. |
| R5 | The workflow must report the resulting immutable release commit and package location. |
| R6 | No ordinary CI trigger or PR may invoke publication. No model is released as part of this change. |

## Out of scope

Selecting a real model release, branch-protection administration, website release navigation and model-specific attribution. The scoped license notice from Change 0185 applies; it is not a general release blocker.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Workflow guard | R1, R3, R6 | Inspect triggers, exact checkout, job guards, permissions and input wiring | Only confirmed owner MAIN dispatch; read-only preflight; write job depends on successful preflight |
| CLI and package | R2, R3, R5 | Real Git fixtures with exact source/build evidence and local bare remote | Stable package selected and validated; explicit commit returned |
| Failure cases | R2–R4 | Invalid version, changed MAIN/build, failed proof, wrong destination or duplicate version | Existing remote content preserved; identical retry is a no-op |
| Integration | R6 | Normal PR and DEV gates | Module tests and required permanent catalog checks pass; no production ref writes |

## Rollout

1. Reserve change and select CI module tests on a DEV branch.
2. Add the separate workflow and small command interface over the existing package and publisher.
3. Exercise the workflow boundary and both commands with real local Git fixtures.
4. Integrate after exact PR tests and the prior permanent DEV gate. Promote only after normal DEV acceptance.
5. The first actual model/version remains an explicit owner request.

## Risks and rollback

A newer MAIN source or changed MAIN output must reject an in-flight request. Existing branch protection is still unverified; the workflow is not a substitute for repository-level access control. Revert the workflow through normal source integration to disable further requests. Never delete or rewrite historical packages.

## Open questions

- [ ] Owner to select the first production model/version when the workflow is live.
- [ ] Add release navigation to the catalog site and durable ZIP downloads.
- [ ] Confirm administrative protection against force-push and deletion of the release ref.
