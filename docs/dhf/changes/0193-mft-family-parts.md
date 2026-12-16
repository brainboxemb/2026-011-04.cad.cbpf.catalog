# Change 0193 — Own the individual MFT parts in the assembly family

| Field | Value |
| --- | --- |
| Status | Accepted and published on DEV and MAIN; physical prototype open |
| Author | ChatGPT |
| Decision | 2026-12-15 |
| Issue | #501 / PR #502 |
| Base | DEV e2918d33; qualified external support 0eec3549 |
| Dependencies | Changes 0178, 0192; CBPF S159 |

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

- [x] Exact-source CI and complete exported geometry comparison.
- [x] Standalone STL orientation and mesh validation.
- [x] Rendered TEST variant groups and download links.
- [ ] Physical prototype review; Concept / Low remains.

## First complete family build

Source 3bd3deda, CI 49630094073: 19 of 20 variants passed, including the complete 24-body assembly, all 17 individual parts and their exports, and the fence-stop subassembly. Existing corner/insert/support edit sequences (9/8/14) and all four main assembly edits passed. The corner subassembly failed because the relocated independent helper still used the old directory depth to find the shared folded-rail profile. Correct the helper path from parents[3] to parents[4]; no test limit or CAD geometry changes. Preserve the independent historical comparison. CAD build and verification 124.44 s, total pipeline 136.85 s. The exact artifact 16921338857 is retained for comparison, not a fully qualified family.

The trusted MAIN TEST publisher reconstructs the plan using its own schema parser. It cannot yet parse variant-level artifacts/snapshots. Do not bypass this gate or claim TEST publication. A normal compatible schema integration and MAIN promotion is required before publishing this family candidate. The existing stable site remains unaffected.

## Qualified family result

The corrected candidate c1affda8 passed all 20 full variants in CI 49631130502
(100.15 s CAD build and verification, 116.37 s pipeline). The corner assembly
retains its three edits and historical comparison. The complete MFT retains
all four edits and exploded restoration. The existing corner, insert and
straight support checks remain intact. The preceding failed run is recorded
above; the only failure was the moved reference-helper path.

Actual first-run artifact 16921338857 was compared with the accepted
0eec3549 STEP (artifact 16918839459). All 24 assembly bodies match within
0.001 mm bounds and 0.01 mm³ Boolean difference in both directions; all
276 unordered pairs have zero positive-volume overlap. For each of the 17
standalone parts, transform its exported STEP from its standalone frame to
the installed frame. Sixteen have zero measured Boolean difference; the
worktop has a maximum 0.005478 mm³ numerical difference, below the 0.01 mm³
limit. All 17 STL meshes are single connected, watertight, consistently
oriented and positive-volume. Mesh bounds differ from STEP by less than
0.15 mm and mesh volume by less than 2%. The eight MFT-specific printed
parts have their intended print face at Z=0. The final successful artifact
16923515921 has byte-identical STEP DATA records and STL bytes for all 17
parts and identical assembly STEP DATA records to the checked first export.

The user-facing archive includes 17 folders with SC, STEP, STL and PNG and
three assembly folders with SC, STEP and PNG. Purchased steel, MDF and the
installed dog meshes are reference geometry. Use the existing free-state
generic dog model for printing. No physical or production approval.

Change 0187 was independently assigned to release navigation on DEV.
Rename this unmerged migration to 0190 and retain all history. Change 0189
is the separate generic schema prerequisite in PR #508; its test-only
request initially included an invalid CAD verification mode. Corrected
8651c96b passed module CI 49631702122. It must reach MAIN before trusted
TEST publication can reconstruct this family's exact plan. Refresh this
branch to DEV b34cbeba, preserving the concurrent release navigation code.
No CAD geometry changes in this evidence update. Do not merge before the
prerequisite and maintainer acceptance.

DEV subsequently assigned 0190 to automatic release delivery. Reserve 0193 for this unmerged MFT migration. Exact-head full CI 49632152852 succeeded at 1db62a42. Refresh from DEV 4fa8af3c, retaining the release workflows, module changes and documentation. No CAD source, verification input or reference changes are included in this refresh. Repeat the required exact-source checks; trusted TEST publication still depends on MAIN promotion #513.

