# Change 0061 — MFT physical model names

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Use physical names for the rail and corner assembly.

## Previous situation and problem

Earlier source reviews missed implementation-oriented names that obscured the product.

## Implemented changes

Renamed MountingRailLengthDriven to MountingRailM8 and MFTRailCornerLengthDriven to MFTRailCornerAssembly. Updated active imports, module name, metadata, documentation and definition-name expectations; no compatibility alias.

## Verification method

Checked both rail cases, bracket and both assemblies against unchanged independent geometry, edited reopens and linked definition identity.

## Verification results

Five cases and 47 edits passed: rail 28, short rail 2, bracket 10, corner 3 and MFT 4. CAD build and verification 83.74 s, total build pipeline 94.58 s. Permanent DEV checks passed.

## Deviations and limitations

Broad connector scans exceeded the call limit; targeted live references were checked. No exhaustive catalog rename audit, geometry change or speedup. External Python imports require migration.

## Conclusion and acceptance

Accepted via [#304](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/304) at `7a9f6344f949c03861e6ef1dc1c1e6cb0d2cab8e`. Model IDs and physical expectations retained.

## Remaining work

Check naming and ownership explicitly before source acceptance; automatic suppression is separate Change 0062.

## Evidence

Historical runs: [48332797472](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48332797472), [48333743424](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48333743424), [48333764997](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48333764997), [48333747854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48333747854). See the [accepted delivery review](../history/reviews/step0034-mft-model-names.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0061-step0034-mft-model-names.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0034, #303; reserved on DEV d8069690222f9a09344a9a3803259dc640b8f728; S128.
Maintainer identified a naming defect in the previously accepted corner assembly.

### Objective

Name the actual physical model, not its historical implementation strategy.
Rename MFTRailCornerLengthDriven to MFTRailCornerAssembly, and the
MountingRailLengthDriven class/module to MountingRailM8.

### Acceptance

- Change class and module names, active imports, source metadata, current
  documentation and native definition-name expectations only.
- Preserve model IDs, occurrence labels, parameters, modeling operations,
  independent geometry values, tolerances, references and publication flags.
- Full qualification of both rail cases, bracket, corner assembly and
  Simple MFT assembly; native definition names and linked identity checked.
- Add the naming convention to the model project manual; leave historical
  SCPF and qualification records unchanged. No obsolete class alias.
  External Python imports require migration.
- Resume separate step0033 clamp review after this correction.

### Checkpoints

Reserve change; rename and review live references; exact full qualification;
policy integration and review.
