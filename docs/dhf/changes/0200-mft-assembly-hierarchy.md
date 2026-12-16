# Change 0200 — Organize the MFT into physical subassemblies

| Field | Value |
| --- | --- |
| Status | Accepted and published on DEV and MAIN |
| Author | ChatGPT, at maintainer request, 2026-12-16 |
| Decision | Show real nested assemblies in SolidCraft and corresponding catalog groups |
| Issue | #501; maintainer feedback on 2026-12-16 |
| Base revision | a74f4ea52245e09e739daa6dbf0bb572ec314a72 |
| Dependencies | Changes 0192, 0193, 0199; CBPF S159 (4f2e2dd7), SolidCraft 0.61.0 |

## Summary

The current MFT has too many components at the top level. Group the worktop, support frame and rear fence into named assemblies. The fence includes its mounting supports, cap and nested sliding stop. Keep the existing parts and physical positions unchanged.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Most components are direct children of the complete MFT | Work surface, support frame and fence have their own physical children; guide and dog remain direct removable accessories |
| Fence rail, cap and four mounting supports appear separately | A reusable Fence assembly contains all of them and the three-part Stop assembly |
| Catalog groups describe file types rather than mechanical ownership | Family groups describe the actual work surface, support frame, fence and guide/accessories |
| Category checks prove that an owner appears, but do not forbid its variants appearing elsewhere | Verify absence of standalone cards for multi-variant owners' children in the global and category indexes |

## Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Preserve all 24 physical bodies, materials, nominal world frames and linked definitions. | Existing independent 24-body contract and all 276 pair clearances must pass at the existing tolerances. Compare export to accepted MAIN STEP where possible. |
| R2 | A named MFTFenceAssembly owns the rail, cap, three linked saddles, low back support and nested MFTFenceStopAssembly. | Saved/reopened actual CAD tree and occurrence paths must show the exact parent definitions. The stop contains its existing three components. |
| R3 | Named work surface and support frame assemblies retain their physical children. | Saved/reopened actual CAD tree: two worktop leaves and eleven support-frame leaves. Guide and installed dog remain direct root children. |
| R4 | Retain both root parameters and all four existing edit transactions. | Existing nominal and edited world frame, envelope, volume, feature and interference checks must pass. Preserve exploded view offsets and assembled restoration. |
| R5 | Make the fence, work surface and support frame independently selectable and downloadable under the MFT family. | New CI and Remote targets have independent expected bounds and volumes from the previously accepted product contract, transformed to each local datum. Rendered Pages links and groups must match. |
| R6 | MFT-specific variants must not appear as independent cards in other catalog categories. | Check actual generated HTML card targets; negative fixture rejects a leaked family child. Shared worktop, generic rail, guide and dog remain separate. |

## Out of scope

Geometry changes, new hardware, changes to manufacturing approval, physical blade safety, upstream dependency changes and production releases.

## Rollout

1. Read the selected CBPF assembly decorator, placement and exploded-view contracts.
2. Extract named mechanical groups with local datums and reuse the same part definitions.
3. Preserve existing independent geometric checks and update ownership assertions only.
4. Add independently checked standalone targets and group their website cards by mechanical function.
5. Qualify the entire MFT owner with full verification and Pages. Use normal DEV and MAIN gates after acceptance.

## Risks and rollback

Nested parameter binding and child-reference exploded views must work at the existing S159 pin. Do not bypass these contracts or flatten the hierarchy if they fail. Track a library defect upstream if required. The existing stable MFT remains available until the candidate passes. Revert the hierarchy change through normal source integration if needed.

## Open questions

- Exact user-facing names can be refined during review.
- Physical prototype fit, clamping, retention, support strength and blade clearance remain open.

## Candidate evidence — 16 December 2026

| Requirement | Result |
| --- | --- |
| R1 | Full 23-target CAD run 49780373602 passed. The previous 24-body design contract and complete interference checks remain in force. All 17 individual STL and STEP blob IDs match the accepted DEV exports. The complete assembly STEP may differ because the hierarchy changes; no byte-identity claim for that file. |
| R2, R3 | The actual saved-model ownership assertions and nested occurrence paths passed. Five top-level mechanical members remain. |
| R4 | Four root parameter edits and the persisted exploded presentation passed with the previous independent world-space expectations. |
| R5 | Three added assembly targets passed their independent local-frame contracts. The TEST owner page has 23 target cards and 23 SC, 23 STEP and 17 STL files. Remote target descriptors passed CI; interactive Remote execution has not been tested. |
| R6 | 128 Pages tests passed, including a negative test for leaked variant cards. The owner page uses five functional groups. |

CAD build and verification took 116.58 s; total build pipeline took
132.20 s. The exact candidate was `e3a034756a77a1dcc8417a945b811e90d08fd6d2`.
Publisher 49781009227 installed the TEST package. The first deployment was
superseded by a newer deployment, 49781147242, which passed and retained
the TEST review. The MFT model tree on DEV after #531 is identical to the
candidate tree (`456122653ec1fcbe6f8ad964cea33cbd269f44c2`).