## TEST publication and integration decision — 2026-12-16

Exact source `c48ed995fd0e88d2110a0954ab4f30e4db688381` passed full CI 49738910781 (20 targets; 77.81 s CAD build and verification, 91.06 s total pipeline). The independent TEST site deployed 20 SC files, 20 STEP files, 17 STL files and 45 PNG files. All 31 HTML files were checked for static local links; none were missing. The live review tree remained unchanged throughout other publications. Change 0189 and the independent publisher are accepted on MAIN. The maintainer requested DEV and MAIN integration on 2026-12-16 at 10:06 UTC. Refresh the existing review onto accepted DEV `44b3dadaae56d10586d401e8df6d4536ed41e239` with the exact same models tree `a4c0ae0f88060ffbdac3b9cf60093cb1cb534113`. Repeat exact full candidate and permanent gates. No physical approval, production release, toolchain or model geometry change.

## Final catalog delivery — 2026-12-16

The owner accepted catalog integration, not manufacturing approval.
PR #502 merged to DEV at 10:12 UTC; PR #528 promoted DEV to MAIN at
10:26 UTC. Both source branches contain the same accepted MFT model tree
at that delivery: `fe27632dbfedcabd7ad31c71213974df2a5ab2d0`.

### CAD evidence

| Gate | Exact run | Cases passed | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | ---: | ---: | ---: |
| Final candidate | 49771484695 | 20/20 full | 101.46 | 116.97 |
| Ordinary DEV | 49772320780 | 20/20 | 50.86 | 62.43 |
| Independent DEV | 49772341663 | 20/20 full | 76.23 | 90.02 |
| MAIN promotion | 49772433877 | 79/79 full | 532.77 | 544.52 |
| Permanent MAIN | 49774787173 | 79/79 baseline | 122.76 | 135.44 |

The stable build used the exact successful promotion receipt. The baseline
checks did not replace the preceding independent full verification.

| Scope | Source | Build | Deployment run |
| --- | --- | --- | --- |
| DEV | bb6571651fb7cc9cbbe794d127caa7491194d828 | f6d5f7dbb91a0f2011e67de3046cc8243ec3d7d6 | 49773079657 |
| MAIN | dcb45dfad94c3088d15b089be88ee956d01ea494 | 543a207b535bb17fa3578b652bedc467f7c56015 | 49775793531 |

### What the user can download

Both scopes contain a family page with all 20 model targets: the complete
assembly, two subassemblies and 17 individual parts. Inspection of every
variant page confirmed 20 Python entry links, 20 SC links, 20 STEP links
and 17 STL links. The referenced paths exist in the exact source and build
commits. All 17 STL files, 20 STEP files and 45 PNG images have identical
Git blob IDs between DEV and MAIN. The 20 regenerated SC files differ at
byte level. No additional geometry discrepancy is claimed.

### Publication and cleanup

The old TEST review remained indexed after the workflow merged #502.
Updating the closed PR description triggered the existing lifecycle notifier
and trusted reconciler. Run 49775081487 removed all 260 review files and
changed only the two TEST index files outside the review directory.
Deployment 49775128618 passed. The MAIN publication then changed 184
MAIN paths without changing DEV, EXP or TEST. Deployment 49775793531
completed successfully at 10:32:01 UTC. The merged temporary branch was
removed by normal branch cleanup.

Immediate cleanup after a workflow merge was not demonstrated; periodic
reconciliation remains configured. This was recovery through the existing
publisher, not a manual edit to the generated branch.

### Review

The initial inside-support placement was rejected because it did not
support the lowered fence from outside. The corrected support was accepted.
The first family build failed on one relocated reference-helper path;
the corrected candidate retained the same geometry and independent limits.
Several change numbers collided with concurrent release development.
The final records use 0192 and 0193 and preserve those historical results.

Physical fit, fastening, load capacity, longitudinal fence retention and
actual blade clearance remain open. No production release or safety rating
is implied. Measured CI durations are automated elapsed times. Complete
active labor duration was not measured, and the requested 30-minute work
blocks were not consistently completed.
