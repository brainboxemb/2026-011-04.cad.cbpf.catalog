# Change 0201 — Remove obsolete MFT owner directories

| Field | Value |
| --- | --- |
| Status | Accepted and published on DEV and MAIN |

## Objective

Remove obsolete MFT-specific owner directories outside the family while preserving historical assets.

## Previous situation and problem

The website was already consolidated but five old owner directories remained with migration notes and SCPF files.

## Implemented changes

Archived five migration notes and three historical SCPF files to design history with identical Git blob IDs. Removed old paths; current MFT tree and 23 targets, generic owners and public IDs unchanged.

## Verification method

Recursive Git tree/blob comparison, selected module tests and normal permanent qualification; verify published family and absence of old category cards.

## Verification results

Candidate 49782682812, ordinary DEV 49782875908 and independent 49782890297 passed. Zero former paths, eight archived identical blobs, owner tree 456122653ec1fcbe6f8ad964cea33cbd269f44c2 unchanged. MAIN 82/82 full promotion and permanent/deployment passed; 23 family targets and 17 individual STL links retained.

## Deviations and limitations

Historical relative links may refer to old paths; immutable original blobs remain accessible. No physical or CAD change, no production approval.

## Conclusion and acceptance

Accepted #533 at e912ef38e7758a6a945b3f91d75701630276761b and MAIN #534 at 22e9a2e12f973abbb1253d4d347dc286bc49ccac.

## Remaining work

Retain archive provenance and current ownership; physical prototype remains open.

## Evidence

Historical runs: [49782682812](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49782682812), [49782875908](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49782875908), [49782890297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49782890297), [49783007897](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49783007897), [49783598457](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49783598457), [49788082813](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49788082813), [49788708992](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49788708992), [49788902095](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49788902095), [49789093173](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49789093173).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0201-retire-mft-owner-stubs.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT, 2026-12-16 |
| Decision | Keep MFT-specific parts only under Simple MFT Assembly |
| Issue | #501; maintainer reported remaining MFT corner directories |
| Base | 103fd611091ee4c6d338310d1f91278d88dc16b6 |
| Dependencies | Changes 0193 and 0200 |

### Summary

The website already groups MFT parts under the assembly. Five former owner directories remain in the source tree. Move their historical files into the existing design history, so the active model directory reflects actual ownership.

### Problem and behaviour

| Current | Intended |
| --- | --- |
| Three MFT component and two subassembly directories retain migration notes and old SCPF files. | No MFT-specific owner directories outside Simple MFT Assembly. |
| Historical source remains among active models. | Historical files remain available in the existing design-history tree with their original Git blob IDs. |

### Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Remove the five obsolete directories. | Compare the candidate Git tree with DEV; no `models/components/mft_*` or `models/subassemblies/mft_*` paths remain. |
| R2 | Retain historical source without changing bytes. | Check all eight archived file blob IDs against the original paths. |
| R3 | Keep the current MFT model and its 23 targets unchanged. | Exact assembly-owner tree comparison; CI validates existing catalog inventory and Remote descriptors. |
| R4 | Retain independent MFT checks, generic owners and public variant URLs. | Compare active model trees and configuration; run selected module tests and normal permanent gates. |

### Out of scope

CAD geometry, model status, public IDs, toolchain and historical SCPF repository changes.

### Rollout

1. Reserve change and branch.
2. Relocate the eight files to matching design-history paths.
3. Check Git trees and current inventory. Run CI and normal DEV integration.
4. Include in the next MAIN promotion.

### Risks and rollback

Historical relative links may refer to their original directory. Preserve the original migration note bytes and add a current archive index. Revert through the normal source integration process if needed.
