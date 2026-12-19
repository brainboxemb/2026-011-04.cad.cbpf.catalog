# Change 0197 — Restore Pages delivery and review retirement

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; live delivery and review retirement demonstrated |
| Author | ChatGPT, at maintainer request |
| Decision | Keep renderers independent; restore reliable trusted delivery |
| Issue | [#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514) |
| Base revision | `c81644240c3c788fe502f53caae4b1282850fba8` |
| Dependencies | Changes 0194–0196; MAIN promotion #513 |

## Objective

Restore automatic website delivery for all three permanent environments and automatic removal of closed TEST reviews. Preserve the independent renderer architecture and the trusted publisher's authorization checks.

## Previous situation and problem

After the initial cutover in Change 0195, two independent TEST previews deployed successfully. Permanent renderers also completed, but their downstream publication workflows did not start. Closing diagnostic review #519 produced a startup failure in the pull_request_target lifecycle workflow. A successful renderer therefore did not guarantee a current website.

## Implemented changes

A separate notification job explicitly requests the MAIN publisher after rendering. The notification job does not check out source; the renderer remains read-only. The publisher waits for the exact producer run to finish and then applies its existing source, attempt, archive and destination checks.

A read-only pull_request workflow replaces the failing lifecycle trigger. The trusted MAIN reconciliation checks the current PR inventory before retiring a review. A change to the publisher workflow also starts all three permanent renderers once. Ordinary builds continue to start only their own renderer.

The compatible producer notification was delivered separately to EXP through Change 0198.

## Verification method

Exercise pending and completed producer runs, changed attempts, timeouts, unauthorized packages and duplicate notifications. Check workflow permissions and ensure the writer never executes candidate code. After promotion, observe all permanent renderers, publishers and deployment; compare each changed scope with its siblings.

Close a real diagnostic review without merging it. Confirm that only its directory and the TEST index change. Also use deliberately failing Bolted Flange fixtures to distinguish failed verification with current geometry from failed generation with earlier geometry.

## Verification results

| Check | Recorded result |
| --- | --- |
| MAIN, DEV and EXP render and publish | All three succeeded; final website deployment succeeded. |
| Scope isolation | DEV changed 88 files, EXP 18 and MAIN 88; no sibling changes. |
| Closing diagnostic #519 | Removed its 44 review files and changed only two TEST index files. |
| MFT review #502 | Its subtree remained unchanged. |
| Diagnostic #524: verification failure | CAD CI failed as intended; renderer and publication succeeded with current geometry. |
| Diagnostic #524: generation failure | CAD CI failed as intended; renderer and publication succeeded with earlier geometry and its original source. All four CAD artifact blobs and modes matched the preceding preview. |
| Closing diagnostic #524 | Removed only its 44 files and changed the two index files. Neither diagnostic fixture was merged. |

The permanent MAIN build covered 65 CAD cases. The recorded CAD build and verification time was 118.29 s; the total build pipeline time was 133.58 s. These are one build's measurements, not a publication performance comparison.

## Deviations and limitations

The precise cause of the missing permanent completion events was not established. Explicit notification avoids relying on the earlier event chain. The closure startup failure was consistent with GitHub's documented restriction on pull_request_target. No controlled timing comparison or long-term reliability rate was established.

The initial retirement check deliberately retained 315 unrelated legacy TEST files (14,601,507 bytes). Change 0195 records their later one-time removal. The #524 diagnostic did not repeat the earlier multi-variant and drawing proof in #453.

## Conclusion and acceptance

The delivery repair was accepted on DEV and MAIN on 16 December 2026, with a compatible EXP implementation. Actual website publication and closed-review retirement were demonstrated. The repair restored delivery without changing CAD models, toolchain or release contracts. Issues #453 and #465 were subsequently closed.

## Remaining work

Retain duplicate-notification, stale-attempt, scope-isolation and closure regression checks. Keep MFT visual acceptance separate. Measure publication reliability and elapsed delivery time across equivalent future runs if a performance claim is required.

## Evidence

| Gate | Exact revision or run |
| --- | --- |
| DEV candidate [#520](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/520) | `2719c134ffbb1aee51825007a33f3441d038278f`; CI 49746826134, Pages 49746826125, candidate 49746826235 |
| Permanent DEV | `2cc3cd1f81292ae898d0343a82ce82adecae65c6`; ordinary 49747066781, independent 49747083545 |
| EXP compatibility [#521](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/521) | `ec38880d8774a1907f61a01ea5aa688cc37ccf17`; CI 49746964933, pilot 49746964883; merged `dc9c21a91863bb3752b3060b9729449b4935406d`, ordinary 49747185863 |
| MAIN promotion [#522](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/522) | CI 49747199156, Pages 49747199076; merged `9067da469fe27716cb9c50bebe300e11ef5867a2` |
| Permanent MAIN | [49748469509](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49748469509) |
| Review closure #519 | Lifecycle 49748546528; [49748567921](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49748567921) |
| Permanent renderers | MAIN 49749055367, DEV 49749059959, EXP 49749064601 |
| Trusted publication | 49749224936, 49749215936, 49749256316 |
| Final deployment | [49749423201](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49749423201), `e6d96cb9bd6590d416de5f78fc221d29535e6a6c` |

| Diagnostic #524 scenario | Candidate | CAD CI | Publisher | Deployment |
| --- | --- | --- | --- | --- |
| Failed verification | `ae7d61165f2fc5fe42aba9334134b03f25afa449` | [49755934678](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49755934678) | 49756211225 | 49756325736 |
| Failed generation | `defe8f2f9f32f5ab03f23e05e30b9c0bf9e450fb` | [49756391468](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49756391468) | 49756667790 | 49756796779 |
| Closed unmerged | same head | lifecycle 49757080846 | [49757104755](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49757104755) | 49757162643 |

The detailed Git-tree comparison and timings are recorded in [#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514). MFT #502 retained subtree `768ddc39c13952f0708cd9391fcd63af83618fff`. GitHub event restriction: https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/a2dfc480677b2be16afe1ef1c38e9cd2f3ca0a15/docs/dhf/changes/0197-pages-delivery-repair.md) preserves the complete historical evidence and chronology. Selected PR and run metadata were checked during this retrospective; detailed historical measurements and tree comparisons are retained from the original records. No historical tests were rerun.

## Original acceptance contract

The following requirements, test expectations and rollout controls are preserved from the original proposal. They describe the original contract, not outstanding work.

### Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Permanent render jobs must remain read-only. Only a separate no-checkout notification job may request publication. | Inspect workflow permissions, route and exact run/attempt/source inputs. |
| R2 | A notification may arrive before the producer finishes. | Simulate in-progress then complete, changed attempt and timeout. Only the exact completed run reaches existing authorization. |
| R3 | MAIN must independently authorize every package, including bot dispatches. | Existing artifact, source and route refusal tests pass. No candidate code executes in the writer. |
| R4 | Retire closed reviews without relying on pull_request_target. | Check read-only notifier and MAIN reconciliation routing. Live closure must remove only the diagnostic preview and its index entry. |
| R5 | Bootstrap all permanent renderers when the publisher workflow changes. | Compare the publisher marker on MAIN and its first parent; unchanged marker dispatches only MAIN. |
| R6 | Preserve the verified MFT package and all unrelated files. | Compare Git blobs before and after each live publication and retirement. |

### Out of scope

No CAD model, dependency, qualification or release changes. No change to repository event security settings. Do not remove historical rolling TEST files until replacement is verified. Do not delete unmerged source work.

### Rollout

1. Reserve this change and implement the DEV notification, receiver and lifecycle tests.
2. Transfer the compatible producer notification to EXP independently.
3. Accept through ordinary DEV verification and MAIN promotion.
4. Verify permanent publications and diagnostic closure against the real Git tree and deployment.

### Risks and rollback

Duplicate notifications must be harmless: existing receipt ordering and Git freshness checks remain authoritative. Reject a moved attempt or incomplete run. The trusted publisher never executes the notifier or producer checkout. If notifications fail, retain the last published scopes and use the explicit owner recovery route. Revert the repair through normal merge policy; never force-push generated branches.
