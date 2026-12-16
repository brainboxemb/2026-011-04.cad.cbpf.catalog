# Change 0197 — Restore Pages delivery and review retirement

| Field | Value |
| --- | --- |
| Status | Planned after live cutover |
| Author | ChatGPT, at maintainer request |
| Decision | Keep renderers independent; restore reliable trusted delivery |
| Issue | [#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514) |
| Base revision | `c81644240c3c788fe502f53caae4b1282850fba8` |
| Dependencies | Changes 0194–0196; MAIN promotion #513 |

## Summary

The first two independent TEST previews published and deployed successfully. Permanent renderers also completed, but their publication events were absent. Closing the diagnostic review did not start its cleanup job. Repair the notification routes without changing CAD models or giving render jobs write access.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Permanent Pages jobs upload static packages; the downstream workflow may not start after a chain of automated dispatches. | A separate notification job explicitly requests the MAIN publisher. The publisher waits for the exact run to complete, then verifies it as before. |
| The review lifecycle uses pull_request_target; run 49746128519 ended in startup_failure. GitHub blocks this event by default in affected public repositories since December 2, 2026. | A read-only pull_request notifier runs no candidate code. The MAIN workflow reacts to its completion and independently checks the current PR inventory. |
| Initial activation dispatches all three renderers only when the publisher first appears on MAIN. | A changed publisher workflow dispatches all three permanent renderers once. Ordinary builds continue to dispatch their own branch. |

The exact reason for the absent permanent completion events is not proven. The explicit dispatch avoids depending on that event chain. Reference: https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/

## Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Permanent render jobs must remain read-only. Only a separate no-checkout notification job may request publication. | Inspect workflow permissions, route and exact run/attempt/source inputs. |
| R2 | A notification may arrive before the producer finishes. | Simulate in-progress then complete, changed attempt and timeout. Only the exact completed run reaches existing authorization. |
| R3 | MAIN must independently authorize every package, including bot dispatches. | Existing artifact, source and route refusal tests pass. No candidate code executes in the writer. |
| R4 | Retire closed reviews without relying on pull_request_target. | Check read-only notifier and MAIN reconciliation routing. Live closure must remove only the diagnostic preview and its index entry. |
| R5 | Bootstrap all permanent renderers when the publisher workflow changes. | Compare the publisher marker on MAIN and its first parent; unchanged marker dispatches only MAIN. |
| R6 | Preserve the verified MFT package and all unrelated files. | Compare Git blobs before and after each live publication and retirement. |

## Out of scope

No CAD model, dependency, qualification or release changes. No change to repository event security settings. Do not remove historical rolling TEST files until replacement is verified. Do not delete unmerged source work.

## Rollout

1. Reserve this change and implement the DEV notification, receiver and lifecycle tests.
2. Transfer the compatible producer notification to EXP independently.
3. Accept through ordinary DEV verification and MAIN promotion.
4. Verify permanent publications and diagnostic closure against the real Git tree and deployment.

## Risks and rollback

Duplicate notifications must be harmless: existing receipt ordering and Git freshness checks remain authoritative. Reject a moved attempt or incomplete run. The trusted publisher never executes the notifier or producer checkout. If notifications fail, retain the last published scopes and use the explicit owner recovery route. Revert the repair through normal merge policy; never force-push generated branches.

## Open checks

- [ ] Exact DEV and EXP candidate tests.
- [ ] Live MAIN, DEV and EXP publication.
- [ ] Live retirement of diagnostic #519 and preservation of MFT #502.
