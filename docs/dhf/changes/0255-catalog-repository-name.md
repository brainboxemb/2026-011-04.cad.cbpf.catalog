# Change 0255 — Update the catalog repository name (EXP)

Status: In progress. Maintainer decision: 2026-12-30. [Issue #678](https://github.com/brainboxemb/catalog.cad.cbpf/issues/678).

## Scope

Apply the repository rename to the isolated EXP site's defaults, current documentation links and site contract test. Keep its explicit Bolted Flange selection, library pin, model sources, publication policy and historical evidence unchanged.

## Verification

- Hugo defaults must specify the new Pages root and source repository; the site test checks both.
- Existing EXP tests and the normal Bolted Flange build must pass.
- The separate EXP Pages renderer must publish only its own scope with the new URL.
- Review the diff for no model or dependency changes.

## Rollout

Merge a temporary EXP-based branch through the existing policy. Verify permanent EXP rendering and publication. Never transfer EXP to DEV or MAIN.
