# EXP work plan

This branch is the isolated experimental lane, governed by the shared
[Repository and CI Architecture](../../site/content/architecture.md).
Normal catalog deliveries belong to the [DEV plan](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/dev/docs/notes/plan.md).

## Current experiment

[#383](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/383) / Change 0116 restores the shared
accepted CI, build, merge and Pages architecture. The original i004
experiment remains at immutable source 122ec9e2055ef0308813921fadf8a3e650f93757;
its historical source, reports and opt-in integration fixtures remain
accessible. Bolted Flange is the sole active owner, with its exact historical
source, independent verification and CBPF S121 pin. The parked catalog uses
accepted DEV 018bb0f7224597e29bf2b345eb3cc852f2531575 inventory, not qualified at
S121. Do not activate a second owner or assume its newer library features
work with that pin.

## Model release experiment

[#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) / [Change 0181](../dhf/changes/0181-model-release-exp.md): prepare explicit, versioned packages containing matching model sources and generated CAD files. Use the existing Bolted Flange full build as a fixture. No new active owner, pin change or production release. Read-only assembly, clean full CAD regeneration and the separate publisher are accepted on EXP (#493/#494). Ordinary EXP CI 49575307863 passed and skipped publication without a request. The first explicit Bolted Flange release (#495) is published at release-exp `6f4cf2b...`; all copied blobs match and clean full regeneration plus live job-only retry passed. The scoped EXP pilot is complete. Generalize on a fresh DEV-based change using retained completed-plan and full promotion evidence, including assembly dependencies, before production authorization. See #492 for limitations and exact evidence.

## Independent Pages experiment

[#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514) / Change 0194: prove branch-local rendering and a static file package with scope-local replacement on EXP. No live Pages writes until exact authorization and concurrent Git updates are qualified. Keep the existing Bolted Flange owner and pin.

## Remaining work

- First candidate selected the correct single owner and all software suites passed, but the shared build-plan guard rejected the actual temporary EXP PR source. Change 0117 / #388 fixes this on DEV; identical candidate files are transferred here. Require DEV acceptance and exact EXP candidate success.
- Qualify all five shared software modules and the single full CAD owner
  on the exact candidate. Only then integrate through the normal EXP PR.
- Verify ordinary EXP exact-source CI, complete isolated build/exp and
  stable Pages /exp/ publication. Confirm MAIN/DEV/TEST build siblings and
  permanent source refs remain unchanged.
- Choose subsequent experiments deliberately; change their pin and active
  owner as an explicit work request. Deliver proven changes separately on DEV.

Historical i004 opt-in tests must be run from their immutable historical
checkout, not the refreshed EXP candidate. See the [original experiment
instructions](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/122ec9e2055ef0308813921fadf8a3e650f93757/docs/ci.md).

## Current infrastructure transfer

#538 / Change 0206: transfer compatible exact-history, evidence and checkout policy from accepted DEV Change 0205. Preserve the single Bolted Flange owner, historical toolchain, explicit EXP release gate and isolated static publication.
