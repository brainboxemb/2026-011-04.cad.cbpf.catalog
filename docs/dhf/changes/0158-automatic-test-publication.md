# Change 0158 — Publish a successful model build to TEST automatically

| Field | Value |
| --- | --- |
| Status | Installed on MAIN (#450); two automatic TEST reviews passed; 60 s target not met |
| Author | ChatGPT |
| Decision | Maintainer requested automatic model-to-TEST development on 12 December 2026. |
| Tracking | #439, #444, #445, #450; Star Knob #438 |
| Base (DEV) | `d023339f5948aa2104aa54a7da1cf0d13b706e0b` |
| Dependencies | Change 0151 (separate TEST workflow); existing build publisher and stable Pages renderer |

## Summary

A developer should be able to change one model and view its result on TEST without asking the owner to publish it. A successful CI run with an explicit TEST request will start the existing publisher automatically. The publisher will use the completed model output, not rebuild the catalog. Changes to MAIN promotion are deferred.

## Problem

Before this change, the Star Knob PR built its model successfully but TEST required a manual owner dispatch. This interrupts each design iteration. The CAD build itself is already fast (the initial run took 14.41 s for the build pipeline).

## Behaviour

| Today | Intended |
| --- | --- |
| Developer requests TEST in build.yml; CI uploads output. | Unchanged. |
| Owner enters PR number, run, attempt and source SHA manually. | A completed successful CI run supplies these automatically. |
| TEST publishes existing model output and starts Pages. | Unchanged; no extra CAD build. |
| Failed or ordinary CI runs do not publish. | Unchanged. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | A successful same-repository DEV PR CI run with an explicit TEST artifact must start publication without a manual dispatch. |
| R2 | A run without a TEST artifact must leave all generated scopes unchanged. |
| R3 | Failed, foreign, stale, closed, ambiguous or mismatched runs must not publish. |
| R4 | The publisher must run trusted MAIN code only; PR code is never executed by the write-enabled publisher. |
| R5 | Publication must use the exact completed artifact and change TEST only. Pages starts after successful publication. |
| R6 | The development cycle must not require a DEV or MAIN merge for each model edit, nor a second CAD build. |
| R7 | Demonstrate two consecutive Star Knob revisions on TEST; record the actual end-to-end time and selected model count. Target 60 s for a simple model, not an acceptance waiver. |

## Out of scope

No additional CAD pipeline, new test framework, model changes, MAIN optimization, change to model acceptance, or automatic source merges. Existing MAIN activation still follows the merge policy and requires authorization.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Trigger | R1, R3, R4 | Existing workflow tests inspect the event, branch, conclusion, repository and permissions. | Only successful same-repository PR CI completion reaches the trusted publisher. |
| Artifact selection | R1–R3 | Mock API results in the existing publication policy tests; cover absent, duplicate, stale and exact attempt artifacts. | No candidate skips; invalid candidate fails closed; exact candidate reaches existing validation. |
| Artifact and scope | R3–R5 | Run the existing staging and local Git publisher tests. | Missing or unsafe files rejected; MAIN, DEV and EXP remain unchanged. |
| Real review | R1, R5–R7 | After authorized installation on MAIN, rerun Star Knob CI and then repeat after one design revision. Inspect TEST provenance, model count and Pages result. | Correct revision appears after each successful one-model build; no second CAD build; record elapsed time. |

The first implemented candidate (`fd3fc6d7002be24e17e9a1272e98854d3707aa29`)
passed CI run 48979276117 (547 tests discovered, one skipped, zero CAD models).
The five TEST publication tests took 0.152 s; read-only Pages run 48979276067
passed. These tests do not establish that the default-branch workflow has run.

Existing Pages publication and deployment are separate from CAD. In prior
DEV runs 48976652130 and 48976726369 they took 51 s and 26 s respectively
(approximately 75 s from Pages start to live deployment). The 60 s target is
therefore not demonstrated; measure the live TEST path before changing Pages.

## Live results — 12 December 2026

The trusted workflow is installed at MAIN `59ae63141ead422b84b43157ddbee24fda987111`
through #450. DEV #445 and all required promotion checks passed. Permanent
MAIN CI 48980950886 passed 54/54; Pages 48981204753 and deployment 48981269027
passed.

| Review | First: original blank | Second: add side view |
| --- | --- | --- |
| Source | `bf511b53be7cd3342b1a90062191c01874e083ab` | `4ec2736713414fae84fa6413854eec0f4598fc3a` |
| CI run and attempt | 48961996130, 2 | 48981404628, 1 |
| Artifact | 16619134418 | 16619885741 |
| Automatic TEST run | 48981025762 | 48981459404 |
| Generated commit | `a36a3fc883fa8dd7f273d7b40728fe809a2ebac2` | `5e968bb8a6301b5a393f75af657e94e696acb87d` |
| Pages run | 48981080228 | 48981515425 |
| Deployment | 48981146712 | 48981573924 |
| CAD build and verification | 1.01 s | 1.12 s |
| Build pipeline | 14.51 s | 13.30 s |
| End-to-end | 134 s from rerun update to deployment completion | 130 s from CI creation to deployment completion |

Both builds selected only Star Knob. The second explicitly selected no
software modules. Its added 30,640-byte side.png appears in the published
HTML with the new source SHA and caption. The physical geometry, parameters
and verification limits remained unchanged. This demonstrates a changed
model output, not a second geometry design stage. The initial stale draft
branch conflicted with DEV; reconciling its model-only changes with current
DEV restored automatic CI without changing permanent source.

For each TEST generated commit, compare the MAIN, DEV and EXP subtree object
IDs with its parent: all three match. The second TEST scope contains 52
public variants; the other 51 model directory object IDs match DEV exactly.
GitHub Pages deployment reports success for both revisions; the generated
HTML and provenance were checked directly. A separate public HTTP request
was unavailable in this session.

R1, R4–R6: demonstrated by the live runs and existing workflow tests.
R3: tested by the existing refusal tests. R2: the no-artifact path is covered
by unit tests; record a live ordinary CI no-op separately. R7: two source
revisions published; the 60 s performance target is missed. Do not claim
that TEST renders incrementally or that concurrent reviews are separate sites.

## Rollout

1. Reserve this change and adapt the existing draft #445.
2. Run the existing publication, CI, build and Pages module tests without selecting CAD models.
3. Review the exact draft; use normal DEV integration and permanent checks.
4. Promote the trusted workflow through the authorized MAIN process once.
5. Exercise Star Knob #438 twice, without subsequent source promotions.

## Risks and rollback

A workflow completion trigger can be privileged. Keep candidate checkout read-only, run only MAIN policy, require exact current PR and artifact identity, and retain all existing staging and publication guards. A duplicate or missing artifact must not change TEST. Use a separate concurrency group per source branch so an ordinary CI run cannot displace another branch's queued TEST review. The existing publisher still checks the global review order on each Git write. Revert the trigger and policy through the normal source integration procedure if live publication fails; do not rewrite generated MAIN or DEV output.

## Open questions

- [x] Measure actual TEST and Pages publication duration.
- [x] Confirm two live model output revisions with exact source and run provenance.
- [ ] Record a live ordinary CI no-op without a TEST artifact.
- [ ] Decide whether further publication speed work is justified. No CAD optimization is indicated by these measurements.
