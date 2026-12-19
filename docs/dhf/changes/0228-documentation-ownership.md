# Change 0228 — Consolidate documentation ownership and remove obsolete instructions

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN, 19 December 2026 |
| Decision | Maintainer, 19 December 2026: only DHF and Notes under docs; keep documentation useful, current and correctly located |
| Base | `2ca360f851de7b5ed39226dc66d00d81ae472ac2` |
| Dependency | Existing development policy and documentation authoring skills |

## Summary

Keep one place for current engineering guidance, one for historical evidence, and one for the open work plan. Remove obsolete redirect files and stale instructions. Keep agent instructions concise and link the controlling technical documents instead of duplicating them.

## Problem

The repository has two unauthorized top-level documentation folders (changes and audits), loose current and historical documents, a 548-line agent file and contradictory descriptions of TEST publication and EXP. A live plan contains completed work and repeated architecture rules.

## Behaviour and requirements

| ID | Before | Required after |
| --- | --- | --- |
| R1 | Parallel docs/changes and docs/audits trees | Only docs/dhf and docs/notes at the top level; preserve canonical numbered records and dated audit evidence |
| R2 | Current guides and obsolete migration notes mixed together | Current engineering guides in DHF; historic studies in DHF history; the live plan in Notes |
| R3 | Agent instructions repeat manuals and historical status | Root AGENTS.md is short, actionable, preserves governing rules and explicitly links the required skills |
| R4 | Manuals contradict current TEST, EXP and cleanup behaviour | Explain the accepted workflow and configuration rather than old rollout states; preserve historical evidence in Git |
| R5 | Links to moved documents can break | Update maintained references and verify the new tree and local links; retain original historical revisions |
| R6 | Plan repeats completed deliveries | Record remaining work, decisions and restart conditions; link existing issue and review evidence |

## Out of scope

CAD geometry, model acceptance, workflow policy, publication implementation, release versions, deletion of original Git history and unrelated refactoring. Do not remove independent verification requirements.

## Verification

Inspect the complete documentation inventory, compare moved audit/history content with its original, review current guides against the actual workflow and root configuration, and check references to removed paths. Select existing relevant software and Pages checks without CAD work unless the normal gate requires it. Record any unverified legacy links and actual CI results.

## Rollout

1. Reserve this change and inventory current documents and links.
2. Consolidate documentation, preserving historical records; simplify the live plan and agent guidance.
3. Review the diff, run applicable checks and integrate using the existing merge policy.

## Risks and rollback

Older external links to redirected paths will need the canonical path or an immutable historical revision. Do not retain redirect files simply to recreate an obsolete documentation tree. Revert through the normal integration policy if a maintained contract or link is lost.

## Completed checks

- [x] Inventory and link check.
- [x] Review against current repository contracts and actual workflows.
- [x] Candidate and permanent DEV checks.

## Implementation record

The 13 legacy redirects already pointed to canonical numbered changes; remove them rather than create another directory. Move the dated authoring audit, migration history and verification redesign to DHF history. The old handoff and plan redirect are available in the [immutable pre-change tree](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/2ca360f851de7b5ed39226dc66d00d81ae472ac2/docs). Move the three current manuals into DHF architecture. Shorten agent guidance from 548 to 118 lines and keep the mandatory model-authoring and change-report skills. Reduce the live plan to open tasks and restart conditions. Move historical comparative measurements out of current verification guidance. Adjust the existing promotion-input allowlist and test to the exact relocated CI manual path; no broader documentation exemption. Add a structural check and local current-guide link/index checks in the existing CI test suite.

The previous cleanup is accepted on MAIN (#616): ordinary build 50512252433 and repeat cleanup 50512253910 succeeded. The latter found only four active temporary PR heads. Remove this completed activity from the open plan.

The model README review found an obsolete single left cross-rail description and historical asymmetric corner-hole detail in Simple MFT. Correct both to the current source; do not change the separate MFT dimension candidate. Shorten Mounting Rail M8, Latch and Latch Hook READMEs to actual use, current owner structure and links to the independent specifications and references. Historical detailed descriptions remain available at immutable pre-change revisions. Scan all tracked Markdown for live links to retired documentation paths, including historical records that point to live branch URLs.

The first complete retired-path scan, run [50513485279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50513485279), correctly failed on 34 obsolete model guide links in 22 files. Update those links only; no numeric or independent verification requirement changes. Replace the broken multi-block change index table with one ordered table of 213 records (including the immutable EXP record). Preserve the earlier inventory report through its exact Git revision. Consolidate the duplicate workflow inventory in the published architecture and give execution timing its own section in the CI manual.

## Acceptance

All six requirements are met. The final candidate, ordinary and independent DEV gates, permanent MAIN build and publication passed. See the [combined engineering review](../history/reviews/change0228-0229-documentation-cleanup.md) for results, deviations and timing.
