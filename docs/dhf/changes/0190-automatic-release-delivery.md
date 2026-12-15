# Change 0190 — Deliver the ZIP and refresh Pages after a confirmed model release

| Field | Value |
| --- | --- |
| Status | Development candidate |
| Author | ChatGPT, at maintainer request |
| Decision | Complete the single-request release flow while preserving recovery |
| Issue | [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `db9e3001df49071b30ed443a9a4b44d03a49adc4` |
| Dependencies | Changes 0186–0188; 0188 integrated by #510; permanent DEV checks required |

## Summary

A confirmed model release will publish the package, distribute its ZIP, and request a Pages refresh. The existing recovery workflow remains available if distribution fails. Pages will offer a ZIP link only when the corresponding published GitHub Release and fixed tag are visible.

## Problem

The maintainer must currently start three separate workflows. A package can exist before its ZIP is available, so the website must not predict a download URL without checking publication.

## Behaviour

| Current | Intended |
| --- | --- |
| Separate manual package and ZIP requests | One confirmed model release starts distribution after package publication |
| Separate Pages dispatch | Automatic refresh after successful distribution, including recovery |
| CAD and source links only | ZIP link for a matching published asset |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Distribution must depend on successful confirmed owner-only MAIN package publication and match its exact package tree. |
| R2 | A failed distribution must not roll back or rewrite the published package. The separate owner-only recovery route remains available. |
| R3 | Both successful distribution routes must dispatch the existing MAIN Pages workflow, without requesting a CAD rebuild. |
| R4 | Pages must resolve the published release and tag metadata once for all scopes. Show a ZIP only when a published, non-prerelease record contains the expected uploaded asset and its tag points to the introducing commit of the unchanged package. |
| R5 | Preserve existing immutable CAD and source links even if an asset is absent, draft or invalid. Never copy ZIPs into gh-pages. |
| R6 | Ordinary CI, PR events and previews must not publish releases or distribute assets. |

## Out of scope

A real production release, live asset upload tests, branch protection administration and per-model license display.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Workflow contract | R1–R3, R6 | Inspect triggers, job dependency, permissions, input and dispatch wiring | Only confirmed manual flow; failed preceding job blocks successors; recovery independent of package creation |
| Exact package | R1, R2 | Local Git and simulated distribution service | Matching publication accepted; conflicting selection refused before tag or service writes |
| ZIP index | R4, R5 | Local Git tag fixtures and simulated API responses | Matching published asset linked; draft, missing, wrong tag and altered package not linked |
| Rendering | R4, R5 | Actual Hugo fixture and existing Pages tests | Valid ZIP link only, no ZIP copied |
| Integration | R6 | CI and Pages module tests, normal permanent gates | No production writes or CAD source changes |

## Rollout

1. Add automatic distribution and independent Pages dispatch to the accepted workflows.
2. Add read-only ZIP availability to the shared Pages release index.
3. Run focused CI and Pages tests, including Hugo.
4. Integrate after preceding permanent DEV checks. Promote MAIN only after required gates.

## Risks and rollback

Distribution and Pages refresh are separate remote operations. If a later job fails, the immutable package remains available and the maintainer may retry distribution. A read failure must not invent a ZIP link. Revert workflow or renderer code without deleting archived versions.

## Open questions

- [ ] Verify actual GitHub Release upload and Pages refresh with the first explicitly selected production model.
- [ ] Add license presentation and model-specific attribution.
