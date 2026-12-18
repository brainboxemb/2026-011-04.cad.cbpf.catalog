# Change 0213 — Publish the TEST preview and index together

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; atomic TEST publication demonstrated |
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
- [x] Permanent acceptance and measured TEST deployment effect.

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

MAIN promotion #564 and the live TEST measurement are now accepted. See the evidence below.

## Permanent MAIN acceptance

Promotion #564 ran all 755 software tests and all 82 full CAD cases.
Run 50286960681 took 300.39 s for CAD and 314.37 s for the pipeline.
The current conservative proof reuse rule did not allow the Pages-only
diff. No CAD acceptance requirement was removed. The merge workflow
integrated source `7746a6e7bda0a392f1be9338bc57b9246633d267`.
Permanent MAIN 50288079020 passed all 82 baseline cases in 175.79 s
(CAD), 187.97 s (pipeline), and retained the exact full proof.
Build `a62b715cd96cc46a00fda738709429fcc2888f8d` preserves DEV and EXP.
Renderer 50288853109, writer 50288960225 and deployment 50289016036
passed; the website receipt names the correct source and build.

## Live TEST acceptance

Refresh the existing MFT review #537 without changing any of its 25
model-local files. Review source
`425baea1ffaf15ea088d27a2ac6797f5817665d5` passed all nine cases
in 50289403647 (30.66 s CAD, 45.04 s pipeline).
The trusted MAIN writer 50289611173 installed the package and both
index files in the single commit
`0ff0c577c75284e2374600fe9e908cc5343a5975`.
Its direct parent is `b3672a3c89d5e9fe5d023f5a822980cf7578168b`.
All permanent website tree entries have identical object IDs.
The index and receipt both name the exact current source and artifact
17223701476. The publish job passed; its reconcile job was skipped.
Deployment 50289683877 passed.

| Measurement | Previous MFT review | Current MFT review |
| --- | ---: | ---: |
| Package and index commits after CAD | 2 | 1 |
| Deployments triggered by those commits | 2 | 1 |
| CAD build pipeline | 45.73 s | 45.04 s |
| Trusted publication command | about 19.55 s | 16.81 s |
| Workflow creation to final TEST deployment | 179 s | 139 s |

The 40 s observed end-to-end difference includes runner scheduling,
transfer and deployment differences. It is not a controlled estimate
of the change's individual effect.

The independent lifecycle notification still marks an old preview
stale when the PR head changes. In this sample it published only the
two index files in `b3672a3c89d5e9fe5d023f5a822980cf7578168b`,
with deployment 50289497495 before the new package. This is expected
and not the redundant post-package reconciliation eliminated by 0213.
Retain stale preview visibility and closure/periodic cleanup.
There was no additional index-only commit after the package.
Physical MFT fit and review acceptance remain open.
