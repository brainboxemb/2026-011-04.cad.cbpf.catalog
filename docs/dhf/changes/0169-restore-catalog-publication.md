# Change 0169 — Restore catalog publication after Bus Print title failures

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN |

## Objective

Restore successful catalog title checks and complete the pending renderer promotion.

## Previous situation and problem

Seven new BusPrint display titles violated the existing readable-title rule; permanent DEV ordinary and independent failed. The published renderer still lacked newer classification indicators.

## Implemented changes

Changed display spelling to Bus Print in three metadata files; retained physical names, public IDs, geometry, tests and verification policy. No direct generated-output changes.

## Verification method

Existing title and Pages tests, permanent DEV ordinary and independent gates, exact-head MAIN promotion CI and Pages.

## Verification results

Original failures 49093343031 and 49093351924; exact fix CI 49099806715 passed. Permanent DEV 49099910114 and 49099917818 passed; promotion CI 49099950793 and Pages 49099950868 succeeded, #472 merged.

## Deviations and limitations

Display spelling provisional, not a physical rename. Separate TEST inventory mismatch was excluded. Live HTML inspection not independently repeated during this rewrite.

## Conclusion and acceptance

Accepted via #474 at c50ac0a5088ec9cc8f72dfde8a67e91937abf239, MAIN #472 at ee601699ef09980c21716eff4f5677af70684441.

## Remaining work

Keep readable-title validation and actual publication provenance checks.

## Evidence

Historical runs: [49093343031](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093343031), [49093351924](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093351924), [49099806715](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099806715), [49099910114](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099910114), [49099917818](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099917818), [49099950793](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099950793), [49099950868](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49099950868).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0169-restore-catalog-publication.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer requests visible model status and generation indicators |
| Issue | #468 |
| Base | 7abb61ff0304ad73e386a261d4ec8d4a1fb208b4 |
| Dependencies | Changes 0164, 0166 and 0167; existing MAIN promotion #472 |

### Summary
Use readable Bus Print display titles to restore the existing catalog checks. Publish the accepted model status, maturity and generation indicators through the normal MAIN promotion.

### Problem
The BusPrint model integration introduced seven titles that violate the existing display-title test. Permanent DEV runs 49093343031 and 49093351924 failed. The published website still uses the previous MAIN renderer.

### Behaviour
| Current | Intended |
| --- | --- |
| BusPrint in display titles | Bus Print in display titles |
| Old MAIN renderer still displays Built | Accepted renderer shows generation dots, Family, status and maturity |

### Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve the existing title rule. | Run Pages tests; all seven previously rejected titles must pass without changing the test. |
| R2 | Preserve physical identities and geometry. | Only presentation titles, work request and change documentation may change; existing model IDs, source, parameters and expectations remain unchanged. |
| R3 | Publish through normal MAIN promotion. | Require permanent DEV checks, exact-head promotion CI and Pages; check published renderer provenance and actual model cards after MAIN integration. |

### Out of scope
CAD changes, dependency upgrades, relaxation of verification, generated-branch edits and the separate Acrylic Letter Clamp variant.

### Rollout
1. Reserve this change and fix the three metadata files.
2. Run Pages tests, integrate through the normal merge process and verify DEV.
3. Refresh the promotion checks for #472 and verify the live result after the MAIN gate.

### Risks and rollback
Bus Print is a provisional display spelling; physical product names and IDs remain unchanged. Revert through the normal PR process if needed. Do not advance to MAIN with a failing gate.
