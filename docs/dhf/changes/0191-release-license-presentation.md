# Change 0191 — Show the applicable design policy on model pages and release packages

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; website presentation superseded by Change 0199 |
| Author | ChatGPT, at maintainer request |
| Decision | Expose the approved dual license without claiming rights over third-party designs |
| Issue | [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `4fa8af3ccb93c8865d6fa3a8653ed77af1650351` |
| Dependencies | Changes 0185, 0187, 0190 |

## Objective

Expose the approved design policy and attribution on model pages and retain the exact applicable policy in new release packages.

## Previous situation and problem

The root notice was not visible beside downloads. A released assembly may contain third-party files, so a blanket license label would misrepresent the rights.

## Implemented changes

The source carries a structured policy linked to the root notice. New packages include it only when present at the exact selected revision and the notice is included. Pages uses that source policy for scope, attribution and immutable source links. Historical sources without policy remain unassigned.

## Verification method

Test current and historical Git sources, missing policy and notice, dirty checkouts, package metadata and rendered Hugo links. Confirm that third-party exceptions and existing release content remain unchanged.

## Verification results

Original CI passed 340 build, 206 CI and 75 Pages tests with three skips; five navigation and three license checks passed in the actual Hugo job. After the independent Pages cutover, #527 refreshed the renderer integration. Ordinary DEV, independent verification and deployment passed. MAIN promotion #528 passed all 79 CAD cases; permanent MAIN and deployment passed.

## Deviations and limitations

The first candidate preceded the new publication architecture and required reconciliation. No real production release was made. The long website panel was later superseded by Change 0199; the release policy and license terms did not change.

## Conclusion and acceptance

Accepted via [#527](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/527) and MAIN [#528](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/528) at `dcb45dfad94c3088d15b089be88ee956d01ea494`. Exact-source license metadata is implemented, without retroactive rights assignment.

## Remaining work

Review third-party provenance for each production model and obtain explicit owner selection. Use Change 0199 for current website presentation.

## Evidence

Original [#512](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/512): [49640544342](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49640544342) and [49640543749](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49640543749). Permanent DEV [49767802094](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49767802094), [49767818686](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49767818686), deployment [49769001473](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49769001473). MAIN [49774787173](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49774787173) and [49775793531](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49775793531).

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0191-release-license-presentation.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Record the approved CC BY-NC-SA 4.0 policy for owned designs and MIT for owned Python infrastructure, with official links and a third-party exception. |
| R2 | Read policy from the exact selected source revision, not the current renderer or publisher checkout. |
| R3 | Add the policy to new packages only when the source provides it and the referenced notice is included. Retain the source policy file in the package. |
| R4 | Show scope, official license link, attribution identity and original source link on family and variant pages. |
| R5 | Do not treat imported files, vendor designs, references or model-specific notices as automatically licensed. Preserve previous releases and existing CAD output. |

### Out of scope

Assigning individual third-party rights, relicensing previous releases, production publication and model geometry changes.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Package | R1–R3, R5 | Existing real Git source and release fixtures | Exact policy bytes included; metadata matches source; historical source without policy remains unchanged |
| Source identity | R2, R4 | Historical and current Git commits and dirty checkout | Page uses only policy tracked in the selected commit |
| Rendering | R4, R5 | Hugo fixture and actual catalog Pages check | Scope, attribution, official reference and exact source link; no blanket grant |
| Integration | R5 | Build, CI and Pages module tests, permanent DEV gates | No model edits or production ref writes |

### Rollout

1. Add the source policy record and reference it from the existing notice.
2. Expose that record in package metadata and Pages data.
3. Test old and new sources, missing notice and rendered links.
4. Integrate after preceding permanent DEV checks.

### Risks and rollback

The structured policy is a summary, not a substitute for the license text. A future model-specific override must preserve the applicable rights. Revert the presentation and package changes through normal source integration; never rewrite an existing release.
