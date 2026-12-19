# Change 0183 — Prepare a model release from an explicit owner request

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; real read-only preview demonstrated |
| Author | ChatGPT, at maintainer request |
| Decision | Provide a manual preview with automatic source and build selection before enabling production publication |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `36534a11a1b74cb759e7bf50c002f5ee58b8b7fa` |
| Dependencies | Changes 0181 and 0182; permanent DEV runs 49580938010 and 49580967516 passed |

## Objective

Let the owner prepare a versioned downloadable release preview without manually selecting source and build commit hashes.

## Previous situation and problem

The package command required two long commit identifiers. Unrelated generated scopes could advance the shared build branch, making its current tip an unreliable identifier for the actual MAIN build.

## Implemented changes

The manual MAIN-only read-only workflow resolves the accepted source and the latest commit changing the MAIN generated scope. It validates the exact pair, rechecks freshness after assembly and creates a deterministic preview ZIP. Merge policy excludes all four generated branches from source integration.

## Verification method

Use real Git history to distinguish sibling changes from a changed MAIN scope, test stale inputs and conflicting ZIPs, inspect owner-only workflow permissions, and verify all generated-branch merge refusals. Run the real read-only MFT preview twice and independently check archive hashes.

## Verification results

The real diagnostic resolved source `288b801ad4ec0bdd48eabb28bc004b646cd51992` and canonical build `3a1a4f735dbe491e9f5e40893fd81e92d9b191e8` despite later unrelated generated commits. Two previews produced identical ZIPs: 339 files, 5,808,886 bytes. Every manifest SHA-256 was checked against the ZIP. Final candidate CI passed 543 software tests. Permanent DEV ordinary and independent gates passed.

## Deviations and limitations

The first module run was superseded by a documentation update, not a reported test failure. The ZIP is a preview, not a production release. The selector rejects older reused MAIN output until its equivalence is supported. No rights determination follows from successful packaging.

## Conclusion and acceptance

Integrated through [#498](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/498) at DEV `3f23873a845a83d130fb90a878dfe6b93f8e7840`, included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). Automatic selection and deterministic archive construction were demonstrated.

## Remaining work

Use the preview for a separately authorized actual version. Keep production writes and administrative branch protection separate.

## Evidence

Candidate [49591528105](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49591528105), final [49591780892](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49591780892), diagnostics [49591407362](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49591407362) and [49591528007](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49591528007), artifact 16903243620. Permanent [49591981367](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49591981367) and [49592001201](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49592001201).

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0183-manual-release-preview.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Only an explicit manual workflow on MAIN, requested and retried by the repository owner, may prepare a preview. The workflow must have read-only repository permissions. |
| R2 | Resolve exact MAIN and build refs from one origin. Select the latest MAIN scope-changing commit on the build first-parent history. Refuse an incomplete, stale or mismatched MAIN publication. |
| R3 | Reuse the complete package validator. Recheck MAIN and its generated scope after assembly. Unrelated build scopes may advance; changed MAIN output must reject. |
| R4 | Produce a deterministic ZIP of the verified package with its manifest and original files. Do not overwrite an existing different ZIP. |
| R5 | Explicitly exclude build, gh-pages, release and release-exp from source integration. |
| R6 | Do not create a release branch, write a Git ref, or change ordinary CI, model sources or dependency pins. |

### Out of scope

Production write permission, licensing decisions, branch protection administration and website integration. Reused older MAIN source output is rejected until its separate equivalence path is supported.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Workflow guard | R1, R6 | Inspect YAML in automated tests | Manual only, exact MAIN ref, both actor identities checked, read-only permissions |
| Git history | R2, R3 | Real bare remote fixtures, advance sibling and MAIN scopes separately | Sibling update retains original build identity; stale MAIN and changed scope reject |
| ZIP | R4 | Assemble twice, read all entries, compare bytes and modes, alter destination | Identical ZIP; no missing files; changed existing ZIP refused |
| Merge routes | R5 | Exercise all generated branch names as head and base | Every combination rejected |
| Real fixture | R2–R4, R6 | Read-only diagnostic of accepted MAIN using automatic resolution | Valid downloadable candidate, original refs unchanged |

### Rollout

1. Reserve change and select build, CI and merge-policy module tests.
2. Implement the preview and merge exclusions on a DEV-based candidate.
3. Run module tests and a temporary read-only real fixture diagnostic. Remove the diagnostic before normal integration.
4. Require the normal DEV integration and permanent qualification. The existing CI module impact requires catalog checks after merge.
5. Enable production publication only in a separate accepted change.

### Risks and rollback

If MAIN has advanced without a matching build, fail rather than fall back to older output. If a candidate is not valid, no release ref is affected. Revert the candidate through normal source integration if needed.
