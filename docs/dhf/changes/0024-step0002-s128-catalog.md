# Change 0024 — Temporary full catalog test on S128

Catalog step0002, issue #186. Authorized 2026-12-08.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Determine whether the 33 previously active owners pass full verification on S128.

## Previous situation and problem

The dependency update had exercised only Bolted Flange. The maintainer required temporary full-catalog qualification without permanent activation.

## Implemented changes

Temporarily enabled the full inventory, ran qualification, and restored the 32 parked owner flags before integration. No CAD, reference, tolerance, test or pin change.

## Verification method

Ran 52 cases including three internal cases; checked the restored configuration and its candidate separately.

## Verification results

Temporary candidate passed 424 module tests, 52 cases and 307 edits: 483.34 s CAD / 499.20 s pipeline. Restored candidate passed one variant and 16 edits in 5.55 / 30.79 s. Permanent gates selected no affected items.

## Deviations and limitations

A bulk connector call exceeded its limit; temporary flags required correction. The permanent gates were not a second full-catalog run. Elapsed trial time is not measured labor.

## Conclusion and acceptance

Accepted at `3af822a3fee023a67f3f29415df64f3ae1175427` through [PR #187](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/187). Evidence supports a temporary compatibility trial, not reactivation or a promotion receipt.

## Remaining work

Use explicit temporary work selection; retain publication freeze until authorized.

## Evidence

Historical runs: [48137218892](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48137218892), [48139912380](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48139912380), [48140193246](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48140193246), [48140211603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48140211603). See the [accepted delivery review](../history/reviews/step0002-s128-catalog.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0024-step0002-s128-catalog.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Test S128 against every previously accepted model owner, without permanently
reactivating the catalog. Only Bolted Flange remains active on DEV.

### Scope and acceptance

- Temporarily restore the 32 process flags from fb2324e2 on the work branch.
- Full qualification of 33 owners and 52 native cases, including all existing
  independent checks and required parameter edits. All software tests pass.
- Keep all geometry, tests, expectations, references and dependency pins unchanged.
- Following the maintainer correction at 19:05 UTC, restore the original DEV
  process flags before integration; qualify the restored single-model candidate
  and verify the permanent DEV gates. Do not merge the all-enabled tree.
- Keep publication and promotion disabled. EXP and MAIN are outside scope.
