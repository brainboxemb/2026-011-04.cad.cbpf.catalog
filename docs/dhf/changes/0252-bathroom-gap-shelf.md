# Change 0252 — Design a removable bathroom gap shelf

| Field | Value |
| --- | --- |
| Status | Prototype source authored; candidate and physical acceptance open |
| Author | ChatGPT, at maintainer request, 2026-12-25 |
| Decision | Trial C-section with opposing contact surfaces |
| Issue | [#670](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/670) |
| Base | `b175d39c1395005dc8daaeb0f20e1f1febe922d1` |
| Dependency | CBPF step0159, `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f` |

## Summary

A shelf fills the approximately 100 mm space between a bathroom wall and vanity. A small lip rests on the vanity top. The upper wall contact and lower vanity-side contact oppose rotation when the shelf is loaded. No holes or adhesive are intended.

## Problem and behaviour

There is no gap shelf in the catalog. The new removable shelf uses the existing wall and vanity as supports. A C-shaped cross-section connects the shelf to a lower horizontal stop.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Nominal gap 100 mm; shelf overlap 20 mm; lower stop clearance 1 mm. All are editable trial values. |
| R2 | Nominal shelf length along the wall 180 mm, section thickness 8 mm and lower stop depth 60 mm below vanity top. |
| R3 | One closed printable body, with R3 internal corner reinforcement. |
| R4 | Under a downward load up to 2 kg the installed shelf must remain supported without slipping or excessive rotation, subject to physical qualification. |
| R5 | Keep the prototype outside permanent builds until accepted. |

## Out of scope

No upstream library, other models, furniture modifications, production release or claims of certified load capacity.

## Verification

| Check | Covers | Expected result |
| --- | --- | --- |
| Native solid measurement and editable input inspection | R1–R3 | Bounds X 0–120, Y -90–90, Z -60–8 mm; closed body; independently calculated section volume and parameter values. |
| Native changed-state and reopen checks | R1–R3 | Gap and length edits retain intended dimensions and a closed body. |
| Installed trial and load test | R4 | Confirm actual wall and vanity contact geometry first. Incrementally apply the specified load, including an eccentric placement, with no damage, loss of support or sustained movement. Quantitative acceptance for deflection and dwell time requires owner approval. |
| Configuration inspection | R5 | process: false; explicit candidate selection only. |

## Rollout

1. Reserve this change and create the owner on a DEV-based branch.
2. Build the prototype with documented public CBPF sketch, Path2D and symmetric extrusion APIs at the pinned revision.
3. Inspect native dimensions and preview; verify edited and reopened states.
4. Confirm measurements and perform physical tests before permanent activation.

## Risks and rollback

Wall irregularity, cabinet overhang, surface damage, print anisotropy, creep and water exposure can invalidate the fit or load assumptions. Use protective contact pads if needed, remeasure the clearance and test on a protected surface. Do not rely on the prototype for valuable or hazardous objects. Revert the candidate through the usual PR policy.

## Open questions

- [ ] Confirm exact wall-to-vanity gap, countertop edge overhang and available side height.
- [ ] Confirm desired shelf length and overlap.
- [ ] Confirm contact pad thickness and material, permissible deflection, test duration and print settings.
- [ ] Native build, preview, edit/reopen and physical load evidence remain open.
