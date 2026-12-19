# Change 0125 — Separate occluded MFT review members

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Separate still-occluded MFT members in the review projection.

## Previous situation and problem

The preceding technically accepted image still hid far corner hardware and dog.

## Implemented changes

Used same orthographic camera, adjusted guide/dog upwards, staggered far bracket/insert downward and moved far rail outward/down. Presentation offsets only; projection estimate from known dimensions was approximate.

## Verification method

Retained four edits, eleven exact view offsets, displayed/restored bounds, physical transforms/BOM/interference; inspected durable image and compared ordinary PNG and STEP.

## Verification results

Candidate 48.87 s CAD / 60.26 s pipeline; permanent full 67.38 / 79.70 s. All eleven members identifiable in PNG `6590ad7861b45dd2ea692a6835dd5a1bcad77f3e`, build `8e1d84e1c2e67db73b7c5c3d6768111aa4c68e0a`. Ordinary PNGs and physical STEP IDs unchanged.

## Deviations and limitations

Left cross rail remains partly hidden and far bracket close to front rail in projection. Public HTTP not independently verified. Not a physical disassembly instruction or clearance calculation.

## Conclusion and acceptance

Accepted via [#396](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/396) at `74c13685a4a1894152b892d3371105f0b7f019c4` as assembly overview.

## Remaining work

Keep remaining occlusion explicit; no repeated image iteration without a concrete visual requirement.

## Evidence

Historical runs: [48582297251](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48582297251), [48582746898](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48582746898), [48582771403](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48582771403).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0125-mft-review-projection.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Follow-up to 0124/#395 and #45; exact DEV `911c4311d2ecc9827bad7b8ea129cd51af598c7b`. The previous full candidate and permanent gates passed, and physical artifacts are unchanged, but actual PNG `7d80523b123db3ada8f69d826cdfb50aee678340` still projects the far corner behind the worktop and the dog over its surface. Correct the specific visual defect rather than changing the renderer. Same S128/SolidCraft 0.57.0 API and named native view.

### Objective and limits

Use the existing orthographic camera. Approximate the screen projection from the visible 805 mm worktop and rail spans: world X projects right/down, world Y right/up, and Z mainly vertical (roughly 0.44 px/mm). Move guide and dog further upwards to clear the worktop projection; stagger the far bracket and insert downwards to clear its lower silhouette. Move the far long rail further out and down to distinguish it from the extension. These are review offsets only, not a physical disassembly path or mechanical clearance dimension. No change to ordinary cameras, physical design, parameter table, reference, renderer or infrastructure.

### Acceptance

- Full existing MA-01–MA-06, all four edits and exact updated eleven view displacements. Verify displayed/restored envelopes, BOM, physical transforms and complete interference. No new parameter transaction.
- Inspect actual durable PNG; identify both brackets and inserts, guide, dog, three rails, worktop and extension. Compare four ordinary PNG and STEP blob identities with the previous build. If the projection still hides parts, record the remaining visual limitation rather than silently accepting it or endlessly repeating presentation trials.
- Exact candidate and permanent gates required; no PR publication. Record image and generated gallery provenance and consolidate the presentation review after qualification.
