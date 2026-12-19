# Change 0180 — Refresh published inventory when parking a model

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Refresh durable public inventory when a parked owner's ci.yml changes, without generating the parked model.

## Previous situation and problem

0179 selected no CAD work; durable DEV still held three disabled acrylic variants. MFT CAD 49560174006 passed but publisher 49560562361 refused stale baseline.

## Implemented changes

Added conservative full active-catalog selection on a parked owner's own ci.yml change. Parked source/presentation edits alone remain excluded. Preserved TEST removal guard and normal publication.

## Verification method

Selection regression tests and full active inventory discovery; ordinary permanent publication required rather than editing generated branch.

## Verification results

Exact #491 CI 49561936962 and permanent ordinary 49562240351 and independent 49562258662 passed. Later MFT delivery proceeded through normal gates. The original record does not identify a precise retry receipt for the refused run.

## Deviations and limitations

Any configuration-only change to already parked owner conservatively requests full active selection; more granular activation detection was excluded. No claim of CAD performance improvement or bypass.

## Conclusion and acceptance

Accepted at 6679c8adc0e88834d1f5715a46752497e8ab9f80.

## Remaining work

Retain inventory consistency and distinguish successful source gates from actual publication receipts.

## Evidence

Historical runs: [49555237840](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49555237840), [49560174006](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49560174006), [49560562361](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49560562361), [49561936962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49561936962), [49562240351](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49562240351), [49562258662](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49562258662).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0180-parked-model-publication.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
|---|---|
| Status | Original proposal; see review above for actual acceptance |
| Decision | Correct publication blocker discovered while reviewing MFT |
| Issue | #488, publication blocker; follows Change 0179 |
| Base | DEV a04ca45c844418729e5fb5a64514e672c2b2bcec |
| Dependencies | CI selection, permanent build publisher |

### Summary

Refresh the public inventory when a model owner's configuration changes while it is parked. Do not generate the parked owner or weaken the TEST publication gate.

### Problem

Change 0179 parked the acrylic clamp. Ordinary DEV CI 49555237840 selected no CAD models, so the durable DEV build still contains the three acrylic variants. The MFT geometry passed CI 49560174006, but TEST publication 49560562361 refused the stale DEV inventory.

### Requirements and verification

| Requirement | Check |
|---|---|
| A changed parked owner ci.yml triggers full active-catalog selection. | Selection regression test. |
| Parked owners remain excluded from automatic CAD builds. | Resolve the full selection through normal discovery and test exclusion. |
| Parked geometry or presentation changes alone do not trigger builds. | Existing and new selection tests. |
| Refresh the durable DEV inventory through ordinary publication. | Permanent CI must publish a plan without acrylic variants; retry exact MFT TEST publication. |

### Non-scope

No change to the TEST removal guard, model geometry, toolchain pins or MAIN. Arbitrary deleted model owners and more granular activation-change detection are separate concerns.

### Rollout

Reserve the change; test CI selection; review DEV integration; check the durable inventory; retry the failed MFT publication.

### Risks and rollback

A configuration-only edit of an already parked owner conservatively requests a full active build. This costs a build but preserves inventory correctness. Revert through the normal PR gate if needed; do not edit the generated branch manually.
