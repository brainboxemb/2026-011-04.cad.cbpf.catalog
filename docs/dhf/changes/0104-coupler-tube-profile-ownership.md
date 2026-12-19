# Change 0104 — Tube interface profile ownership

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Remove the catalog-specific tuple interpreter and express tube interfaces directly in public CAD construction.

## Previous situation and problem

closed_path, line_segment and arc_segment wrappers obscured actual rail, groove and rear support profiles behind a second geometry vocabulary.

## Implemented changes

Removed interpreter and generic rear profile dispatch. Rail uses shared eight vertices needed by chamfer; receiver uses direct dimensions. Rear support and center plate use explicit continuous arc/line chains. Separate outer wings use public independent contour reflection with left-first join order.

## Verification method

Screened 98 sources for wrapper users, evaluated ordered old/new boundaries, checked unchanged reference and verification files and ran 15 affected cases.

## Verification results

All 21 support and 11 middle-plate elements matched exactly including arc through-points and endpoints. Fifteen cases, 21 edits and nine STEP comparisons passed in 100.41 s CAD / 117.06 s pipeline. Permanent gates passed.

## Deviations and limitations

Comparison against 0103's separate job is observational, not controlled speedup. Fixed chamfer picks and genuine shared vertices retained. No physical fit claim.

## Conclusion and acceptance

Accepted via [#369](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/369) at `be93d482fef5d5ff3eb48cd72fd9cdd29d58dc97`. Redundant geometry mini-language removed without new API.

## Remaining work

Use direct Path2D construction and retain exact independent boundaries; avoid new tuple interpreters.

## Evidence

Historical runs: [48522723094](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48522723094), [48523420195](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48523420195), [48523435558](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48523435558), [48523423984](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48523423984).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0104-coupler-tube-profile-ownership.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #133. Remove the catalog-specific closed_path/line_segment/arc_segment tuple interpreter. It obscures the actual rail, female groove and Edge reinforcing profiles behind another geometry vocabulary.

### Design intent

Male and female slide sections are straight-edged, fixed at the existing axial stations and depths. Retain the shared eight rail vertices because the existing edge chamfer depends on those exact points. Express each receiver's twelve-edge section directly in its owning sketch. The Edge rear support and center plate are one continuous closed symmetric outline each, without an interior seam; explicitly describe the original right and reversed reflected left arc/line chain. Left/right outer plates are independent profiles and can use the documented Path2D.mirror(Axis.Y) operation; keep the left-first join order, exact section and depth. Preserve all original dimensions, tangent points, chamfer selection, rear marking, reference pattern choices and physical names. No acceptance or public ID changes; no performance gain claimed.

### Dependencies and review

Exact CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17; same runtime as Change 0103. Read the actual shared interface and Edge rear support sources, Corner/Edge consumer classes and independent specification. Public Path2D, ArcTo, Sketch, extrude and contour mirror records read; the latter explicitly preserves exact arcs, radii and symbolic dimensions on independent Path2D. Read contour_copy_mirror example. All 98 maintained sources were screened at DEV d4884286 for the three wrappers: only the two tube interface files use them. The 0103 integration did not modify those files. Current two-panel frame is the only declared dependent owner.

### Checkpoints

1. Preserve exact rail vertex data and chamfer behavior; construct direct Path2D in the extrusion sketch. Author the female groove directly from its half-width and neck dimensions at each station.
2. Keep the rear support, middle plate and two outer plates in their own sketch/extrusion steps. Keep exact reflected point calculations for the single continuous symmetric outlines; use the supported independent contour mirror for the separate left wing. No new helper mini-language.
3. Review all changed source and unchanged reference, expectation, entrypoint and owner-config blobs. Compare the explicit support/center contour against the old generated ordered boundary. Qualify ten couplers and all five direct frame variants at full verification, including both patterned frames; retain 21 edits and nine independent STEP comparisons. If a mirror change fails, investigate and retain the established geometry rather than relaxing limits.
4. Integrate with /merge only on exact successful evidence and check permanent CI, qualification and cleanup.
