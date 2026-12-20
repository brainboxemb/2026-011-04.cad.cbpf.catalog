# Change 0231 — Retire the superseded TEST publication module

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Continue the approved CI simplification plan |
| Controlling issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10); Change 0223 finding A1 |
| DEV base | `9879d60abb42bf29f8e15b590c067613a1f30f0c` |
| Dependencies | Change 0230 accepted on DEV; existing independent TEST static renderer and trusted Pages writer |

## Summary

The catalog still discovers a Python module that stages rolling CAD output for an older TEST publisher. Current TEST reviews instead publish a self-contained static package after exact-source rendering. Retire the unused module and move the live lifecycle workflow tests to Pages. Preserve the old module's still-relevant refusal checks in the active request and artifact gates before removing it.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Six software modules are discovered, including the old TEST writer. | Five modules remain; Pages owns the lifecycle notifier tests. |
| The earlier module checks the selected plan, source and artifact tree before staging. | The current read-only candidate output gate validates the same committed request and regular artifact tree before upload. Existing exact result, failed-preview, fallback and static package checks remain. |
| The trusted Pages writer already checks the exact authorized workflow, attempt, current owner-authorized PR and static artifact. | Unchanged; the old CAD-staging path is not a second publisher. |

The old module is 7 files and 31,145 bytes at the audited revision. Current workflow entrypoints do not invoke its CLI. The module-specific package is not documented as a supported public command in the current repository guidance. Private external callers cannot be exhaustively verified; retain Git history and document retirement rather than introduce a forwarding module.

## Requirements and independent verification

| ID | Requirement | Evidence |
| --- | --- | --- |
| R1 | Preserve the read-only `test-publication.yml` notifier and all three lifecycle tests. Move the tests without changing assertions. | Exact file comparison and Pages module tests. |
| R2 | Accept TEST output only from the explicit current work request, clean model/config inputs and a regular artifact tree. Compare the resolved plan's owners, source, verification, toolchain and declared output paths. Generated drawing rows remain covered by completion and artifact checks. | Real Git fixtures with exact requested plans, mixed owners, changed pins, verification, paths, dirty inputs and links; existing reuse tests. |
| R3 | Preserve failed-verification previews and previous/DEV fallback. Validate regular downloaded artifacts before the read-only renderer uses them. | Existing Build/Pages refusal and preview tests, a real TEST candidate with current public artifacts. |
| R4 | Retain authorization, exact attempt identity, package digest, scope and sibling protection. | Existing scope authorization, archive, package, Git writer, and lifecycle tests. |
| R5 | Remove the obsolete package and watch entries; assign the notifier and applicable Build input dependencies to Pages. | Inventory and selection tests; exact diff and module test counts. |
| R6 | Preserve all normal merge, permanent DEV and MAIN promotion gates. | Candidate CI and Pages, independent DEV, ordinary DEV and accepted publication. |

## Out of scope

Do not remove the whole-site Pages writer (finding A2) in this change. Do not consolidate Pages routes, change the runtime pin, CAD models, model verification limits, worker count, TEST fallback policy or NRK. Do not change production release authorization.

## Rollout

1. Reserve this change and verify current live references and the old refusal contracts.
2. Transfer the needed request and regular-tree checks into the existing active path. Reuse existing plan resolution and comparison; do not introduce a second plan format.
3. Move the three lifecycle tests to Pages and update impact ownership. Remove the old seven-file module only after the replacement is present.
4. Run CI, Build and Pages tests at exact candidate source. Use existing read-only TEST review with an explicit active model only to prove the artifact path, without changing its geometry.
5. Integrate with /merge after all required candidate evidence passes. Verify ordinary and independent DEV and later MAIN promotion. Record measured results separately.

## Risk and rollback

An old hidden caller may depend on the retired CLI; Git history preserves the implementation, but external use is not established. A mismatched request must fail closed instead of publishing a preview for another model. A failed geometry check must still permit an otherwise complete preview, and an unavailable preview must still use the existing fallback rules. Revert through the normal source integration process if any live route or refusal loses coverage.

## Open questions

- [x] Verify actual candidate and permanent acceptance; no runtime saving is claimed from file removal.
- [x] Whole-site writer retirement is accepted separately in Change 0232, with correction 0234.

## Implementation checkpoint

The existing model selection and verification profile functions moved to their selection module. The output gate now resolves the committed request with those same functions, compares it with the original plan, checks clean configuration and model inputs, and rejects nonregular artifact entries. The reuse path shares the plan-input comparison; completed drawing output stays covered by the existing result evidence. Pages checks the downloaded tree before rendering. Tests exercise mismatched owners, source, pins, verification, paths, dirty model inputs, links and nested Git directories. The lifecycle workflow tests move unchanged to Pages. Its watch list owns the retained notifier and relevant Build dependencies. The former module is removed, with its history intact. No workflow entrypoint or CAD model source changes.

## Final acceptance

See the [delivery review](../history/reviews/change0230-0232-ci-publication-cleanup.md) for actual candidate, permanent DEV, MAIN and publication evidence, including the writer failure and verified correction. MAIN `75845c08` is accepted; no new milestone.
