# Change 0200 — Organize the MFT into physical subassemblies

| Field | Value |
| --- | --- |
| Status | Full candidate passed, TEST published and DEV merged; permanent gates pending |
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
49781759537 and independent DEV qualification 49781793678 are pending at
this checkpoint. MAIN promotion and permanent Pages acceptance are not
yet claimed. The owner accepted continued integration, not physical
manufacture. Desktop interaction was not observed directly.
