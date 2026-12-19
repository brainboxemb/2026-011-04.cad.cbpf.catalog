# Change 0064 — Common HUB75 coupler source ownership

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Place genuinely shared coupler dimensions and reference geometry under the family owner.

## Previous situation and problem

The previous source review left shared interface data inside individual Center and Edge modules.

## Implemented changes

Moved 41 constants/shared quantities into owner-root modules, relocated rear reference features, consolidated Center rounded stock dimension calculation and named Edge stock/support methods. No changed values or operation order.

## Verification method

Compared protected verification and reference blobs, scanned active files for stale imports, and ran all 15 affected cases.

## Verification results

15 cases, 21 edits passed in 133.60 s CAD / 145.50 s pipeline. All 62 protected blobs unchanged; no stale imports found in 68 other files. Permanent DEV gates passed.

## Deviations and limitations

Permanent DEV still selected only active inventory. No independent performance comparison; tangent domains and entry selection remain separate.

## Conclusion and acceptance

Accepted via [#314](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/314) at `6dc163e4bd39023330d9611c5af754a20259a6ff`. Replaces stale pending status.

## Remaining work

Keep common ownership; qualify approved tangent geometry and selection corrections separately.

## Evidence

Historical runs: [48343193828](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343193828), [48343965603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343965603), [48343985297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343985297). See the [accepted delivery review](../history/reviews/step0037-coupler-common-geometry.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0064-step0037-coupler-common-geometry.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0037; #313, #133. Base DEV 89e57c5f, CBPF S128.

### Objective and limits

Make Center, Edge and Corner equal consumers of shared panel interface
dimensions and optional rear reference geometry, rather than coupling
component families through their implementation modules. Remove duplicated
rounded stock expressions in Center and clarify Edge physical build stages.
Add concise diagrams and docstrings directly in the model source.

Keep all fixed values, symbolic expressions, feature sequence, reference
bytes, physical parameters, component names, variant IDs and tolerances.
No new CAD API, alternative tangent geometry, activation or publication.

### Checkpoints

1. Inspect common dimensions, reference module and actual import consumers.
2. Extract pure owner-root dimensions and relocate shared reference features.
3. Reuse Center dimension calculation; split Edge stock and screw support
   construction into readable physical stages. Document actual geometry.
4. Review unchanged numerical expressions and independent verification files.
5. Full existing ten coupler and five frame cases, same pin.
6. Merge policy and permanent gates; final review.