PR #531 merged through /merge as
`103fd611091ee4c6d338310d1f91278d88dc16b6`. Ordinary DEV build
49781759537 and independent DEV qualification 49781793678 passed.
The maintainer subsequently confirmed that the hierarchy appears correct in
SolidCraft. This is a user observation; the agent did not open the desktop
application. Physical prototype acceptance remains open.

## Permanent DEV checkpoint — 16 December 2026

The published DEV family contains 23 model pages, with 23 SC files, 23 STEP
files and 17 STL files at build revision `9e4e6b1482be120e0913e01255667a858360c986`.
All 17 standalone part STEP and STL blobs match the preceding MAIN delivery.
The full assembly measurement file contains 24 closed bodies. Its CAD command
record shows nested component creation and occurrence paths for the support
frame and fence. The exploded view evidence records restoration of the
assembled state. The TEST review tree for #531 is absent.

The published DEV receipt identifies model source `103fd611091ee4c6d338310d1f91278d88dc16b6`
and renderer `e912ef38e7758a6a945b3f91d75701630276761b`. This is consistent
with Change 0201: the source cleanup did not alter the active MFT tree.
The latest ordinary and independent DEV gates passed (49782875908 and
49782890297). MAIN promotion #534 used the exact latter revision and passed full CAD verification. The results are listed below.

## Delivery checkpoint — MAIN promotion

The source hierarchy is now integrated on both permanent branches. The
complete catalog passed all 82 cases in the full promotion test. The MFT
owner has the same Git tree on DEV and MAIN:
`456122653ec1fcbe6f8ad964cea33cbd269f44c2`.

| Gate | Workflow run | Cases | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Full MFT candidate | 49780373602 | 23/23 | 116.58 | 132.20 |
| Ordinary DEV | 49781759537 | 23/23 | 44.21 | 58.69 |
| Independent DEV | 49781793678 | 23/23 full | 104.55 | 121.51 |
| MAIN promotion | 49783598457 | 82/82 full | 509.61 | 523.22 |
| Permanent MAIN | 49788082813 | 82/82 | 120.57 | 134.99 |

The timings are automated elapsed times, not active engineering hours.
The merge-policy workflow 49788027868 integrated #534 at 11:40:19 UTC.
MAIN source is `22e9a2e12f973abbb1253d4d347dc286bc49ccac`.
Permanent MAIN run 49788082813 passed at 11:44 UTC. The matching Pages renderer, trusted publication and deployment passed.

### Direct publication audit

All 23 variant pages were inspected at published DEV tree
`1434b731814c2c73318a8a0b169b1cf60c8602e3`.
The source, SC and STEP links on each page resolve to paths in the exact
referenced Git trees. All 17 individual STL links exist. None of the
checked source or build paths was missing. The 18 licensed variants each
show one compact license label; the five reference-only variants show none.

The main model index contains the shared Simple MFT component and the MFT
family. The Components and Subassemblies indexes contain no MFT-specific
family variants. The Assemblies index links to the MFT family, which lists
23 targets in five groups. All 17 individual STEP and STL blobs still match
the preceding MAIN build.

This audit checks published HTML and referenced Git objects; it is not an
interactive browser or SolidCraft test. Physical fit and safe operation are
not established. No new milestone or geometry change was introduced.

## Final acceptance — 16 December 2026

| Scope | CAD source | Published build | Pages renderer |
| --- | --- | --- | --- |
| DEV | `103fd611091ee4c6d338310d1f91278d88dc16b6` | `9e4e6b1482be120e0913e01255667a858360c986` | 49783007897 |
| MAIN | `22e9a2e12f973abbb1253d4d347dc286bc49ccac` | `fefaa8f05a205dbc9862c1c05691949959b668bd` | 49788708992 |

The MAIN publisher 49788902095 and deployment 49789093173 passed. The root
publication receipt identifies the matching MAIN source and build. Direct
inspection of the deployed tree `72f8bb64d03f017bc088478a68996e2366032557`
confirmed all 23 variant pages and all five family groups. All 23 Python,
SC and STEP links and all 17 STL links reference existing immutable Git
objects. No checked link is missing. Each of the 18 licensed variants
has one label; the five reference-only variants have none. The Components
and Subassemblies indexes contain no MFT-specific family variant cards.
All 17 part STEP and STL blobs match the published DEV counterparts.

### Delivery review

The initial family consolidation left the CAD tree too flat and retained
five obsolete directories. The owner identified both problems. Changes
0200 and 0201 corrected them; the full MFT test and the subsequent catalog
promotion preserved the independent design checks. Future family migrations
must inspect the saved component tree, owner directories, category indexes
and individual download links before requesting acceptance. The old TEST
review has been removed. No release or physical manufacturing approval
has been issued.

The owner confirmed the hierarchy appears correct in SolidCraft. The agent
checked generated evidence and deployed HTML, not an interactive desktop
session. Physical fit, load capacity, clamping, retention, actual blade
clearance and interactive Remote execution remain open. Active engineering
time was not measured completely; CI durations above are measured automated
elapsed times. No new milestone was introduced.
