# Change 0158 — Publish a successful model build to TEST automatically

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; two live automatic reviews; 60 s target missed |
| Author | ChatGPT |
| Decision | Maintainer requested automatic model-to-TEST development on 12 December 2026. |
| Tracking | #439, #444, #445, #450; Star Knob #438 |
| Base (DEV) | `d023339f5948aa2104aa54a7da1cf0d13b706e0b` |
| Dependencies | Change 0151 (separate TEST workflow); existing build publisher and stable Pages renderer |

## Objective

Automatically publish the existing CAD output from a successful explicitly requested one-model DEV review, without manual owner dispatch or source promotion.

## Previous situation and problem

Star Knob could build quickly but required a manual TEST dispatch at each iteration. Earlier Pages/deployment alone took about 75 s, so the complete 60 s goal was not yet demonstrated.

## Implemented changes

Trigger the trusted MAIN publisher from successful same-repository CI completion with an explicit TEST artifact. Reuse exact run/attempt/PR/source and existing staging, ordering and scope checks. No candidate code executes in the writer, no second CAD build runs and ordinary/no-artifact CI is a no-op. Use branch-scoped concurrency. The historical rolling TEST site remains shared.

## Verification method

Test trigger, invalid and missing artifact refusal, trusted code and sibling scope preservation. After one authorized MAIN installation, publish two consecutive Star Knob output revisions and inspect source, files, model count and deployment timing.

## Verification results

| Measurement | First review | Second review |
| --- | ---: | ---: |
| CAD build and verification | 1.01 s | 1.12 s |
| Total build pipeline | 14.51 s | 13.30 s |
| End-to-end | 134 s | 130 s |

Both automatic deployments passed, each selecting only Star Knob. The second explicitly selected no software modules and added a 30,640-byte side image. TEST contained 52 public variants, with the other 51 directory identities matching DEV. MAIN, DEV and EXP trees matched their preceding generated commits. Final installation passed permanent MAIN 54/54 cases.

## Deviations and limitations

The 60 s target was missed by 74/70 s. The first end-to-end boundary starts at rerun update and the second at CI creation; these are not controlled equivalent measurements. CAD itself was roughly one second; the remainder is pipeline, workflow and publication overhead. The second revision adds a view, not changed physical geometry. No live ordinary no-artifact no-op was documented; the path has fixture tests. Generated HTML and deployment were checked, but independent public HTTP was unavailable.

## Conclusion and acceptance

Accepted via [#445](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/445) and MAIN [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450) at `59ae63141ead422b84b43157ddbee24fda987111`. Two automatic one-model reviews were demonstrated without a second CAD build. Functional delivery succeeded; performance goal did not.

## Remaining work

Measure publication components separately and address the dominant overhead rather than optimizing the one-second CAD operation. Later independent TEST reviews supersede this shared rolling layout.

## Evidence

Candidate [48979276117](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979276117), final [48979615901](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48979615901). MAIN [48980950886](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48980950886), Pages [48981204753](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981204753), deployment [48981269027](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981269027). First source `bf511b53be7cd3342b1a90062191c01874e083ab`, CI [48961996130](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961996130) attempt 2, artifact 16619134418, publication [48981025762](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981025762), Pages [48981080228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981080228), deployment [48981146712](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981146712), build `a36a3fc883fa8dd7f273d7b40728fe809a2ebac2`. Second source `4ec2736713414fae84fa6413854eec0f4598fc3a`, CI [48981404628](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981404628) attempt 1, artifact 16619885741, publication [48981459404](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981459404), Pages [48981515425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981515425), deployment [48981573924](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48981573924), build `5e968bb8a6301b5a393f75af657e94e696acb87d`. Issues #439 and #444.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0158-automatic-test-publication.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | A successful same-repository DEV PR CI run with an explicit TEST artifact must start publication without a manual dispatch. |
| R2 | A run without a TEST artifact must leave all generated scopes unchanged. |
| R3 | Failed, foreign, stale, closed, ambiguous or mismatched runs must not publish. |
| R4 | The publisher must run trusted MAIN code only; PR code is never executed by the write-enabled publisher. |
| R5 | Publication must use the exact completed artifact and change TEST only. Pages starts after successful publication. |
| R6 | The development cycle must not require a DEV or MAIN merge for each model edit, nor a second CAD build. |
| R7 | Demonstrate two consecutive Star Knob revisions on TEST; record the actual end-to-end time and selected model count. Target 60 s for a simple model, not an acceptance waiver. |

### Out of scope

No additional CAD pipeline, new test framework, model changes, MAIN optimization, change to model acceptance, or automatic source merges. Existing MAIN activation still follows the merge policy and requires authorization.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Trigger | R1, R3, R4 | Existing workflow tests inspect the event, branch, conclusion, repository and permissions. | Only successful same-repository PR CI completion reaches the trusted publisher. |
| Artifact selection | R1–R3 | Mock API results in the existing publication policy tests; cover absent, duplicate, stale and exact attempt artifacts. | No candidate skips; invalid candidate fails closed; exact candidate reaches existing validation. |
| Artifact and scope | R3–R5 | Run the existing staging and local Git publisher tests. | Missing or unsafe files rejected; MAIN, DEV and EXP remain unchanged. |
| Real review | R1, R5–R7 | After authorized installation on MAIN, rerun Star Knob CI and then repeat after one design revision. Inspect TEST provenance, model count and Pages result. | Correct revision appears after each successful one-model build; no second CAD build; record elapsed time. |

### Rollout

1. Reserve this change and adapt the existing draft #445.
2. Run the existing publication, CI, build and Pages module tests without selecting CAD models.
3. Review the exact draft; use normal DEV integration and permanent checks.
4. Promote the trusted workflow through the authorized MAIN process once.
5. Exercise Star Knob #438 twice, without subsequent source promotions.

### Risks and rollback

A workflow completion trigger can be privileged. Keep candidate checkout read-only, run only MAIN policy, require exact current PR and artifact identity, and retain all existing staging and publication guards. A duplicate or missing artifact must not change TEST. Use a separate concurrency group per source branch so an ordinary CI run cannot displace another branch's queued TEST review. The existing publisher still checks the global review order on each Git write. Revert the trigger and policy through the normal source integration procedure if live publication fails; do not rewrite generated MAIN or DEV output.
