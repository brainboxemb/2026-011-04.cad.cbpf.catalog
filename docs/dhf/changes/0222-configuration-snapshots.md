# Change 0222 — Show named configurations in model images

| Field | Value |
| --- | --- |
| Status | Implemented; live TEST passed; permanent acceptance pending |
| Author | ChatGPT, at maintainer request |
| Decision | One assembly, several named configurations and images |
| Issue | [#577](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/577), [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `c6dfeb6dd153526191ac4481a9ba566f8e063e31` |
| Dependencies | CBPF S159 configuration API; SolidCraft 0.61.0; Change 0221 |

## Summary

The guide rail square is one product with an open and closed position. Publish one assembly and show both positions on its page. Select a named configuration temporarily when generating an additional image, then restore the original state.

## Problem

The catalog currently presents the open position as a separate model variant. This duplicates CAD builds, verification, saved models and pages for the same product. The existing CBPF configuration table already represents the two states in one saved document.

## Behaviour

| Current | Intended |
| --- | --- |
| Separate public model for each position | One model with named Open and Closed configurations |
| Extra snapshots support camera and exploded view | Extra snapshots can also select a named configuration |
| Repeat CAD generation for each position | Use the existing live document, activate the requested row and restore the initial row |
| Ordinary preview capture may fall back to a saved-file CLI | A named configuration requires a supported live camera; fail rather than capture the wrong state |

## Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Accept optional configuration name on additional snapshots only. Do not mix it with an exploded view. | Parser and plan tests: preserve the name, reject empty names and conflicting selectors; no change to ordinary plans. |
| R2 | Capture a named configuration using the existing SolidCraft session. | Mocked command sequence and live model: read table, activate the declared row, capture image, restore the original row in finally. Refuse missing rows, mismatched initial state, failed activation or unsupported camera. |
| R3 | Keep nominal STEP, STL and SC exports and parameter verification unchanged. | Use the existing export order and verify nominal bounds and both edited positions. Check restoration even when capture fails. |
| R4 | Retain snapshot provenance and verify declared views. | Record the original and selected configuration names and restoration in the existing presentation evidence. Keep the configured image in independent qualification, like the existing explicit exploded views. |
| R5 | Remove the redundant public open-position target from the guide rail square. | Three CAD targets remain: one assembly and two printable parts. Open and closed configuration images appear on the assembly page. Verify the saved document and edited states. |

## Out of scope

Separate camera-only rendering, changes to CAD geometry, new workflow, or a new configuration mechanism. Do not publish the prototype on permanent lanes.

## Design

Use CBPF's public `configure` API from S159 (api/modeling/components/configure.yml and examples/configuration_position/model.py). The existing SolidCraft adapter already captures explicit views in the build session. Extend that same boundary, using the documented `config.table` and `config.activate` operations from the pinned CBPF backend configuration tests. Reject ambiguous presentation combinations.

## Rollout

1. Reserve this record.
2. Extend the existing snapshot configuration, plan and runtime. Test the normal, failure and restoration paths.
3. Exercise the guide rail square on its own TEST review. Retain the single physical assembly and its two printable parts.
4. Integrate the infrastructure through normal DEV and MAIN gates. Do not advance the prototype itself.

## Risks and rollback

Capturing the wrong active row would misrepresent the product. Require an initial matching configuration and confirm activation and restoration. Never save the temporary state. Revert the infrastructure and consumer changes together if the actual saved configuration or image is incorrect.

## Open questions

- [ ] Live verification of configured position activation, capture and restoration.
- [ ] Permanent acceptance of the infrastructure.
- [ ] Camera-only regeneration remains separate.

## Candidate results

[PR #584](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/584) passed all 358 build module tests in run [50459745728](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50459745728). The first run failed because the mocked PNG signature contained literal escape characters; the fixture was corrected without changing production validation. The guide rail square integration trial [50459786638](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50459786638) passed 358 software tests and all three full CAD targets, including the two saved-model parameter edits and reopen checks. The exact TEST publication receipt identifies source 567699dfa94f8ce9419baeb8763126dacce3be73 and the same run. Its published plan contains one assembly, two parts and the declared Open configuration snapshot. The former four-target run took 21.41 s CAD / 38.22 s pipeline; the new three-target run took 19.75 s CAD / 33.80 s pipeline. Runner variation and different assembly capture work prevent attribution of the entire difference to the eliminated target. No geometry changes were made. Permanent integration and visual inspection remain open.
