# Change 0188 — Distribute a published model version as a permanent ZIP

| Field | Value |
| --- | --- |
| Status | Tested; refreshed integration pending |
| Author | ChatGPT, at maintainer request |
| Decision | Use GitHub Releases for ZIP distribution; the release branch remains authoritative |
| Issue | [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision |  `b83b0de4136474cf7d9097b13d4b1c7dc74bb6b3` |
| Dependencies | Changes 0182–0187 |

## Summary

Generate a ZIP from a published model package, not from a new CAD build. Attach it to a model-specific GitHub Release. An interrupted upload can be retried without modifying the model version.

## Problem

The existing preview ZIP is a temporary workflow artifact. A published model needs a durable download that contains the exact released source and CAD files.

## Behaviour

| Current | Intended |
| --- | --- |
| Temporary preview ZIP | Durable ZIP attached to a GitHub Release |
| Git package only | Same package as a deterministic ZIP |
| No recovery route | Explicit distribution retry independent of current MAIN build |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Resolve the requested owner and stable version from the advertised release branch and locate the first commit that introduced that package. Reject a changed package tree. |
| R2 | Verify the manifest and all file hashes and modes, then archive the exact tracked package. Never rerun CAD or include unrelated versions. |
| R3 | Use a unique tag per owner and version, pointing to the introducing commit. Do not move an existing tag. |
| R4 | Create a draft GitHub Release, upload the ZIP without replacement, verify the downloaded bytes, then publish. Refuse mismatched existing assets. An identical retry is a no-op. |
| R5 | Only a confirmed owner dispatch on MAIN may distribute an existing release. This route cannot create a model package or modify source/build/release branches. |
| R6 | Retain prior releases and their assets; no production release is created during development tests. |

## Out of scope

Automatic dispatch after publication, Pages refresh and ZIP links, per-model license display, administrative branch protection. These follow after the distribution route is qualified.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Archive | R1, R2 | Real local Git remote, two versions, modified older tree and corrupt file | Exact immutable ZIP, identical bytes on retry, changed packages rejected |
| Distribution | R3, R4, R6 | Local Git tag remote and simulated GitHub Release service | Tag remains fixed; draft upload, verification and publish; identical retry; collision refused |
| Authorization | R5 | Workflow contract test | Manual owner-confirmed MAIN only; no ordinary CI trigger |
| Integration | R1–R6 | CI module tests; required permanent DEV checks | Existing behavior preserved; no live GitHub Release created |

## Rollout

1. Implement exact package retrieval and deterministic ZIP using the existing release helpers.
2. Add the GitHub Release distribution adapter and separate recovery workflow.
3. Test against local remotes and simulated service. Keep the actual GitHub write untested until a real authorized release is selected.
4. Integrate with normal DEV gates before MAIN promotion.

## Risks and rollback

Tag creation, asset upload and release publication are separate remote operations. A failed operation may leave a tag or draft. Retry the same version; never delete or replace accepted content. A published release with missing or changed assets is refused. Revert workflow code to disable new distribution without deleting packages.

## Open questions

- [ ] Connect automatic distribution and Pages refresh to the confirmed publication workflow.
- [ ] Verify actual GitHub Release service behavior with the first authorized production model.
- [ ] Add license presentation and ZIP navigation.

## Evidence

Exact original PR #509 CI 49631845975 passed 204 tests, including ten distribution checks. The permanent checks of Changes 0186 and 0187 also passed (49630411677 and 49631206626). Change 0189 (#508) advanced DEV before merge and conflicted in planning and CI documentation. Refresh the identical implementation onto the new DEV base, including variant-specific export configuration. Repeat exact module checks. No live GitHub Release write has occurred.
