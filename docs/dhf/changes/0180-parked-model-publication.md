# Change 0180 — Refresh published inventory when parking a model

| Field | Value |
|---|---|
| Status | Proposed |
| Decision | Correct publication blocker discovered while reviewing MFT |
| Issue | #488, publication blocker; follows Change 0179 |
| Base | DEV a04ca45c844418729e5fb5a64514e672c2b2bcec |
| Dependencies | CI selection, permanent build publisher |

## Summary

Refresh the public inventory when a model owner's configuration changes while it is parked. Do not generate the parked owner or weaken the TEST publication gate.

## Problem

Change 0179 parked the acrylic clamp. Ordinary DEV CI 49555237840 selected no CAD models, so the durable DEV build still contains the three acrylic variants. The MFT geometry passed CI 49560174006, but TEST publication 49560562361 refused the stale DEV inventory.

## Requirements and verification

| Requirement | Check |
|---|---|
| A changed parked owner ci.yml triggers full active-catalog selection. | Selection regression test. |
| Parked owners remain excluded from automatic CAD builds. | Resolve the full selection through normal discovery and test exclusion. |
| Parked geometry or presentation changes alone do not trigger builds. | Existing and new selection tests. |
| Refresh the durable DEV inventory through ordinary publication. | Permanent CI must publish a plan without acrylic variants; retry exact MFT TEST publication. |

## Non-scope

No change to the TEST removal guard, model geometry, toolchain pins or MAIN. Arbitrary deleted model owners and more granular activation-change detection are separate concerns.

## Rollout

Reserve the change; test CI selection; review DEV integration; check the durable inventory; retry the failed MFT publication.

## Risks and rollback

A configuration-only edit of an already parked owner conservatively requests a full active build. This costs a build but preserves inventory correctness. Revert through the normal PR gate if needed; do not edit the generated branch manually.

## Open points

Permanent publication and TEST retry are pending.
