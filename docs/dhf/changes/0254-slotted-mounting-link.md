# Change 0254 — Add the Slotted Mounting Link basic tutorial

| Field | Value |
| --- | --- |
| Status | Maintainer requested integration of the current concept; native sketch offset remains open |
| Author | ChatGPT, at maintainer request, 2026-12-29 |
| Decision | Follow the reference tutorial; no intermediate-stage images or new website features |
| Issue | [#674](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/674) |
| Base | `15f3a83d85a1bfbdfe04af6db384c940d61d660b` |
| Dependency | CBPF S0159, `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f`; SolidCraft 0.61.0 |
| Upstream | [CBPF #304](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/304) |

## Summary

Add a small slotted mounting link to Basic Models using the supplied drawing
and [original tutorial](https://www.youtube.com/watch?v=7B4nJvmEvZY&t=63s).
The example teaches sketching, joining and cutting extrusions.
The final tutorial must also demonstrate a true sketch offset.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| No dedicated tutorial for this part | One editable CAD model with a short construction description |
| No qualified planar curve offset at the catalog pin | An associative 2 mm outward offset of the slot boundary |
| No model page | Existing Basic Models layout with final model, source and tutorial reference |

## Requirements and verification

| ID | Requirement | Independent verification |
| --- | --- | --- |
| R1 | Base capsule: 32 mm center distance, 20 mm width, 8 mm height | One closed solid; final bounds (-10,-10,0) to (42,10,20) mm |
| R2 | Tower: Ø20 outside, Ø14 through bore, center (32,0), top Z=20 | Native bore radius 7 mm, center and full axial interval 0–20 mm |
| R3 | Slot: centers (0,0) and (14,0), width 6 mm, 2 mm outward offset, rim top Z=11 | Check slot and rim boundaries, open slot, independent volume 4616 + 996π mm³ |
| R4 | Retain editable joined/cut features, including actual sketch offset | Inspect source and native history; edit rim offset and slot width; save/reopen |
| R5 | Simple final-model page without step images | Inspect metadata and final page; retain source URL; no shared layout changes |
| R6 | Verify the current geometry before concept activation; keep the native offset requirement open | Full candidate checks and explicit maintainer integration request; permanent checks pending |

Use a 0.01 mm nominal CAD dimensional acceptance limit, not a manufacturing
tolerance; use 0.02 mm³ for analytic volume, subject to independent review.
The owner verification specification defines the checks.

## Out of scope

No new website functionality, intermediate renders, library pin changes,
unrelated models, or release.

## Rollout

1. Reserve this change and derive the independent geometry contract.
2. Prepare owner-local source, project descriptor and basic page metadata.
3. Qualify an actual native offset and nested slot selection when available.
4. Verify all dimensions, editability and persistence, then review the final
   preview before normal integration.

## Risks and rollback

The pinned public Sketch and Shape2D have no planar offset method. The
Sketch constructor's offset argument moves the entire plane; it cannot
offset a curve. The pinned extrude contract establishes nested circle and
rectangle regions, not nested slot regions. Do not mark the tutorial
complete until the requested construction is supported. A geometric draft
may be used for inspection only, with the missing operation stated
explicitly; it is not the final tutorial or accepted native history.
Keep the owner inactive and abandon or revise the draft through the normal
PR process.

## Open questions

- [ ] Native offset contract, association and region selection.
- [ ] Native join/cut qualification, parameter edits and save/reopen.
- [ ] Confirm permission to republish the supplied third-party drawing and
  screenshot; until then link the original video.
- [ ] Final preview and acceptance.

## Candidate results and integration decision

The maintainer requested merge after the missing native offset was disclosed,
and requested a local YouTube thumbnail and yellow appearance. The current
concept uses a derived-width rim, not a native offset. The offset requirement
remains open in #674 and upstream #304; this is not full tutorial-history
acceptance. The original JPG and local 320 px WebP came from the existing
private image downloader. The video link starts at 1:03.

[Candidate CI 52565357043](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52565357043), source `676cabbcbc4623c6e26259ccbbecd70f4fb2ad46`: one variant passed full configured geometry, parameter, appearance and two edit checks. CAD build and verification time 1.92 s. Pages review passed. Detailed slot boundary and changed-state persistence checks remain open. The next candidate activates the current concept and corrects page wording. Permanent verification and publication remain pending.
