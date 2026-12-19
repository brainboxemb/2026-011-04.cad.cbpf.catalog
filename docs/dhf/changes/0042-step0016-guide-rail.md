# Change 0042 — Guide Rail verification specification

Catalog step0016, [issue #245](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/245).

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make the Festool and Makita section and length checks independently understandable.

## Previous situation and problem

Source polygons and length checks needed a clear independent area and dimensional contract.

## Implemented changes

Documented source coordinates and provenance; used independent nominal YAML values in shared length tests. Original polygons, symmetric extrusion and all length states retained.

## Verification method

Calculated source polygon areas and bounds; checked 400, 1000 and 600 mm lengths for both profiles.

## Verification results

Festool: 59 points, 446.7737 mm², 184.2 × 10.5 mm. Makita: 99 points, 461.2817955 mm², 182.5 × 10.28 mm. At 600 mm both volumes match YAML. Regression 2.01 s CAD / 19.35 s pipeline, full 2.21 / 17.05 s, both six edits passed; 12 links resolve.

## Deviations and limitations

No original third-party STEP, manufacturer certification or physical fit. Bounds and volume do not prove every vertex at edited lengths; edited persistence not asserted. No speedup established.

## Conclusion and acceptance

Accepted on DEV at `d22f5b150e0eae978bf6306d32e9c39885fbc3f0` through [PR #246](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/246). Geometry and activation unchanged.

## Remaining work

Keep independent source area calculation and require physical measurements for fit claims.

## Evidence

Historical runs: [48277671257](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277671257), [48277868370](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48277868370), [48278076949](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278076949), [48278097157](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278097157). See the [accepted delivery review](../history/reviews/step0016-guide-rail.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0042-step0016-guide-rail.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Preserve Festool and Makita cross sections, all six length changes, presentation and tolerances. Independently recalculate polygon areas and bounds from the retained coordinate sources; compare with the nominal YAML.
- Use matching nominal YAML for the shared length test; area equals nominal independent volume divided by nominal length. Preserve all three length states per variant and all existing checks.
- Describe profile provenance, dimensions, expected results, limits and absence of original third-party STEP. No synthetic reference files.
- Keep CAD source, YAML expectations, process flags, shared infrastructure and dependencies unchanged. Run isolated regression and full; investigate only material measured cost. Integrate through merge policy, permanent gates and final review.
