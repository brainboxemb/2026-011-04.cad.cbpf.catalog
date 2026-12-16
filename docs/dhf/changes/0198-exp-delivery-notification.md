# Change 0198 — Notify MAIN after independent EXP rendering

| Field | Value |
| --- | --- |
| Status | Planned |
| Author | ChatGPT, at maintainer request |
| Decision | Keep EXP rendering independent and request the trusted writer |
| Issue | [#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514) |
| Base revision | `2cfdc55d5f5c9ec2178ff65e4afcac9232db7cae` |
| Dependencies | Change 0194; DEV Change 0197 (#520) |

## Summary

The first production EXP renderer completed, but the publication event did not arrive. Add a separate notification job using the same contract as Change 0197. EXP keeps its historical renderer, model and CAD dependency pin.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Pages run 49745828360 succeeded twice without a publisher run. | The successful renderer requests MAIN explicitly with its exact run identity. |
| The renderer is read-only. | Keep that permission; the separate notification job has Actions write permission only and no checkout. |

## Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Notify only after a successful EXP permanent render. | Workflow test checks the render dependency, event and branch. |
| R2 | Pass the exact run, attempt and renderer. | Workflow test checks literal environment-derived arguments and no checkout. |
| R3 | Preserve EXP ownership and CAD results. | Existing full Bolted Flange CI, scope render tests and permanent EXP build pass; no model blobs change. |
| R4 | MAIN alone writes the static scope. | After Change 0197 reaches MAIN, verify the EXP receipt and unchanged siblings. |

## Out of scope

No renderer, geometry, dependency pin, release or source-lane merge change.

## Rollout

1. Reserve and test the notification on an EXP-based branch.
2. Merge through the normal EXP policy.
3. Accept the common receiver on MAIN and verify publication.

## Risks and rollback

The current MAIN receiver may ignore bot notifications until Change 0197 reaches it. The next MAIN bootstrap requests EXP again. Revert the notification through normal policy if needed; retain the last published website.

## Open checks

- [ ] Exact EXP PR and permanent build.
- [ ] Live EXP publication receipt and deployment.
