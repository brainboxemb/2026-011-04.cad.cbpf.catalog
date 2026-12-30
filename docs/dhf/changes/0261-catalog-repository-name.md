# Change 0261 — Update the catalog repository name

| Field | Value |
| --- | --- |
| Status | In progress |
| Decision | Maintainer, 2026-12-30 |
| Author | ChatGPT |
| Issue | [#678](https://github.com/brainboxemb/catalog.cad.cbpf/issues/678) |
| DEV base | `82a95597489c7d0f97b11becdd065acd33878204` |
| Dependencies | Existing Pages and CI workflows; no version change |

## Summary

The repository is now named `catalog.cad.cbpf`. Update the site defaults, current links and tests to use the new name. Preserve model sources and historical evidence.

## Problem and behavior

The previous Hugo defaults and current documentation still reference the former repository. Hosted workflows already derive the repository name from GitHub event data. Local Hugo builds and documentation must use the same new name.

## Requirements and verification

| ID | Requirement | Verification |
| --- | --- | --- |
| R1 | Hugo defaults must use the new Pages base URL and source repository. | Site contract test checks both exact values and rejects the old name. |
| R2 | Current catalog navigation and documentation must link to the new repository and site. | Review changed links and scan current Pages source. |
| R3 | Existing model sources, dependency pins, and generated branch ownership must remain unchanged. | Review the PR file list; run the selected Pages checks and normal promotion gates. |
| R4 | Published MAIN and DEV pages must use the new base URL; EXP remains isolated. | Check published pages after their normal deployment; inspect EXP separately. |

## Out of scope

No CAD model, library pin, release, or CI policy changes. Do not edit historical records or merge EXP into DEV.

## Rollout

1. Update DEV source and tests.
2. Run the existing PR checks and integrate through the merge policy.
3. Promote through the normal MAIN gate and verify live Pages.
4. Update isolated EXP separately and review external active links.

## Risks and rollback

Old Pages URLs may not redirect. Do not restore obsolete URL defaults unless the repository name is restored. Revert any unrelated change through the normal PR process.

## Open questions

- [ ] Verify rendered URLs and live deployment for all applicable scopes.
- [ ] Confirm remaining external references and EXP status.
