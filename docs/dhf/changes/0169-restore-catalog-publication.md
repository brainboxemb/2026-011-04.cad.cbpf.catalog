# Change 0169 — Restore catalog publication after Bus Print title failures

| Field | Value |
| --- | --- |
| Status | In progress |
| Author | ChatGPT |
| Decision | Maintainer requests visible model status and generation indicators |
| Issue | #468 |
| Base | 7abb61ff0304ad73e386a261d4ec8d4a1fb208b4 |
| Dependencies | Changes 0164, 0166 and 0167; existing MAIN promotion #472 |

## Summary
Use readable Bus Print display titles to restore the existing catalog checks. Publish the accepted model status, maturity and generation indicators through the normal MAIN promotion.

## Problem
The BusPrint model integration introduced seven titles that violate the existing display-title test. Permanent DEV runs 49093343031 and 49093351924 failed. The published website still uses the previous MAIN renderer.

## Behaviour
| Current | Intended |
| --- | --- |
| BusPrint in display titles | Bus Print in display titles |
| Old MAIN renderer still displays Built | Accepted renderer shows generation dots, Family, status and maturity |

## Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve the existing title rule. | Run Pages tests; all seven previously rejected titles must pass without changing the test. |
| R2 | Preserve physical identities and geometry. | Only presentation titles, work request and change documentation may change; existing model IDs, source, parameters and expectations remain unchanged. |
| R3 | Publish through normal MAIN promotion. | Require permanent DEV checks, exact-head promotion CI and Pages; check published renderer provenance and actual model cards after MAIN integration. |

## Out of scope
CAD changes, dependency upgrades, relaxation of verification, generated-branch edits and the separate Acrylic Letter Clamp variant.

## Rollout
1. Reserve this change and fix the three metadata files.
2. Run Pages tests, integrate through the normal merge process and verify DEV.
3. Refresh the promotion checks for #472 and verify the live result after the MAIN gate.

## Risks and rollback
Bus Print is a provisional display spelling; physical product names and IDs remain unchanged. Revert through the normal PR process if needed. Do not advance to MAIN with a failing gate.

## Open questions
- [ ] Verify permanent DEV, promotion and published website.
- [ ] Separately investigate the TEST inventory mismatch after the new BusPrint integration; no publication-policy change in this repair.
