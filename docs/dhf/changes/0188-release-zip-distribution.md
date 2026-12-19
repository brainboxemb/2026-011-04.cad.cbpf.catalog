# Change 0188 — Distribute a published model version as a permanent ZIP

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; real GitHub asset upload not demonstrated |
| Author | ChatGPT, at maintainer request |
| Decision | Use GitHub Releases for ZIP distribution; the release branch remains authoritative |
| Issue | [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision |  `b83b0de4136474cf7d9097b13d4b1c7dc74bb6b3` |
| Dependencies | Changes 0182–0187 |

## Objective

Provide durable downloadable ZIPs of already published model versions without repeating CAD generation.

## Previous situation and problem

The preview ZIP was a temporary Actions artifact. A published immutable package needed a permanent downloadable archive and a way to retry interrupted delivery.

## Implemented changes

The distribution helper finds the commit introducing the requested package, verifies the unchanged Git tree, file hashes and modes, and archives exactly that package. It creates a fixed owner/version tag and a draft GitHub Release, uploads without replacement, verifies the downloaded bytes and publishes. A confirmed owner-only MAIN recovery workflow can retry distribution independently of current CAD builds.

## Verification method

Use real local Git remotes with multiple versions and tampered trees, simulated GitHub Release service responses and tag collisions. Verify deterministic ZIPs, fixed tags, draft/upload/verify/publish sequence and identical retries. Inspect workflow authorization.

## Verification results

Original CI passed 204 tests, including ten distribution checks. Concurrent variant-export work caused a planning conflict; #510 transferred the identical tested code onto current DEV. Refreshed CI and both permanent DEV gates passed.

## Deviations and limitations

The GitHub Release service was simulated, not exercised by a live production upload. Tags, upload and publication are distinct remote operations; an interrupted request may leave a tag or draft. No actual stable model or GitHub Release was created.

## Conclusion and acceptance

Accepted via [#510](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/510) at DEV `db9e3001df49071b30ed443a9a4b44d03a49adc4`, included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). The archive and retry mechanisms were tested; live asset delivery remains to be demonstrated.

## Remaining work

Verify real upload and asset bytes after an owner-authorized release. Automatic delivery and ZIP navigation follow in Change 0190.

## Evidence

Original [#509](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/509) [49631845975](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49631845975), refreshed [49635621212](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49635621212), permanent [49635839772](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49635839772) and [49635860068](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49635860068).

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0188-release-zip-distribution.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Resolve the requested owner and stable version from the advertised release branch and locate the first commit that introduced that package. Reject a changed package tree. |
| R2 | Verify the manifest and all file hashes and modes, then archive the exact tracked package. Never rerun CAD or include unrelated versions. |
| R3 | Use a unique tag per owner and version, pointing to the introducing commit. Do not move an existing tag. |
| R4 | Create a draft GitHub Release, upload the ZIP without replacement, verify the downloaded bytes, then publish. Refuse mismatched existing assets. An identical retry is a no-op. |
| R5 | Only a confirmed owner dispatch on MAIN may distribute an existing release. This route cannot create a model package or modify source/build/release branches. |
| R6 | Retain prior releases and their assets; no production release is created during development tests. |

### Out of scope

Automatic dispatch after publication, Pages refresh and ZIP links, per-model license display, administrative branch protection. These follow after the distribution route is qualified.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Archive | R1, R2 | Real local Git remote, two versions, modified older tree and corrupt file | Exact immutable ZIP, identical bytes on retry, changed packages rejected |
| Distribution | R3, R4, R6 | Local Git tag remote and simulated GitHub Release service | Tag remains fixed; draft upload, verification and publish; identical retry; collision refused |
| Authorization | R5 | Workflow contract test | Manual owner-confirmed MAIN only; no ordinary CI trigger |
| Integration | R1–R6 | CI module tests; required permanent DEV checks | Existing behavior preserved; no live GitHub Release created |

### Rollout

1. Implement exact package retrieval and deterministic ZIP using the existing release helpers.
2. Add the GitHub Release distribution adapter and separate recovery workflow.
3. Test against local remotes and simulated service. Keep the actual GitHub write untested until a real authorized release is selected.
4. Integrate with normal DEV gates before MAIN promotion.

### Risks and rollback

Tag creation, asset upload and release publication are separate remote operations. A failed operation may leave a tag or draft. Retry the same version; never delete or replace accepted content. A published release with missing or changed assets is refused. Revert workflow code to disable new distribution without deleting packages.
