# Change 0190 — Deliver the ZIP and refresh Pages after a confirmed model release

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; first live stable delivery remains open |
| Author | ChatGPT, at maintainer request |
| Decision | Complete the single-request release flow while preserving recovery |
| Issue | [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `db9e3001df49071b30ed443a9a4b44d03a49adc4` |
| Dependencies | Changes 0186–0188; 0188 integrated by #510; permanent DEV checks required |

## Objective

Deliver a confirmed model release, its ZIP and a catalog refresh through one owner request, while preserving recovery after partial failure.

## Previous situation and problem

Package publication, ZIP distribution and Pages refresh required separate manual requests. The site could not assume a ZIP existed merely because its package was published.

## Implemented changes

The distribution job depends on successful confirmed package publication and binds the exact package tree. Successful normal or recovery distribution requests the existing MAIN Pages workflow without CAD. Pages verifies published release metadata, the fixed introducing tag and the expected uploaded asset before showing the ZIP link. Source and CAD links remain available if the ZIP is absent.

## Verification method

Test workflow dependencies and permissions, exact package binding, failure/retry behavior and release metadata refusal. Use local Git and simulated service fixtures; render Hugo pages with valid, missing, draft and mismatched assets. Confirm no release trigger is added to ordinary CI.

## Verification results

Exact module CI passed 205 CI tests and 72 Pages tests with two skips. PR #511 integrated the delivery. Permanent ordinary DEV passed; MAIN #513 subsequently accepted the release infrastructure. No production model or GitHub Release was created.

## Deviations and limitations

The actual service upload, end-to-end live release and subsequent automatic Pages refresh were not demonstrated. The first implementation preceded the independent Pages cutover; later workflow changes must be considered separately. No production performance improvement was measured.

## Conclusion and acceptance

Accepted via [#511](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/511) at DEV `4fa8af3ccb93c8865d6fa3a8653ed77af1650351`, included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). The automated sequence and recovery design are implemented.

## Remaining work

Validate the first explicitly authorized live release using the current workflow. If distribution alone fails, retry the same immutable version; do not rewrite the package.

## Evidence

Candidate [49636473193](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49636473193), Hugo [49636473566](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49636473566), permanent ordinary [49639748750](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49639748750), independent [49639767305](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49639767305). Issue #492 records the staged integration.

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0190-automatic-release-delivery.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Distribution must depend on successful confirmed owner-only MAIN package publication and match its exact package tree. |
| R2 | A failed distribution must not roll back or rewrite the published package. The separate owner-only recovery route remains available. |
| R3 | Both successful distribution routes must dispatch the existing MAIN Pages workflow, without requesting a CAD rebuild. |
| R4 | Pages must resolve the published release and tag metadata once for all scopes. Show a ZIP only when a published, non-prerelease record contains the expected uploaded asset and its tag points to the introducing commit of the unchanged package. |
| R5 | Preserve existing immutable CAD and source links even if an asset is absent, draft or invalid. Never copy ZIPs into gh-pages. |
| R6 | Ordinary CI, PR events and previews must not publish releases or distribute assets. |

### Out of scope

A real production release, live asset upload tests, branch protection administration and per-model license display.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Workflow contract | R1–R3, R6 | Inspect triggers, job dependency, permissions, input and dispatch wiring | Only confirmed manual flow; failed preceding job blocks successors; recovery independent of package creation |
| Exact package | R1, R2 | Local Git and simulated distribution service | Matching publication accepted; conflicting selection refused before tag or service writes |
| ZIP index | R4, R5 | Local Git tag fixtures and simulated API responses | Matching published asset linked; draft, missing, wrong tag and altered package not linked |
| Rendering | R4, R5 | Actual Hugo fixture and existing Pages tests | Valid ZIP link only, no ZIP copied |
| Integration | R6 | CI and Pages module tests, normal permanent gates | No production writes or CAD source changes |

### Rollout

1. Add automatic distribution and independent Pages dispatch to the accepted workflows.
2. Add read-only ZIP availability to the shared Pages release index.
3. Run focused CI and Pages tests, including Hugo.
4. Integrate after preceding permanent DEV checks. Promote MAIN only after required gates.

### Risks and rollback

Distribution and Pages refresh are separate remote operations. If a later job fails, the immutable package remains available and the maintainer may retry distribution. A read failure must not invent a ZIP link. Revert workflow or renderer code without deleting archived versions.
