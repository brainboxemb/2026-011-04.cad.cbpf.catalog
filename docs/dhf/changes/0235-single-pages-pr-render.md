# Change 0235 — Render one Pages candidate per pull request

| Field | Value |
| --- | --- |
| Status | Implemented; candidate acceptance pending |
| Date | 2026-12-20 |
| Author | ChatGPT, at maintainer request |
| Decision | Continue approved CI simplification after MAIN writer repair |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10); Change 0223 finding A3 |
| DEV base | `a818e8a54458127ecc9643daef414e6f4fae3340` |
| Dependencies | Changes 0233 and 0234; permanent DEV acceptance of 0233 before integration |

## Summary

A DEV pull request that changes Pages code currently starts two read-only rendering jobs. Both download the durable DEV build and render the same model inventory. Let the existing Pages check use the existing independent package renderer once, keeping the release and license checks. The permanent render and trusted writer are not changed.

## Problem and behaviour

On corrective PR #631, the Pages job took 27 s and the independent candidate job took 34 s. Both checked out the exact PR renderer and the durable DEV scope. Their checks are not identical: Pages tests release and license presentation; the independent renderer verifies source ancestry, clean inputs and static package identity.

| Current | Intended |
| --- | --- |
| Same-repository DEV Pages code change triggers two read-only workflows. | One Pages job performs the presentation tests and renders one independent DEV package. |
| A DEV TEST request defers its actual preview to PR CI; the independent diagnostic may also render durable DEV. | Keep that deferral and diagnostic. The package is not a TEST preview. |
| Site-only DEV changes use the ordinary preview. | Use the same independent DEV package check, with explicit ancestry and clean-input proof. |
| MAIN-target and fork PRs use the matching durable read-only preview. | Keep their existing preview route and scope. No independent DEV package is selected for these PRs. |
| Permanent branch render and trusted MAIN writer use separate jobs. | Unchanged. |

The same-repository DEV route deliberately applies the existing independent package check to all Pages-triggered PRs, not just Python edits. This avoids a second changed-file classifier. A site-only TEST request therefore also receives one durable DEV diagnostic; it still does not build CAD in Pages. A stale DEV PR whose CAD source is not an ancestor must update its branch rather than relax package validation.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | A same-repository DEV Pages PR must execute exactly one durable DEV rendering command and retain its diagnostic package. |
| R2 | The Pages PR job must retain the release-navigation and model-license Hugo tests. |
| R3 | An explicit TEST request must not publish the diagnostic package as TEST. The exact CI review still owns the TEST preview. |
| R4 | MAIN-target and fork PRs must retain the existing preview route, with the selected durable scope. |
| R5 | The diagnostic package must use the exact PR renderer SHA, checked generated scope and existing package validation. |
| R6 | The Pages PR job must remain read-only. The permanent renderer, notification, trusted writer, production release and authorization are unchanged. |
| R7 | Remove only the overlapping independent candidate workflow and its obsolete watch reference. Keep the existing renderer and local assembly command. |

## Verification

| Check | Covers | Method and expected result |
| --- | --- | --- |
| Route matrix | R1, R3, R4 | Test same-repository DEV ordinary and TEST requests, fork, MAIN target, DEV promotion and EXP route. Exactly one compatible renderer is selected; TEST deferral is independent of diagnostic selection. |
| Workflow contract | R1–R7 | Parse the actual YAML. Assert one read-only PR job, mutually exclusive render conditions, both Hugo tests, exact-head checkout, scope checkout and non-public diagnostic artifact. Assert old workflow absent. |
| Existing package and site checks | R2, R5, R6 | Run CI and Pages suites including scope render, authorization, dirty-input and package identity tests. Keep the separate Hugo tests. |
| Live candidate | R1, R2, R5 | Compare actual PR job and package with the previous #631 checks. Verify exact manifest scope/source/renderer/build identity and no publication request. |
| Integration | R4, R6 | Preserve permanent DEV and full MAIN promotion gates. Confirm actual branch-local Pages publication and receipt. |

The CI module's existing full-impact policy will still select all active CAD owners on permanent DEV. The candidate runs CI and Pages tests only. No geometry, test selection policy, worker count or verification requirement changes.

## Out of scope

No new parser or renderer, no trusted writer or permissions changes, no change to EXP's isolated workflow, no CAD or NRK work, and no removal of the local read-only assembly command.

## Rollout

1. Reserve change and verify current branch, scope and artifact contracts.
2. Extend the existing Pages route helper and consolidate the PR job.
3. Update route and workflow contract tests and current manuals. Remove the redundant workflow and watch reference.
4. Verify the exact candidate and its diagnostic package. Do not integrate until Change 0233 has passed permanent DEV.
5. Integrate with /merge and verify DEV and later MAIN.

## Risks and rollback

A stale candidate can fail the package ancestry check. Update it from DEV; never relax source proof. The diagnostic artifact name is distinct from authorized production and TEST artifacts. If any route loses coverage, restore the previous two read-only workflows through normal integration. Do not alter the trusted publisher.

## Open questions

- [ ] Exact candidate and artifact inspection.
- [ ] Permanent DEV and MAIN acceptance.
