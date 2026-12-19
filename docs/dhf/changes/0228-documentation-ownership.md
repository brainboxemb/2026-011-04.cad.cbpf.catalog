# Change 0228 — Consolidate documentation ownership and remove obsolete instructions

| Field | Value |
| --- | --- |
| Status | Proposed |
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

## Open checks

- [ ] Inventory and link check.
- [ ] Review against current repository contracts and actual workflows.
- [ ] Candidate and permanent DEV checks.
