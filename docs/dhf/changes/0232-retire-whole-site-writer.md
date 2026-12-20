# Change 0232 — Retire the superseded whole-site Pages writer

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN with correction 0234 |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Continue approved simplification |
| Controlling issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10); Change 0223 finding A2 |
| DEV base | `f676d0af307055a59a8a5a27bd042897a564a078` |
| Dependencies | Change 0231 must pass permanent DEV before integration; independent scope publisher and renderer |

## Summary

The current Pages workflows publish one authorized static scope at a time. The old whole-site writer still exists beside that implementation and carries a source-cleanliness check that must not be lost. Move the still-needed safeguard into the live renderer and trusted writer, then delete the old writer and its obsolete tests. Retain the existing read-only assembly module until its live callers are separately reconciled.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| `cad_model_pages.publish` can replace the complete site, although current DEV/MAIN workflows no longer call it. | Only the current scope writer can publish; sibling scopes remain independent. |
| Old publisher checks that `ci.yml`, `site` and Pages code are clean at the claimed renderer revision. | Live permanent renderer checks these paths before and after generation. Trusted MAIN writer checks its own accepted inputs and workflow before use and before publication. |
| `assemble` has live read-only consumers and provides the renderer's Git helper. | Retain it and its tests; no new renderer route. |

The old writer and its tests are 22,491 bytes at the audited revision. Current workflow contract tests forbid invoking that module. No supported public command is documented in the current repository guidance. Private external callers cannot be exhaustively verified; the historical implementation remains available in Git.

## Requirements and independent verification

| ID | Requirement | Evidence |
| --- | --- | --- |
| R1 | Reject a modified or moved renderer before and after permanent generation. | Real Git fixtures: dirty configuration, site, Pages code, and mutation during rendering; no static manifest after rejection. |
| R2 | A live writer must use the exact current MAIN workflow and clean trusted inputs. | Local Git fixtures for changed files, wrong ref, wrong checkout SHA and changed remote ref. |
| R3 | Keep exact package and plan identity, generated source ancestry, same-scope freshness, non-forced push, sibling-scope protection and stale/foreign source refusal. | Existing scope authorization, archive, package, renderer, Git writer and lifecycle tests; explicit unrelated-source check if needed. |
| R4 | Retire the old whole-site write path and obsolete tests. Keep `assemble` and all active workflows. | Exact source diff, no active import or invocation, Pages/CI suites and separate candidate renderer. |
| R5 | Preserve ordinary and independent DEV acceptance and MAIN promotion gates. | Candidate and permanent runs. A read-only candidate does not prove a live MAIN writer at the new revision. |

## Out of scope

Do not change CAD source, runtime pins, CI selection impact, TEST fallback, release handling or NRK. Do not consolidate read-only Pages routes or remove the current `assemble` entrypoint in this change.

## Rollout

1. Reserve this record, compare the old test purposes against active scope tests.
2. Transfer the clean-source guard using the existing `require_clean_input` helper. Add actual Git negative tests.
3. Remove the old writer and its obsolete tests; update current architecture and manual.
4. Verify the Pages and CI suites and both read-only candidate routes. Do not integrate until Change 0231 permanent DEV is green.
5. Integrate with /merge; verify permanent DEV Pages and independent checks. Verify the new trusted writer on MAIN after promotion.

## Risks and rollback

Do not allow a dirty renderer to claim an immutable revision. The trusted writer must never execute candidate code. Retain the source and build freshness checks and atomic scope update. If a valid current renderer is rejected or any sibling scope changes, revert through the existing merge policy.

## Open questions

- [x] Candidate and permanent DEV evidence.
- [x] MAIN promotion and new live trusted writer verification, after correction 0234.

## Implementation and test mapping

The existing clean-input helper is now called by the permanent renderer before and after generation and by the trusted MAIN writer at every authorization check. The writer also checks its own workflow file. No change to source ancestry, artifact authorization, or scope write permissions.

| Earlier whole-site test purpose | Live replacement |
| --- | --- |
| Replace stale files and preserve other scopes | Existing scope package and Git writer tests for independent updates, idempotence and sibling preservation. |
| Reject missing, wrong or dirty generated input | Existing scope package, render and Git tests, including wrong plan digest and same-scope movement. |
| Publish existing accepted CAD with a newer renderer | Existing renderer source/renderer separation and ancestry check. |
| Reject PR writer, moved source and unrelated CAD | Current trusted authorization and scope source tests; new real Git checkout and unrelated CAD source tests. |
| Reject changed source/build while staging | Existing source-change test and new same-scope build change after staging test. |
| Refuse dirty renderer | New real Git tests in the active permanent renderer and trusted writer. |

The two obsolete files are removed. The read-only `assemble` module, existing workflow files, and all current scope writer tests are retained. External private callers remain unconfirmed; the old CLI is not retained as a compatibility write path.

## Final acceptance

See the [delivery review](../history/reviews/change0230-0232-ci-publication-cleanup.md) for actual candidate, permanent DEV, MAIN and publication evidence, including the writer failure and verified correction. MAIN `75845c08` is accepted; no new milestone.
