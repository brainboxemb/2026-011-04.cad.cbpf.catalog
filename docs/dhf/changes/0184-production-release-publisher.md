# Change 0184 — Append explicitly selected model versions to the release branch

| Field | Value |
| --- | --- |
| Status | Local Git publisher qualified; integration pending; no production workflow enabled |
| Author | ChatGPT, at maintainer request |
| Decision | Transfer the proven EXP publisher to stable model packages and test it with a private local Git remote |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `d4369c723d7df7ede0beef248a27bf36e5fc34a5` |
| Dependencies | Changes 0181–0183; permanent DEV acceptance of 0183 required before integration |

## Summary

A maintainer will eventually publish a numeric model version from verified MAIN files. The publisher must add the new package to a dedicated Git branch and preserve every existing release. This change tests the Git writer using local remotes only. No live production branch is created.

## Problem

The current preview workflow produces an experimental ZIP. The release branch must persist independently of ordinary build output, retain old versions, and resist stale requests and concurrent publication.

## Behaviour

| Current | Intended |
| --- | --- |
| Preview ZIP only | Stable version package and append-only Git writer |
| EXP-only publisher | Production destination restricted to `release` |
| Manual license decision open | No live workflow or redistribution permission implied by code |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Validate the requested numeric version and exact MAIN source/build pair before assembly. Stable candidate metadata must distinguish it from EXP. |
| R2 | Accept only the canonical current MAIN publication; recheck source and output immediately before a write. No automatic release on ordinary builds. |
| R3 | Create a parentless initial release commit or append to the current release tip using a separate Git index and a single non-forced explicit refspec. |
| R4 | Retain all previous package trees. Refuse an existing different version, an unrelated release tree, a mirrored remote or concurrent ref movement. An identical request is a no-op. |
| R5 | Leave the input checkout and all other remote refs unchanged. |

## Out of scope

Live production workflow, production branch creation on GitHub, approval of redistribution rights, ruleset administration, website integration, model and pin changes.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Package | R1, R2 | Complete synthetic MAIN proof plus stale source/build witnesses | Valid stable version; stale or mismatched inputs reject |
| Local remote | R3–R5 | Real Git bare remote, two versions, repeat and collision | Orphan first commit, append-only next commit, exact earlier tree, unchanged siblings, identical retry |
| Negative destinations | R4 | Unrelated release branch, mirror configuration, concurrent change simulation | No publication |
| PR and DEV | R1–R5 | Existing build and CI module suites; permanent DEV catalog gates | All required checks pass |

## Rollout

1. Transfer the reviewed EXP Git writer without its experimental request mechanism.
2. Reuse the MAIN package and automatic identity validators. Test only with local remotes.
3. Review exact PR and permanent DEV checks before acceptance.
4. Decide authorization and branch rules before adding a workflow with write permission.

## Risks and rollback

Production writes are deliberately not wired to Actions. A normal push cannot overwrite a concurrent divergent release commit. Remote branch protection must separately block unauthorized manual writes and deletions. Revert the candidate through the normal source integration path if checks fail.

## Open questions

- [ ] Owner to confirm publication rights, release authorization and branch protection.
- [ ] Decide whether approval selects a preview or resolves current MAIN again.
- [ ] Production ZIP distribution and website index.

## Evidence

[PR #499](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/499), candidate `56f54a63c077b170780243f317ca76b40ba1a1fa`: [CI 49592788635](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49592788635) passed 337 build tests and 191 CI tests. Eight stable publisher tests cover a parentless initial release, append-only next version, identical retry, unchanged sibling refs and checkout, stale selected build and version refusal, a MAIN advance after assembly, version collision, unrelated release tree, tampered old file, mirrored origin and concurrent release ref movement. All remote writes in these tests target disposable local bare Git repositories. The internal stable publisher has no CLI entrypoint or Actions trigger.

The writer validates existing release manifests and their file hashes before adding another package. It compares the new Git tree with the complete original tree plus the new package. Normal fast-forward protection rejects concurrent divergent writes. Branch protection remains necessary against unauthorized direct edits, manifest replacement, force-push or deletion; GitHub rulesets were empty and the integration could not read classic branch protection (403). The public repository has no GitHub-detected license. No rights or production authorization are inferred.

The original candidate #499 passed its final PR CI 49593128900. Change 0183 permanent qualification 49592001201 also passed. Concurrent accepted model work #489 advanced DEV and introduced conflicts in shared planning files. Change 0185 (#503) records the approved dual license. This refreshed branch carries the identical tested code onto the new DEV base, preserving both changes. Exact refreshed PR qualification is required. Licensing is no longer a general release blocker; preserve third-party rights.
