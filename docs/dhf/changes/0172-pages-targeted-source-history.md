# Change 0172 — Fetch only the source history needed by Pages

| Item | Value |
|---|---|
| Status | Implemented on diagnostic branch; tests pending |
| Author | ChatGPT, 2026-12-14 |
| Decision | Owner review pending |
| Issue | #10; publication latency |
| Base | 6c92a0cd4047f73980dadda2e08f66db3a7409d5 |
| Dependencies | Existing Pages assembler and Git history contract; independent of Change 0171 |

## Summary
Pages currently downloads all branch histories before rendering the catalog. Fetch the exact stable renderer and its history, then obtain only the additional source revisions named by the generated plans. Keep the existing history and source checks.

## Problem
The through-socket model preview took 181 s to reach deployment (CI 49247429829 through deployment 49247836644). The CAD pipeline took 39.13 s. On the preceding review, stable renderer checkout took about 20 s. The actual performance gain from a narrower fetch remains unmeasured.

## Behaviour
| Current | Proposed |
|---|---|
| Production renderer checkout uses fetch depth zero, which retrieves all branch histories. | Checkout the exact stable renderer at depth one, then restore its complete ancestry using its exact SHA. |
| Assembly fetches missing model source revisions. | Keep that behaviour, and require complete renderer history before any rendering. |
| Publication verifies stable ancestry and exact generated tree. | Unchanged. |

## Requirements
| ID | Requirement |
|---|---|
| R1 | Restore full ancestry of the exact renderer before rendering. Do not fetch unrelated branch tips. |
| R2 | Resolve every selected plan's exact source SHA and preserve its model history. |
| R3 | If the history fetch fails or remains shallow, stop before rendering. |
| R4 | Retain read-only PR checks, exact renderer/source identity, existing stable ancestry and publication checks. |
| R5 | Measure production transfer and end-to-end time after approved integration. |

## Out of scope
CAD selection, geometry, verification thresholds, permissions, generated branch fetch, rendering and publication policy. No changes to the template or permanent source branches in this experiment.

## Verification
| Covers | Method | Expected result |
|---|---|---|
| R1, R2 | Real Git remote with a historical MAIN model, divergent DEV/TEST/EXP sources and unrelated generated branch. Start from an exact depth-one renderer checkout. | Same source trees and per-model last-modified timestamps as full checkout; stable ancestor check succeeds; unrelated commit absent. |
| R3 | Remove origin access before assembly, and simulate a fetch leaving a shallow repository. | Raise an error before any model render. |
| R4 | Existing assembly, site contract and publication tests; verify workflow scope and permissions. | All pass; no changes to publication code. |
| R5 | Compare actual workflow intervals after normal MAIN promotion. | Report observed elapsed time without claiming the 60 s target until measured. |

## Rollout
1. Reserve this change and select only the Pages module tests.
2. Implement and verify on this separate DEV-based diagnostic branch.
3. Review results with Change 0171. Use normal owner-authorized integration and promotion before live measurement.

## Risks and rollback
A shallow history can silently give an incorrect model modification date. Restore complete renderer ancestry and fail before rendering if shallow history remains. Historical source retrieval may fail; retain the existing failure behavior. Revert this isolated change through the normal merge process if equivalence cannot be shown.

## Open questions
- [ ] Actual GitHub transfer time and total time gain.
- [ ] Owner approval of the change and permanent integration.

## Initial evidence
A disposable local bare Git remote confirmed that fetching the exact depth-one renderer and then unshallowing only its SHA restores stable ancestry without retrieving an unrelated generated commit. This is a feasibility check, not a production benchmark.

## Candidate implementation
The production checkout is shallow only at first. The assembler restores history of the exact renderer SHA, verifies it is no longer shallow and resolves the declared source revisions before rendering. The real-Git fixture uses four source scopes with different model modification dates and an unrelated generated commit. Two failure tests prevent rendering after an unsuccessful or incomplete history fetch. The PR workflow still uses its existing complete checkout. Actual CI and production timings are pending.
