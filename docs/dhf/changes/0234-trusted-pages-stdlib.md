# Change 0234 — Keep the trusted Pages writer independent of renderer dependencies

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; actual publication and deployment passed |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Repair actual MAIN publication failure before further simplification |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10); correction to Change 0232 |
| DEV base | `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143` |
| Failing MAIN | `a261fafb30a401b7f296d4e1f81d6432351f8d32`, [publication 50601497671](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50601497671) |

## Summary

The first live MAIN writer at the new revision failed to start. Change 0232 imported the renderer's clean-input helper from its build module. That import loads PyYAML, which the trusted writer deliberately does not install. Move the Git input check to the existing standard-library Git history module and test the writer in an interpreter without third-party packages.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Trusted writer imports the read-only Hugo build module and fails on `import yaml`. | Trusted writer imports a standard-library Git guard only. |
| Candidate tests run in an environment that already has PyYAML, so they missed the dependency. | A subprocess with Python isolated mode and site packages disabled must start the actual writer CLI. |
| Renderer and writer reject changed configuration, source code and workflow. | Keep exactly the same Git checks and rejection behaviour. |

Actual failure: run 50601497671, job 156137257508, `ModuleNotFoundError: No module named 'yaml'` at module import. MAIN CAD and its read-only Pages renderer had succeeded. The root Pages receipt still referred to the previous MAIN renderer; the failing writer did not reach package staging or push.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | The trusted writer must import and start with only the Python standard library. |
| R2 | Reuse one Git clean-input check. Keep the renderer's existing verification exception and the writer's authorization exception. |
| R3 | Keep every existing source, authorization, package, freshness and sibling-scope guard. |
| R4 | Verify the new trusted writer on actual MAIN before closing Change 0232 or #259. |

## Verification

| Check | Covers | Method and expected result |
| --- | --- | --- |
| Isolated writer startup | R1 | Run the actual CLI with Python `-I -S`; no site packages or YAML import. Exit successfully for help. |
| Dirty input and moved source | R2, R3 | Existing real Git tests must still reject all dirty renderer and writer paths, wrong refs and moved source. |
| Candidate and DEV | R1–R3 | CI and Pages tests, read-only candidate render, existing permanent DEV gates. The currently broken MAIN writer may still refuse DEV publication until the corrective promotion. |
| MAIN | R4 | Normal full promotion, permanent MAIN build and Pages render. Actual trusted writer must succeed and the root receipt must identify the new renderer. |

## Out of scope

Do not install PyYAML in the write job merely to mask the dependency. Do not change writer permissions, workflows, model geometry, toolchain, verification criteria, EXP or NRK. Hold Change 0233 until this correction has reached MAIN.

## Rollout and rollback

1. Reserve correction and reproduce the import failure in a clean Python interpreter.
2. Move the shared guard and preserve existing caller-specific error types.
3. Run the exact candidate and permanent DEV checks, then promote using the existing merge policy.
4. Verify the actual MAIN receipt and publication. If the repair fails, stop other source integrations and restore the previous safe writer through the normal source policy.

## Open questions

- [x] Exact candidate and permanent acceptance.
- [x] Live MAIN writer proof and current receipt.

## Implementation checkpoint

The existing clean-input implementation moved to the standard-library history module. The renderer translates its error to the existing Pages verification error, and the trusted writer translates it to an authorization error. The writer no longer imports the renderer or YAML modules. The new isolated-interpreter test starts the actual writer CLI with the site module disabled. No workflow changes.

## Final acceptance

See the [delivery review](../history/reviews/change0230-0232-ci-publication-cleanup.md) for actual candidate, permanent DEV, MAIN and publication evidence, including the writer failure and verified correction. MAIN `75845c08` is accepted; no new milestone.
