# Change 0184 — Append explicitly selected model versions to the release branch

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; append-only local Git publication tested |
| Author | ChatGPT, at maintainer request |
| Decision | Transfer the proven EXP publisher to stable model packages and test it with a private local Git remote |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `d4369c723d7df7ede0beef248a27bf36e5fc34a5` |
| Dependencies | Changes 0181–0183; permanent DEV acceptance of 0183 required before integration |

## Objective

Preserve each explicitly selected stable model version on a dedicated append-only release branch.

## Previous situation and problem

The preview archive was temporary and the EXP publisher targeted an experimental destination. Stable packages need durable history that survives normal builds and concurrent requests.

## Implemented changes

The stable writer validates the numeric version and exact canonical MAIN package, checks freshness, and uses a separate Git index with one explicit non-forced push. An initial commit has no parent; subsequent versions append to the existing release tip. It checks all previous manifests and file hashes, rejects collisions and divergent writes, and makes an identical retry a no-op.

## Verification method

Use real disposable bare Git remotes for first publication, subsequent version, identical retry, collision, modified old files, wrong destination, stale source/build, mirrored remote and concurrent tip movement. Check that the input checkout and sibling refs do not change.

## Verification results

The original candidate passed 337 build and 191 CI tests, including eight stable publisher tests. Its final CI passed. Shared planning changes caused a merge conflict, so #504 transferred the identical implementation onto the accepted DEV base. Refreshed CI and both permanent DEV gates passed.

## Deviations and limitations

All test writes were to local remotes. The initial #499 was closed without merging; no live production branch was created by this delivery. Repository rulesets were empty at inspection and classic branch protection was inaccessible (403); Git fast-forward protection is not a substitute for administrative access control.

## Conclusion and acceptance

Accepted via [#504](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/504) at DEV `e2918d3359779a3c38b61b4fc4858ed2be3652f2` and included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). The tested writer preserves prior versions; the actual production workflow is Change 0186.

## Remaining work

Confirm administrative protection and actual model/version authorization before first production use.

## Evidence

[#499](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/499) candidate `56f54a63c077b170780243f317ca76b40ba1a1fa`: [49592788635](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49592788635), final [49593128900](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49593128900). Refreshed [49628083360](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49628083360); permanent [49628310399](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49628310399) and [49628333994](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49628333994).

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0184-production-release-publisher.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Validate the requested numeric version and exact MAIN source/build pair before assembly. Stable candidate metadata must distinguish it from EXP. |
| R2 | Accept only the canonical current MAIN publication; recheck source and output immediately before a write. No automatic release on ordinary builds. |
| R3 | Create a parentless initial release commit or append to the current release tip using a separate Git index and a single non-forced explicit refspec. |
| R4 | Retain all previous package trees. Refuse an existing different version, an unrelated release tree, a mirrored remote or concurrent ref movement. An identical request is a no-op. |
| R5 | Leave the input checkout and all other remote refs unchanged. |

### Out of scope

Live production workflow, production branch creation on GitHub, approval of redistribution rights, ruleset administration, website integration, model and pin changes.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Package | R1, R2 | Complete synthetic MAIN proof plus stale source/build witnesses | Valid stable version; stale or mismatched inputs reject |
| Local remote | R3–R5 | Real Git bare remote, two versions, repeat and collision | Orphan first commit, append-only next commit, exact earlier tree, unchanged siblings, identical retry |
| Negative destinations | R4 | Unrelated release branch, mirror configuration, concurrent change simulation | No publication |
| PR and DEV | R1–R5 | Existing build and CI module suites; permanent DEV catalog gates | All required checks pass |

### Rollout

1. Transfer the reviewed EXP Git writer without its experimental request mechanism.
2. Reuse the MAIN package and automatic identity validators. Test only with local remotes.
3. Review exact PR and permanent DEV checks before acceptance.
4. Decide authorization and branch rules before adding a workflow with write permission.

### Risks and rollback

Production writes are deliberately not wired to Actions. A normal push cannot overwrite a concurrent divergent release commit. Remote branch protection must separately block unauthorized manual writes and deletions. Revert the candidate through the normal source integration path if checks fail.
