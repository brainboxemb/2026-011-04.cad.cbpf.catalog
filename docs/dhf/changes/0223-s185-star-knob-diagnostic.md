# Change 0223 — Verify the Star Knob's lower edge selection against S185

| Item | Value |
| --- | --- |
| Status | Diagnostic proposal; do not merge |
| Author | Development agent |
| Decision | Downstream evidence for the approved CBPF S185 work; no catalog adoption |
| Issue | [#586](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/586), [#437](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/437) |
| Catalog base | `1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e` |
| CBPF candidate | `bd9a91366df1961bf03a8c7ba3d79631c7ea80e8`, [full Draft evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50469791008) |
| SolidCraft | 0.61.0, Docker v0.3.14 unchanged |

## Summary

The Star Knob currently selects its lower edges by numerical coordinates. S185 lets the model refer to the profile segments that generated those edges. Run the existing independent catalog checks on both variants against that exact library candidate. This branch is diagnostic only.

## Problem

The shoulder and lower bevel refer to a fixed radius and height at model creation. These coordinates do not express which profile boundary must survive a dimension change. The library's independent annular tests now establish the semantic selector contract; they do not prove this complete product.

## Behaviour

| Before | Diagnostic candidate |
| --- | --- |
| Numeric shoulder pick | `Edges.between("stem", "shoulder")` |
| Numeric lower rim pick | `Edges.between("bottom", "stem")` |
| Flat-floor bore, six grip reliefs, nominal drawings | Unchanged |
| Catalog DEV uses accepted S159 | Only this draft uses the exact S185 candidate |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Name the three existing profile segments without changing their dimensions or construction. |
| R2 | Replace only the two lower coordinate picks with the existing semantic edge selectors. |
| R3 | Both variants must retain their current geometry, independent references, command counts and nominal checks. |
| R4 | Standard must pass its existing complete saved edit sequence and nominal restoration. |
| R5 | Run only the Star Knob owner on the exact candidate with full model verification; do not publish or integrate. |

## Out of scope

Upper Luxury grip edge selection and its known saved-edit limitation, drill point, bottom-face placement, crown arc syntax, global catalog pin adoption, other model changes, library changes, new acceptance limits, and MAIN/DEV/EXP integration.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Source review | R1, R2 | Compare the three named Path2D segments and two edge selectors; preserve all dimensions, operation order and remaining picks. | No lower `num()` pick or geometry change. |
| Existing nominal tests | R3 | Run both variants and existing drawing/export checks. | Closed solid, unchanged command counts and parameters, 0.0001 mm dimensional limit; Standard volume 41762.77783307838 mm³ ±0.05; Luxury volume 41629.36791299992 mm³ ±0.10. |
| Existing saved edit checks | R4 | Run Standard's existing `test_grip_relief_edits` and all 12 edit transactions. | Six cut axes, exact stem/bevel/bore measurements and independent volume remain within the existing limits. |
| CI selection | R5 | Matching branch-local build.yml, one owner, full verification, no output.scope test; inspect exact CI log. | Both variants use the exact S185 pin and existing runtime. No generated lane changes. |

The approved scope is the library's downstream evidence, not a permanent dependency change. The catalog CI treats a changed root ci.yml as a full permanent build; a matching temporary build.yml with explicit full verification selects only the named owner for this diagnostic. The read-only pull-request workflow does not publish. No permanent build is requested.

## Rollout

1. Record this diagnostic before changing source.
2. Pin the verified S185 source on the temporary branch and change the two lower selectors.
3. Open a draft PR against DEV and inspect the existing CI results.
4. Record results in the upstream S185 change and this issue. Close the diagnostic without merging.
5. The accepted library pin and normal catalog migration are a separate future delivery.

## Risks and rollback

A difference in the newer library may affect the drawing, other geometry or saved editing. Keep the existing independent checks and report exact failures rather than adjust tolerances. The diagnostic branch can be closed without changing any permanent catalog source or publication. The existing Luxury upper grip saved replay is not established by nominal checks.

## Open questions

- [ ] Do both variants pass nominal verification on the exact S185 pin?
- [ ] Does Standard pass the complete existing saved-edit sequence?
- [ ] Has the actual read-only CI selection and output been verified?
