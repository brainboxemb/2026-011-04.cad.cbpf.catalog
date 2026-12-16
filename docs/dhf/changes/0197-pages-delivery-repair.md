# Change 0197 — Restore Pages delivery and review retirement

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; live delivery and review retirement demonstrated |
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

- [x] Exact DEV and EXP candidate tests.
- [x] Live MAIN, DEV and EXP publication.
- [x] Live retirement of diagnostic #519 and preservation of MFT #502.

## Acceptance evidence — 2026-12-16

| Gate | Exact revision or run |
| --- | --- |
| DEV candidate #520 | `2719c134ffbb1aee51825007a33f3441d038278f`; CI 49746826134, Pages 49746826125, candidate 49746826235 |
| Permanent DEV | `2cc3cd1f81292ae898d0343a82ce82adecae65c6`; ordinary 49747066781, independent 49747083545 |
| EXP compatibility #521 (Change 0198) | `ec38880d8774a1907f61a01ea5aa688cc37ccf17`; CI 49746964933, pilot 49746964883; merged `dc9c21a91863bb3752b3060b9729449b4935406d`, ordinary 49747185863 |
| MAIN promotion #522 | CI 49747199156, Pages 49747199076; merged `9067da469fe27716cb9c50bebe300e11ef5867a2` |
| Permanent MAIN | 49748469509, 65 CAD cases; CAD build and verification 118.29 s, total build pipeline 133.58 s (reported in #514) |
| Review closure #519 | Lifecycle 49748546528 and trusted reconciliation 49748567921 |
| Permanent renderers | MAIN 49749055367, DEV 49749059959, EXP 49749064601 |
| Trusted publication | 49749224936, 49749215936, 49749256316 |
| Final deployment | 49749423201, `e6d96cb9bd6590d416de5f78fc221d29535e6a6c` |

All listed runs completed successfully. The exact Git-tree comparison in #514 recorded 88 changed files for DEV, 18 for EXP and 88 for MAIN, with no sibling changes. Closing #519 removed its 44 files and changed only the two TEST index files outside its directory. MFT #502 retained subtree `768ddc39c13952f0708cd9391fcd63af83618fff` throughout.

A subsequent read-only Git-tree inspection confirmed 260 files under test/pr-502 (including the receipt), one current indexed review, and 315 legacy files outside the review and the two index files. At that checkpoint, the 14,601,507 legacy bytes remained untouched. Their later one-time retirement is recorded in Change 0195; it is not part of the closure proof. No CAD model or toolchain change was made. Active labor and elapsed work-block times for this follow-up are not inferred from run duration.

## Additional live regression — 2026-12-16

Diagnostic #524 used one existing Bolted Flange variant without changing accepted source or requirements. The first fixture changed only a temporary expected volume. The second fixture deliberately failed before generating geometry. Neither fixture was merged.

| Scenario | Exact candidate | CI | Trusted publisher | Successful deployment |
| --- | --- | --- | --- | --- |
| Verification fails; current preview | `ae7d61165f2fc5fe42aba9334134b03f25afa449` | 49755934678 | 49756211225 | 49756325736 |
| Generation fails; stale preview | `defe8f2f9f32f5ab03f23e05e30b9c0bf9e450fb` | 49756391468 | 49756667790 | 49756796779 |
| Close diagnostic | same head, unmerged | lifecycle 49757080846 | 49757104755 | 49757162643 |

Both CAD CI runs failed as intended and both read-only renderer jobs passed. The published plan and HTML distinguished current and earlier geometry, with exact source and run links. All four CAD artifact blobs and modes were identical between previews. Closing the diagnostic removed only 44 files in its review and changed the two index files. The MFT review subtree remained unchanged. Earlier multi-variant and drawing proof remains in #453; this diagnostic did not repeat it. Issues #453 and #465 were closed.
