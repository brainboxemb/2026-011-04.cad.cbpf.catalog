# Change 0218 — Profile-aware linked reference reuse

| Field | Value |
| --- | --- |
| Status | Reserved; implementation and full verification pending |
| Author | ChatGPT, at maintainer request |
| Decision | Allow existing linked-definition reuse only after independent profile coverage is established |
| Issues | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `7ac95eb2da60f73fba0681dadd5f3b335e7935e3` |
| Dependencies | Existing reference occurrence audit, independent profile checks, CBPF S159 |

## Summary

The accepted MAIN qualification for Change 0216, build `4b953cda2ae786f8a84e09e740f2f0bb4984a387`, shows eight direct STEP comparisons for each of the two Basic wooden displays. All eight bracket occurrences in each assembly have one-to-one linked definitions and constant relative rigid poses. The audit rejects global linked reuse because the five panel occurrences have different relative frames, despite independent successful profile checks for every panel.

## Requirements

- R1: Preserve strict body matching, closed inventories, one-to-one definition mapping, independent profile checks and all existing tolerances.
- R2: Allow a group with nonconstant relative frames to stop blocking linked reuse only when every pair in that group has already passed independent profile verification. Ineligible partially covered groups and non-one-to-one groups still block reuse.
- R3: Preserve all existing representative deviation/pose bounds and direct fallback; preserve V2's unique historical correction and independent correction proof.
- R4: Add regression tests for full and partial profile coverage, ambiguous definition mapping, failed profiles and historical correction. Full catalog candidate and permanent gates must pass. Inspect the two actual reference reports for all physical pairs and direct/profile/linked counts.

## Scope

Verification infrastructure only. No CAD construction, model contracts, exposed inputs, sampling spacing, tolerances or profile changes. No change to scheduling or underlying SolidCraft. The potential is fourteen fewer sampled comparisons; measure actual durations rather than promising wall-time savings.

## Verification and rollout

Use the existing build module and full catalog candidate. Keep the active DEV-to-MAIN promotion isolated. Require all full candidate cases, ordinary DEV and independent qualification, DEV deployment, then full applicable promotion and MAIN deployment. Retain the original direct comparisons if any proof fails.
