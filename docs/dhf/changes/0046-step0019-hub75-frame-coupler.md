# Change 0046 — HUB75 Frame Coupler verification specification

Catalog step0019, [issue #258](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/258).

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make ten plain variants and their independent references maintainable.

## Previous situation and problem

Plain Center volume oracle and patterned Center reference were not interchangeable; broken links obscured provenance.

## Implemented changes

Documented ten variants, interfaces and 21 states; repaired three moved links; retained 19 STEP blobs and nine selected reference pins, presentation text clarified. No synthetic reference.

## Verification method

Ran ten variants, 21 edits and nine independent nominal STEP comparisons with existing limits; checked 46 links.

## Verification results

Full passed in 25.62 s CAD / 39.45 s pipeline (47 s job). Model creation 19.17 cumulative worker seconds and parameter changes 10.98 cumulative worker seconds.

## Deviations and limitations

Worker times are not additive wall-clock time. No edited reopen, configuration table, arbitrary radius range or physical fit. Legacy YAML edits are full-only; separate regression would not establish these checks.

## Conclusion and acceptance

Accepted on DEV through [PR #261](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/261). Parked owner explicitly checked, not reactivated.

## Remaining work

Keep #11/#12 radius/tangent correction separate and retain plain/patterned reference distinction.

## Evidence

Historical runs: [48284882112](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48284882112), [48285212907](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48285212907), [48285228572](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48285228572). See the [accepted delivery review](../history/reviews/step0019-hub75-frame-coupler.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0046-step0019-hub75-frame-coupler.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Preserve the ten selected plain variants, 21 existing edit states and
  nine independent nominal STEP comparisons. The 19 retained STEP blobs
  and all nine selected reference pins already match. Do not change
  CAD, expected YAML, tolerances, variant IDs, process flags or toolchain.
- Describe product interfaces, nominal parameter groups, bounds and
  volumes, all size/fit edit expectations and inspection limits.
  Distinguish the patterned Center reference from the plain volume oracle;
  no claim of physical fit, configuration tables or edited reopen.
- Repair the three moved verification links in reference README and link
  the actual STEP/source assets, retaining original provenance and history.
- Clarify model presentation text; no structural metadata change.
- Select the single owner hub75-frame-coupler in full mode. The legacy
  YAML edits are full-only, so a separate regression would not establish
  them. Review actual measured cost without changing requirements.
- No radius/tangent correction (#11/#12), new reference, generic test
  framework, activation, infrastructure or publication change. Integrate
  through exact-head full acceptance and merge policy.
