# Change 0213 — Publish the TEST preview and index together

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; MAIN promotion and production TEST measurement open |
| Author | ChatGPT, at maintainer request |
| Decision | One staged Git transaction for a TEST package and index |
| Issue | [#561](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/561) |
| Base revision | `38bc46e18e8f2ceb599feea11ed5aa7be1a9458a` |
| Dependencies | Changes 0205, 0207, 0208 and existing TEST lifecycle |

## Summary

The trusted writer currently pushes a TEST preview and then pushes its
index separately. This triggers two deployments. Stage and verify both
updates in the same checkout and publish one commit.

## Problem

The MFT preview for PR 537 completed all nine CAD cases in 45.73 s
including the build pipeline. Trusted publication 50277069167 pushed
the static package at 10:33:52 UTC, then fetched the generated branch
again and pushed the TEST index. The first deployment was cancelled.
The second deployment finished at 10:34:24 UTC.

## Behaviour

| Current | Proposed |
| --- | --- |
| Two disposable Git checkouts | One disposable checkout for package and index |
| Two commits and pushes when both change | One commit and push |
| Index reconciliation follows publication | Same reconciliation, staged before push |
| Independent lifecycle and periodic repair | Unchanged |
| Index failure may leave a published package | Reject the combined update without a partial push |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | A valid TEST package and its current index must appear in one commit, directly descending from the previous generated tip. |
| R2 | Reuse the existing receipt ownership and staged byte checks; only the authorized review, two index files and receipt-owned closed reviews may change. |
| R3 | Check metadata freshness for every observed review before pushing. If a reviewed PR changes, retry from the current tip. Never remove the review being published. |
| R4 | Retain exact artifact authorization, source freshness, publication ordering and non-forced push with bounded retry. |
| R5 | Leave permanent writers, independent lifecycle cleanup and periodic repair operational. |
| R6 | Identical repeated publication must not create another commit. |
| R7 | Record live commit count, deployment count and timings on a TEST review after MAIN acceptance. |

## Out of scope

No new workflow, artifact format, publisher, CAD code, source branch rule
or verification limit. Do not remove lifecycle notifications.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R2, R6 | Existing real local bare Git fixture; publish package with other open and closed reviews | One push and one direct child; exact static package, index current, only authorized closed review removed; retry identical package makes no push |
| R2, R3 | Invalid metadata and current review closure controls | No write; reopened sibling is retained after retry |
| R4 | Existing wrong-source, old-attempt and racing-push tests; combined TEST/DEV race | No unauthorized write; competing DEV update retained |
| R5 | All existing Pages and lifecycle tests; trusted caller unit check | Permanent paths unchanged, no second reconciliation after TEST install |
| R7 | Normal DEV and MAIN acceptance, then exact TEST receipt and Git parent/deployment review | One package/index commit; timing reported without guaranteed reduction |

## Rollout

1. Reserve this record. Extract the existing Git index staging into a
   shared helper used by both publication paths.
2. Run focused Pages tests, including actual Git transactions.
3. Keep the candidate separate until Changes 0211 and 0212 are accepted.
4. Integrate and promote through the existing gates.
5. Verify an actual TEST package and its index in MAIN production.

## Risks and rollback

Malformed unrelated review metadata will now block both updates.
This deliberately avoids publishing a partial result. Periodic repair
remains independent. A concurrent closure or source change must not
allow an outdated index or package to be pushed. Restore the preceding
writer through normal integration if these conditions fail.

## Evidence

Run 50277069167 produced commits
`d976ff53ecc2cdd8d182730fec1947f02ab4584e` and
`8d7d6e053873627ac9e498b98becbbbaf1ee2359`.
Deployment 50277142417 was cancelled; 50277153490 passed.
The generated tree contains approximately 43.73 MB of logical files,
not measured network traffic. The second reconciliation fetched the
tip in 1.06 s and rechecked in 0.23 s. A body-only PR metadata edit
also triggered an unchanged index reconciliation in run 50276840946.
Avoid unnecessary metadata edits and group coherent branch updates;
do not change the lifecycle triggers in this change.

## Open questions

- [x] Candidate real Git tests.
- [ ] Permanent acceptance and measured TEST deployment effect.

## DEV acceptance checkpoint

Candidate #562 passed 143 Pages tests in 50278678821, including real
Git tests for atomic publication, idempotence, a closed target, invalid
metadata, a reopened sibling and a competing DEV push. Independent
Pages checks also passed.

The merge workflow integrated DEV at
`40635ab4f41e68a708b2d28a8f512575d16dc8c8`.
Ordinary DEV 50284888764 and independent selected verification
50284944926 each passed 143 Pages tests. Neither selected CAD models,
because the changed module has self-only impact. The earlier complete
CAD evidence remains associated with its original source.
DEV renderer 50284983609, trusted writer 50285102521 and deployment
50285164003 passed. The published DEV receipt distinguishes renderer
`40635ab4f41e68a708b2d28a8f512575d16dc8c8` from CAD source
`38bc46e18e8f2ceb599feea11ed5aa7be1a9458a`.

MAIN promotion #564 is open. The live TEST measurement remains open;
DEV acceptance does not activate the trusted MAIN writer.
