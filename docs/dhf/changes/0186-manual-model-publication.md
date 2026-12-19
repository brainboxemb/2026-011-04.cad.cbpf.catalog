# Change 0186 — Let the owner publish an individual CAD model version

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; live production release not demonstrated |
| Author | ChatGPT, at maintainer request |
| Decision | Provide an explicit manual workflow for production model releases |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `e2918d3359779a3c38b61b4fc4858ed2be3652f2` |
| Dependencies | Changes 0182–0185; permanent DEV acceptance of 0184 required before integration |

## Objective

Provide a confirmed owner-only workflow to publish an individual stable model version using the verified MAIN package.

## Previous situation and problem

The package builder and append-only writer existed but had no production entry point. The owner should not have to supply source and build hashes.

## Implemented changes

The manual MAIN workflow checks both actor identities and explicit confirmation. Read-only preflight resolves and verifies the exact source/build pair. A dependent write job repeats package and freshness checks and calls the existing stable writer. It reports the immutable release commit and package location. Ordinary CI and PRs cannot publish releases.

## Verification method

Inspect workflow triggers, guards, permissions and job dependencies. Test commands against real local Git fixtures and disposable remotes. Verify stale input rejection, failed proof, wrong destination, version collision and identical retries. Exercise the actual accepted MFT inputs without a GitHub write.

## Verification results

Initial CI passed 194 tests; the follow-up passed. The real MAIN diagnostic published Simple MFT 1.0.0 only to a disposable local remote. The package contained nine owners and 414 files including its manifest. Full proof passed validation, the first commit had no parent, identical retry returned the same commit, preflight did not write, and all sibling refs and checkout remained unchanged. Permanent DEV ordinary and independent checks passed.

## Deviations and limitations

The diagnostic used a read-only GitHub token and removed the GitHub origin before pushing. No production release was made. Administrative protection remains unverified. The technical fixture is not authorization to release that product.

## Conclusion and acceptance

Accepted via [#505](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/505) at DEV `c2cd601b64c53f5af1fbe2fc2ffef340c60b35f0` and included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). The workflow and local publication path are tested; first live stable publication remains separate.

## Remaining work

Require an explicit owner-selected model/version, provenance review and accepted matching source/build. Changes 0187–0190 add navigation and distribution.

## Evidence

CI [49628695323](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49628695323), [49628806230](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49628806230), diagnostic [49628806414](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49628806414); source `9a1258bdf05388808cf444eee2e3012fa6c37ab4`, build `551ab0dc748f4f8d3f2bb6698cd7046b688fd890`. Permanent [49630390715](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49630390715) / [49630411677](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49630411677).

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0186-manual-model-publication.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Only a manually dispatched workflow on MAIN, with both actor identities equal to the repository owner and an explicit confirmation, may publish. |
| R2 | A read-only job must resolve the exact current MAIN source and generated scope, and validate a complete stable package before the write job starts. |
| R3 | The separate write job must use the same MAIN revision and selected build commit. It must revalidate the package and freshness before calling the existing publisher. |
| R4 | The writer must preserve earlier versions and all other refs. An identical request must not create another commit. |
| R5 | The workflow must report the resulting immutable release commit and package location. |
| R6 | No ordinary CI trigger or PR may invoke publication. No model is released as part of this change. |

### Out of scope

Selecting a real model release, branch-protection administration, website release navigation and model-specific attribution. The scoped license notice from Change 0185 applies; it is not a general release blocker.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Workflow guard | R1, R3, R6 | Inspect triggers, exact checkout, job guards, permissions and input wiring | Only confirmed owner MAIN dispatch; read-only preflight; write job depends on successful preflight |
| CLI and package | R2, R3, R5 | Real Git fixtures with exact source/build evidence and local bare remote | Stable package selected and validated; explicit commit returned |
| Failure cases | R2–R4 | Invalid version, changed MAIN/build, failed proof, wrong destination or duplicate version | Existing remote content preserved; identical retry is a no-op |
| Integration | R6 | Normal PR and DEV gates | Module tests and required permanent catalog checks pass; no production ref writes |

### Rollout

1. Reserve change and select CI module tests on a DEV branch.
2. Add the separate workflow and small command interface over the existing package and publisher.
3. Exercise the workflow boundary and both commands with real local Git fixtures.
4. Integrate after exact PR tests and the prior permanent DEV gate. Promote only after normal DEV acceptance.
5. The first actual model/version remains an explicit owner request.

### Risks and rollback

A newer MAIN source or changed MAIN output must reject an in-flight request. Existing branch protection is still unverified; the workflow is not a substitute for repository-level access control. Revert the workflow through normal source integration to disable further requests. Never delete or rewrite historical packages.
