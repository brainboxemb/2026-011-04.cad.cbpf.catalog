# Change 0201 — Remove obsolete MFT owner directories

| Field | Value |
| --- | --- |
| Status | Accepted and published on DEV and MAIN |
| Author | ChatGPT, 2026-12-16 |
| Decision | Keep MFT-specific parts only under Simple MFT Assembly |
| Issue | #501; maintainer reported remaining MFT corner directories |
| Base | 103fd611091ee4c6d338310d1f91278d88dc16b6 |
| Dependencies | Changes 0193 and 0200 |

## Summary

The website already groups MFT parts under the assembly. Five former owner directories remain in the source tree. Move their historical files into the existing design history, so the active model directory reflects actual ownership.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Three MFT component and two subassembly directories retain migration notes and old SCPF files. | No MFT-specific owner directories outside Simple MFT Assembly. |
| Historical source remains among active models. | Historical files remain available in the existing design-history tree with their original Git blob IDs. |

## Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Remove the five obsolete directories. | Compare the candidate Git tree with DEV; no `models/components/mft_*` or `models/subassemblies/mft_*` paths remain. |
| R2 | Retain historical source without changing bytes. | Check all eight archived file blob IDs against the original paths. |
| R3 | Keep the current MFT model and its 23 targets unchanged. | Exact assembly-owner tree comparison; CI validates existing catalog inventory and Remote descriptors. |
| R4 | Retain independent MFT checks, generic owners and public variant URLs. | Compare active model trees and configuration; run selected module tests and normal permanent gates. |

## Out of scope

CAD geometry, model status, public IDs, toolchain and historical SCPF repository changes.

## Rollout

1. Reserve change and branch.
2. Relocate the eight files to matching design-history paths.
3. Check Git trees and current inventory. Run CI and normal DEV integration.
4. Include in the next MAIN promotion.

## Risks and rollback

Historical relative links may refer to their original directory. Preserve the original migration note bytes and add a current archive index. Revert through the normal source integration process if needed.

## Open questions

- None for this source-tree cleanup. Physical prototype acceptance remains open.

## Permanent DEV checkpoint — 16 December 2026

PR #533 merged through the policy as `e912ef38e7758a6a945b3f91d75701630276761b`.
A recursive Git-tree comparison against `103fd611091ee4c6d338310d1f91278d88dc16b6`
confirmed zero remaining former paths and eight identical archived file blobs.
The MFT owner tree remained `456122653ec1fcbe6f8ad964cea33cbd269f44c2`.
Candidate CI 49782682812, ordinary DEV 49782875908 and independent DEV
qualification 49782890297 passed. The actual DEV publication receipt for
renderer 49783007897 identifies the unchanged MFT CAD source. All 23 MFT
pages have corresponding SC and STEP files, and all 17 part STL files exist.
Full MAIN promotion #534 passed 82/82 cases in run 49783598457 and
merged as `22e9a2e12f973abbb1253d4d347dc286bc49ccac`. A recursive MAIN
tree check confirms zero former paths and the unchanged MFT owner tree.
Permanent MAIN build 49788082813, renderer 49788708992, publisher
49788902095 and deployment 49789093173 passed. The deployed MAIN family
contains all 23 targets; no obsolete family card appears under Components
or Subassemblies. The final publication and timing evidence is recorded
in [Change 0200](0200-mft-assembly-hierarchy.md). No physical design change.
