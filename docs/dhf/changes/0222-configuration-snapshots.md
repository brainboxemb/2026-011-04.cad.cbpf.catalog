# Change 0222 — Show named configurations in model images

| Field | Value |
| --- | --- |
| Status | Integrated on DEV; permanent DEV checks passed; MAIN promotion not established |
| Author | ChatGPT, at maintainer request |
| Decision | One assembly, several named configurations and images |
| Issue | [#577](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/577), [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `c6dfeb6dd153526191ac4481a9ba566f8e063e31` |
| Dependencies | CBPF S159 configuration API; SolidCraft 0.61.0; Change 0221 |

## Objective

Show the open and closed positions of the Guide Rail Square on a single assembly page, without building a separate saved model for each position.

## Previous situation and problem

The review originally represented the open position as another CAD variant. This duplicated model generation, verification, saved exports and product presentation for the same assembly. The CBPF configuration table already represents the positions in one saved document.

## Implemented changes

Extended the existing snapshot configuration, build plan and SolidCraft capture adapter with an optional named configuration. Capture reads the active table, activates the requested row, takes the image and restores the original row even on failure. Invalid or ambiguous selectors fail instead of capturing the wrong state. Nominal exports retain their existing order. The review now has one assembly and two printable part targets.

## Verification method

Test parser and plan validation, successful activation/capture/restoration, missing rows, failed activation, unsupported camera and failed capture. Run the actual three-target review and saved-model edit/reopen checks. Inspect the published plan and named image, then run normal DEV gates.

## Verification results

| Guide Rail Square trial | Former four-target review | New three-target review |
| --- | ---: | ---: |
| CAD build and verification | 21.41 s | 19.75 s |
| Total build pipeline | 38.22 s | 33.80 s |

All 358 build tests and three full CAD targets passed in the live trial. The exact TEST receipt and plan identify one assembly, two parts and an Open configuration image. PR #584 merged to DEV. Ordinary DEV passed 82 baseline cases in 171.74 s CAD / 187.25 s pipeline. Independent DEV passed all 82 full cases in 399.61 s CAD / 413.00 s pipeline; the workflow elapsed 492 s.

## Deviations and limitations

The first software run failed because a mock PNG signature contained literal escape characters; the fixture was corrected. Different runner and capture work prevent attributing the full timing difference to elimination of the extra target. The build module's broad model impact triggered the full catalog for a snapshot change. Exact image contents were not independently visually inspected in the original trial. No physical fit claim or camera-only rendering implementation.

## Conclusion and acceptance

The infrastructure was integrated on DEV and its ordinary and independent checks passed. The live TEST trial demonstrates the single-assembly presentation. The Guide Rail Square itself remains a separate draft model review. MAIN promotion of this infrastructure is not established by the reviewed evidence.

## Remaining work

Confirm actual image composition and configuration evidence, and resolve MAIN promotion separately. Under #10, redesign functional impact selection; a snapshot-only module edit should not require unrelated geometric work when equivalent evidence is retained. The 399.61 s full CAD time remains above the 240 s goal.

## Evidence

Candidate #584: [50459745728](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50459745728) and final [50463477034](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50463477034). Live trial [50459786638](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50459786638), source `567699dfa94f8ce9419baeb8763126dacce3be73`. DEV merge `df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1`; ordinary [50465230049](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50465230049), independent [50465242820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50465242820), Pages [50465654740](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50465654740).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0222-configuration-snapshots.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Accept optional configuration name on additional snapshots only. Do not mix it with an exploded view. | Parser and plan tests: preserve the name, reject empty names and conflicting selectors; no change to ordinary plans. |
| R2 | Capture a named configuration using the existing SolidCraft session. | Mocked command sequence and live model: read table, activate the declared row, capture image, restore the original row in finally. Refuse missing rows, mismatched initial state, failed activation or unsupported camera. |
| R3 | Keep nominal STEP, STL and SC exports and parameter verification unchanged. | Use the existing export order and verify nominal bounds and both edited positions. Check restoration even when capture fails. |
| R4 | Retain snapshot provenance and verify declared views. | Record the original and selected configuration names and restoration in the existing presentation evidence. Keep the configured image in independent qualification, like the existing explicit exploded views. |
| R5 | Remove the redundant public open-position target from the guide rail square. | Three CAD targets remain: one assembly and two printable parts. Open and closed configuration images appear on the assembly page. Verify the saved document and edited states. |


### Out of scope

Separate camera-only rendering, changes to CAD geometry, new workflow, or a new configuration mechanism. Do not publish the prototype on permanent lanes.


### Risks and rollback

Capturing the wrong active row would misrepresent the product. Require an initial matching configuration and confirm activation and restoration. Never save the temporary state. Revert the infrastructure and consumer changes together if the actual saved configuration or image is incorrect.
