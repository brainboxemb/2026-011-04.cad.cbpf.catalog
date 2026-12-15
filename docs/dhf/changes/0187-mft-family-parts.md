# Change 0187 — Own the individual MFT parts in the assembly family

| Field | Value |
| --- | --- |
| Status | Maintainer-approved implementation |
| Author | ChatGPT |
| Decision | 2026-12-15 |
| Issue | #501 / PR #502 |
| Base | DEV e2918d33; qualified external support 0eec3549 |
| Dependencies | Changes 0178, 0188; CBPF S159 |

## Summary

The MFT family must contain its design-specific assembly, subassemblies and
all distinct manufactured parts. Keep the generic worktop, rail, guide and
bench dog as shared component definitions. Publish individual source entries,
editable SolidCraft models, STEP and STL files for the exact MFT parts.

## Problem and behaviour

| Current | Proposed |
| --- | --- |
| MFT-specific parts are split between catalog owners and inline definitions. | One MFT owner with grouped public build targets, like NRK. |
| Some printable parts exist only inside the assembly STEP. | One standalone model, STL and STEP per distinct physical part. |
| Generic stock sizes need manual configuration. | Assembly-local stock targets select the exact installed sizes from generic definitions. |

## Requirements and verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | Move MFT-specific sources, verification and pinned references without duplicating geometry. Preserve existing public variant IDs. | Inventory and source review; old owners no longer active; all existing part and subassembly checks retained. |
| R2 | Expose every distinct installed part and both subassemblies. | CI builds the complete MFT owner; each individual solid has independent bounds and volume; compare each export in its local frame with the installed counterpart. |
| R3 | Publish an STL, STEP, SC, PNG and source entry per part. | Inspect exact build plan, files, STL validity and Pages links. Keep the existing assembly gallery. |
| R4 | Provide a matching Remote project with named targets and portable imports. | Existing project inventory test; CI variant order matches target order. |
| R5 | Preserve complete assembly geometry. | All 24 solids match qualified 0eec3549 STEP, all 276 pairs clear; four root edits and exploded restoration retained. |
| R6 | Allow variant-specific artifact and snapshot selection without changing previous owners. | Build configuration and plan tests cover inheritance, explicit empty overrides, invalid inputs and separate exploded views. |

## Scope and rollout

No geometry change, physical approval or production release. The prior
external support is qualified but not integrated. Continue its existing review
branch to avoid competing deliveries. Refresh it from DEV and retain both
changes in the same PR. Change 0184 was independently reserved by the release
workstream; rename the unmerged MFT change to 0188, keeping all evidence.
Implement model-local targets and generic optional variant-level export/view
overrides, run module tests and full MFT qualification, inspect TEST.
Automatic permanent inventory refresh is required when the old owners disappear.
Rollback through a normal reviewed revert of the migration, preserving the
qualified predecessor. Historical SCPF sources and reference blobs remain
available; no production model is released by this change.

## Open checks

- [ ] Exact-source CI and complete exported geometry comparison.
- [ ] Standalone STL orientation and mesh validation.
- [ ] Rendered TEST variant groups and download links.
- [ ] Physical prototype remains Concept / Low.

## First complete family build

Source 3bd3deda, CI 49630094073: 19 of 20 variants passed, including the complete 24-body assembly, all 17 individual parts and their exports, and the fence-stop subassembly. Existing corner/insert/support edit sequences (9/8/14) and all four main assembly edits passed. The corner subassembly failed because the relocated independent helper still used the old directory depth to find the shared folded-rail profile. Correct the helper path from parents[3] to parents[4]; no test limit or CAD geometry changes. Preserve the independent historical comparison. CAD build and verification 124.44 s, total pipeline 136.85 s. The exact artifact 16921338857 is retained for comparison, not a fully qualified family.

The trusted MAIN TEST publisher reconstructs the plan using its own schema parser. It cannot yet parse variant-level artifacts/snapshots. Do not bypass this gate or claim TEST publication. A normal compatible schema integration and MAIN promotion is required before publishing this family candidate. The existing stable site remains unaffected.
