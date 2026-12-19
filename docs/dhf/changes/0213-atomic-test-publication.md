# Change 0213 — Publish the TEST preview and index together

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; atomic TEST publication demonstrated |
| Author | ChatGPT, at maintainer request |
| Decision | One staged Git transaction for a TEST package and index |
| Issue | [#561](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/561) |
| Base revision | `38bc46e18e8f2ceb599feea11ed5aa7be1a9458a` |
| Dependencies | Changes 0205, 0207, 0208 and existing TEST lifecycle |

## Objective

Publish a TEST review and its index in one Git commit so that one completed package does not trigger two deployments.

## Previous situation and problem

The MFT review #537 previously pushed its static package and then fetched the website again to update the TEST index. The first deployment was cancelled; the second completed. A failed second update could leave a package without a current index.

## Implemented changes

The existing publisher stages the package and index together using shared index logic. It checks metadata freshness and receipt ownership before one ordinary push, preserves permanent scopes and retries competing updates. Independent stale-preview notifications and periodic cleanup remain operational.

## Verification method

Test real Git publication with open and closed reviews, invalid metadata, reopened siblings, competing DEV writes and repeated identical packages. Verify one direct-child commit, exact file bytes, correct index and unchanged sibling trees. Observe a live MFT review on MAIN.

## Verification results

| Measurement | Previous MFT review | Updated MFT review |
| --- | ---: | ---: |
| Package and index commits after CAD | 2 | 1 |
| Deployments from those commits | 2 | 1 |
| CAD build pipeline | 45.73 s | 45.04 s |
| Trusted publication command | about 19.55 s | 16.81 s |
| Workflow creation to final deployment | 179 s | 139 s |

All 143 candidate Pages tests passed. Permanent DEV selected Pages tests and zero CAD models. MAIN promotion and permanent MAIN passed. The live MFT publication contained the package and both index files in one commit; permanent website trees were unchanged.

## Deviations and limitations

The observed 40 s end-to-end difference includes runner, transfer and deployment variation. A separate lifecycle notification marked the previous preview stale before the new package, as intended. It is not the redundant reconciliation eliminated by this change. Malformed unrelated review metadata blocks the combined update rather than allowing a partial write.

## Conclusion and acceptance

Accepted on DEV and MAIN via #562 and #564. The one-commit and one-deployment objective was demonstrated on an actual MFT review. Physical MFT fit was outside scope.

## Remaining work

Retain independent lifecycle cleanup. The Pages-only promotion still rebuilt 82 CAD cases; address that separate selection issue in Change 0215.

## Evidence

Before: [50277069167](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50277069167); deployments [50277142417](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50277142417) cancelled and [50277153490](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50277153490) passed. Candidate [50278678821](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50278678821). DEV [50284888764](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50284888764) / [50284944926](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50284944926); MAIN promotion [50286960681](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50286960681) (300.39 s CAD); permanent MAIN [50288079020](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50288079020) (175.79 s CAD). Live TEST [50289403647](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50289403647); publisher [50289611173](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50289611173); deployment [50289683877](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50289683877). Combined commit `0ff0c577c75284e2374600fe9e908cc5343a5975`.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0213-atomic-test-publication.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | A valid TEST package and its current index must appear in one commit, directly descending from the previous generated tip. |
| R2 | Reuse the existing receipt ownership and staged byte checks; only the authorized review, two index files and receipt-owned closed reviews may change. |
| R3 | Check metadata freshness for every observed review before pushing. If a reviewed PR changes, retry from the current tip. Never remove the review being published. |
| R4 | Retain exact artifact authorization, source freshness, publication ordering and non-forced push with bounded retry. |
| R5 | Leave permanent writers, independent lifecycle cleanup and periodic repair operational. |
| R6 | Identical repeated publication must not create another commit. |
| R7 | Record live commit count, deployment count and timings on a TEST review after MAIN acceptance. |


### Out of scope

No new workflow, artifact format, publisher, CAD code, source branch rule
or verification limit. Do not remove lifecycle notifications.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R2, R6 | Existing real local bare Git fixture; publish package with other open and closed reviews | One push and one direct child; exact static package, index current, only authorized closed review removed; retry identical package makes no push |
| R2, R3 | Invalid metadata and current review closure controls | No write; reopened sibling is retained after retry |
| R4 | Existing wrong-source, old-attempt and racing-push tests; combined TEST/DEV race | No unauthorized write; competing DEV update retained |
| R5 | All existing Pages and lifecycle tests; trusted caller unit check | Permanent paths unchanged, no second reconciliation after TEST install |
| R7 | Normal DEV and MAIN acceptance, then exact TEST receipt and Git parent/deployment review | One package/index commit; timing reported without guaranteed reduction |


### Risks and rollback

Malformed unrelated review metadata will now block both updates.
This deliberately avoids publishing a partial result. Periodic repair
remains independent. A concurrent closure or source change must not
allow an outdated index or package to be pushed. Restore the preceding
writer through normal integration if these conditions fail.
