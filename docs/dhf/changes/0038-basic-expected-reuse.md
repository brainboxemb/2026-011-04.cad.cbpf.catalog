# Change 0038 — Reuse basic model expectations in Python

Issue [#228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/228). Documentation and verification follow-up to steps 0003–0013; no new functional milestone. Step0014 remains separate.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Remove duplicated nominal expectations from basic-model Python verification without weakening independence.

## Previous situation and problem

Nominal values and tolerances duplicated across YAML and Python risked divergence.

## Implemented changes

Read existing model.contract and Body.tolerance; kept independent formulas, chosen edited states and independent edited volumes in Python. Ten Python owners updated; Hinge YAML-only unchanged.

## Verification method

Checked all eleven owners and unchanged YAML/CAD/reference/activation; ran ten affected owners full and regression with existing tests and STEP.

## Verification results

Final full passed 10 owners, 48 tests, 103 edits and five STEP comparisons in 25.67 s CAD / 43.79 s pipeline. Regression passed 19 tests, 29 edits and five comparisons in 33.49 / 48.96 s. Permanent independent gate passed active Bolted Flange, nine tests and 16 edits (6.29 / 24.54 s).

## Deviations and limitations

Restored separate 0.0001-degree bend angle limit after static review; millimetre field must not define angle. Sheet Metal Bracket nominal rounding difference 1.458e-9 mm³, existing 0.05 mm³ limit unchanged. First full 41.24 / 55.89 s and final run vary; no causal speedup. No failed qualification.

## Conclusion and acceptance

Accepted through [PR #229](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/229) at `184fc4f14dbb38664e73dd503aa68c1f25f86f26`. All eleven expected YAML files and CAD/reference/selection unchanged; no new framework or functional step.

## Remaining work

Use the existing contract instead of duplicating nominal values; preserve design dimensions in independent formulas and unit-specific limits.

## Evidence

Historical runs: [48259016228](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259016228), [48259381499](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259381499), [48259624083](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259624083), [48259824065](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259824065), [48259849145](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259849145), [48259871669](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259871669), [48259852780](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48259852780).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0038-basic-expected-reuse.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Audit all eleven basic owners. Read unchanged independent expected YAML through the existing test-runner contract. Use its nominal parameter values, body reference quantities, numerical limits and presentation expectations where duplicated in Python.
- Keep independent calculation logic, intentional changed-state inputs and independent edited-state reference volumes. Do not derive expected results from measured geometry or CAD source. Keep all existing tests, selected modes, assertions and edit/reopen transactions.
- Preserve expected YAML, CAD source, reference bytes, dependency pins, process flags and existing verification specification values. Explain ownership in affected model documentation.
- Qualify all affected owners in full and regression mode, and follow the existing DEV integration gate. No infrastructure changes, new framework, publication, MAIN or EXP changes.
