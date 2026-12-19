# Change 0224 — Deliver the wooden fence in Simple MFT and activate Guide Rail Square

| Field | Value |
| --- | --- |
| Status | Integrated on DEV — automated verification and deployment passed; physical checks open |
| Related changes | 0204, 0216, 0220, 0222 |
| Controlling issues | #535 and #577 |
| Baseline | `f7933e2e8fd523768b0aafe89740f2a3379dbe14` |

## Summary

The finished wooden fence and rail square were merged as parked model owners. As a result, the normal DEV build still generated the old steel MFT fence, and the rail square did not appear at all. The maintainer clarified that the wooden fence replaces the existing Simple MFT fence, and that both products must be active. Integrate the reviewed components into the established MFT owner, remove the obsolete fence implementation and the temporary review owner, and activate Guide Rail Square.

## Previous situation and intended behavior

| Before | After |
| --- | --- |
| Active Simple MFT still builds the steel fence, cap, saddles and old stop. | Same public assembly ID builds the wooden fence and new stop, with the established work surface, support frame and installed dog. |
| Separate inactive wooden-fence review owner. | One MFT owner, with local parts and subassemblies. |
| Inactive Guide Rail Square. | Three active targets: assembly, base and jaw. |
| Final reviews show aggregate build time. | Each review explains every actual build/workflow step and its measured duration, including skipped and failed work, and the result of permanent publication. |

The build commit [076b8cc7](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/commit/076b8cc7b60bbefca77d0f2bb736f61070f63628) changed the old MFT SolidCraft file but not any of its 18 images. Its IR and STEP also remained byte-identical. The images were generated, but from unchanged design inputs. This is a product integration error, not demonstrated render-cache corruption.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Replace the fence inside `simple-mft-assembly` without creating another catalog owner. Keep its public assembly ID and existing work surface, support frame and bench dog. |
| R2 | Retain the reviewed wooden fence geometry, 675.4 mm rear board, two 193.2 mm low boards, both handed guide stops, adjustable stop and independent contracts. Keep the 18 mm fixed MDF stock decision from Change 0216 and expose the existing guide length and useful workpiece thickness. |
| R3 | Remove old fence-specific CAD, targets, metadata, active assertions, snapshots and temporary review owner. Preserve the unchanged support tests and original independent historical STEP. Keep superseded design evidence at immutable revisions. |
| R4 | Activate the already accepted rail square, base and jaw without changing geometry, source credit, named configurations or tolerances. |
| R5 | Build and inspect both products on TEST, then merge through the normal policy. Check the actual permanent DEV inventory, CAD outputs, images and publication receipt. Do not equate parked-owner candidate success with delivery. |
| R6 | Record every executed build step, reason, duration and outcome in delivery reviews. Separate overlapping timings, queue/wait, software, CAD, per-model operations, packaging, publication and deployment. Mark missing timings unknown; distinguish skipped and unselected work. |

## Verification

| Check | Covers | Expected result |
| --- | --- | --- |
| Source and inventory audit | R1–R4 | One MFT owner; old fence-specific targets absent; three rail square targets active; no stale metadata or import paths. |
| MFT full verification | R1–R3 | All current targets pass. Existing retained frame/profile, hole, linked-part and original STEP checks still run. Check the new nominal geometry, guide length edits 820/800 and stock height 6/22/18, full interference, stored exploded view and restored geometry. Bounds 0.01 mm, volumes 0.05 mm³; original reference tolerances unchanged. |
| Rail square full verification | R4 | Three targets, ten edits, five assembly edited reopens, Ready/Closed/Open images and existing limits pass. |
| Exact TEST and DEV proof | R5 | Expected public IDs, current geometry and required image files exist at the exact source/build pair. The old fence IDs no longer present except those deliberately retained for the replacement parts. No temporary review owner. |
| Delivery report | R6 | Every job step and reported CAD operation accounted for; actual durations and explanations; explicit unknowns. No addition of overlapping times. |

## Out of scope

Architecture simplification, CBPF upgrade, physical fit certification, release mechanism changes, MAIN promotion, new design geometry beyond the accepted fence and retained accessories.

## Rollout and risks

Reserve this change before modifying the models. Transfer model-local parts and verified contracts, adapt the root assembly and existing support/reference checks to the new fence and guide pose, replace obsolete snapshots and metadata, and activate the square. Select both owners for full candidate verification. The existing active inventory changes; if TEST requires complete catalog selection, run it without bypassing the gate. Retain the mandatory permanent checks. Do not merge on a failed verification. Revert through the normal merge process if the accepted inventory or generated product differs from the intended design.

## Open checks

- [x] Exact candidate and TEST result.
- [x] Permanent DEV checks and inspection of published model files and images.
- [x] Final engineering review with measured step breakdown: [delivery review](../history/reviews/change0224-mft-fence-and-guide-rail-square.md).

Physical screw fit, saw clearance, loaded behavior and actual rail-square compatibility remain unproved.

## Candidate correction

Initial run [50496043830](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50496043830) stopped before CAD: the Remote project target entries were present but in a different order than the public CI entries. The existing contract requires the same order. Reordered the existing project entries to match the 22 selected MFT targets; no model, geometry, reference or acceptance limit change. The TEST renderer also refused the missing CAD candidate as expected.

## Permanent delivery result

PR #609 merged into DEV at `1a189aa29ba403f70f763bb07cde1901711f8bd3`. Ordinary DEV build 50496643273 and independent full verification 50496695844 passed all 25 selected targets. Pages renderer 50496862784, trusted publication 50496971182 and deployment 50497042937 passed. The publication receipt and changed MFT PNG blobs identify the exact durable build. All 16 final assembly images were visually inspected from that build. The public CDN was not separately fetched. See the [delivery review](../history/reviews/change0224-mft-fence-and-guide-rail-square.md) for all workflow steps, performance comparison and limitations. No MAIN promotion or physical manufacturing approval.
