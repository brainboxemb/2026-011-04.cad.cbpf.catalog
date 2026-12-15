# Change 0183 — Prepare a model release from an explicit owner request

| Field | Value |
| --- | --- |
| Status | Read-only preview candidate tested; permanent DEV acceptance pending |
| Author | ChatGPT, at maintainer request |
| Decision | Provide a manual preview with automatic source and build selection before enabling production publication |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `36534a11a1b74cb759e7bf50c002f5ee58b8b7fa` |
| Dependencies | Changes 0181 and 0182; permanent DEV runs 49580938010 and 49580967516 passed |

## Summary

The repository owner will enter a model ID and intended release version. A read-only workflow will select the accepted MAIN source and its matching generated files. It will deliver a complete candidate ZIP without changing any repository branch. Production publication remains disabled.

## Problem

The existing command requires two long commit hashes. A user can select the wrong build, or an unrelated DEV build can advance the shared build branch without changing MAIN output.

## Behaviour

| Current | Intended |
| --- | --- |
| Manual source and build hashes | Resolve current MAIN and the last commit that changed its generated scope |
| Experimental version only | Enter intended numeric release version; preview uses the corresponding experimental suffix |
| Files in a local directory | Deterministic ZIP for download |
| Generated branches could pass the merge classifier | Reject generated branches as source or target |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Only an explicit manual workflow on MAIN, requested and retried by the repository owner, may prepare a preview. The workflow must have read-only repository permissions. |
| R2 | Resolve exact MAIN and build refs from one origin. Select the latest MAIN scope-changing commit on the build first-parent history. Refuse an incomplete, stale or mismatched MAIN publication. |
| R3 | Reuse the complete package validator. Recheck MAIN and its generated scope after assembly. Unrelated build scopes may advance; changed MAIN output must reject. |
| R4 | Produce a deterministic ZIP of the verified package with its manifest and original files. Do not overwrite an existing different ZIP. |
| R5 | Explicitly exclude build, gh-pages, release and release-exp from source integration. |
| R6 | Do not create a release branch, write a Git ref, or change ordinary CI, model sources or dependency pins. |

## Out of scope

Production write permission, licensing decisions, branch protection administration and website integration. Reused older MAIN source output is rejected until its separate equivalence path is supported.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Workflow guard | R1, R6 | Inspect YAML in automated tests | Manual only, exact MAIN ref, both actor identities checked, read-only permissions |
| Git history | R2, R3 | Real bare remote fixtures, advance sibling and MAIN scopes separately | Sibling update retains original build identity; stale MAIN and changed scope reject |
| ZIP | R4 | Assemble twice, read all entries, compare bytes and modes, alter destination | Identical ZIP; no missing files; changed existing ZIP refused |
| Merge routes | R5 | Exercise all generated branch names as head and base | Every combination rejected |
| Real fixture | R2–R4, R6 | Read-only diagnostic of accepted MAIN using automatic resolution | Valid downloadable candidate, original refs unchanged |

## Rollout

1. Reserve change and select build, CI and merge-policy module tests.
2. Implement the preview and merge exclusions on a DEV-based candidate.
3. Run module tests and a temporary read-only real fixture diagnostic. Remove the diagnostic before normal integration.
4. Require the normal DEV integration and permanent qualification. The existing CI module impact requires catalog checks after merge.
5. Enable production publication only in a separate accepted change.

## Risks and rollback

If MAIN has advanced without a matching build, fail rather than fall back to older output. If a candidate is not valid, no release ref is affected. Revert the candidate through normal source integration if needed.

## Open questions

- [ ] Owner to confirm production release rights and branch protection.
- [ ] Decide whether a release ZIP is stored in Git, GitHub Releases or a separate distribution location.
- [ ] Support the existing verified report-only MAIN reuse path before relying on it for releases.

## Evidence

Change 0182 passed the ordinary DEV build (49580938010) and independent catalog qualification (49580967516). Change 0183 adds seven preview-specific tests plus a generated-branch merge refusal test. [CI 49591528105](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49591528105) passed 337 build, 183 CI and 23 merge-policy tests (543 total). The initial module run was superseded by the documentation update; no test failure was reported.

[Diagnostic 49591407362](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49591407362) successfully resolved current MAIN `288b801ad4ec0bdd48eabb28bc004b646cd51992` and canonical generated MAIN commit `3a1a4f735dbe491e9f5e40893fd81e92d9b191e8`. The current shared build tip had advanced through unrelated scopes. Two preview calls produced the same ZIP, containing 339 files and 5,808,886 bytes. The diagnostic independently checked every manifest SHA-256 against the ZIP entries. Artifact 16903538314 retains the candidate; it is not a permanent release. Remove the one-off diagnostic before integration. The manual workflow itself is not live on MAIN until promotion.

The repository is public and the GitHub repository license field is unset. Do not infer publication rights or assign a license. The separate production publication decision remains open.
