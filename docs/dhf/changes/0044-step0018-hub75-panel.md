# Change 0044 — HUB75 Panel verification specification

Catalog step0018, [issue #251](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/251).

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make Basic and Detailed verification traceable to independent geometry without redesign.

## Previous situation and problem

Repeated expected body entries and unclear historical reference complicated maintenance; original corrected SC container not retained locally.

## Implemented changes

Documented eleven Detailed inputs, eight closed Detailed bodies, six blind mount bores and ten states. Reused 33 identical body entries through seven YAML aliases, reducing Detailed YAML from 497 to 387 lines. Original independent corrected JSON retained.

## Verification method

Expanded added aliases and reproduced original YAML byte-for-byte, checked 14 links and ran both variants with all edits and reopens.

## Verification results

First selection failed before CAD because a variant ID was supplied as owner; corrected to hub75-panel. Final full passed both variants, ten edits and four edited reopens in 39.37 s CAD / 54.11 s pipeline (77 s job).

## Deviations and limitations

Six inputs nominal-only. Retained JSON is not complete independent STEP evidence. Earlier broad nine-variant crossover (107.89 vs 113.74 s) did not establish a speedup; YAML reuse does not establish CAD performance improvement.

## Conclusion and acceptance

Accepted on DEV at `391981f3a1f193ad52685524dd8b6b1ae2e2422b` through [PR #252](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/252). Exact candidate/merged tree identical.

## Remaining work

Review grouped bores separately in Change 0045/#254 and establish independent input-range and installed fit requirements.

## Evidence

Historical runs: [48280726906](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280726906), [48280875977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48280875977), [48281247526](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281247526), [48281266078](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48281266078). See the [accepted delivery review](../history/reviews/step0018-hub75-panel.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0044-step0018-hub75-panel.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Preserve both panel representations, eleven Detailed inputs, eight closed Detailed bodies, six blind mount bores, ten edit/restore states and four edited reopens. Keep every independent expected value, tolerance, contact and appearance check.
- Reuse identical authored body and frame data with ordinary YAML anchors and aliases. Prove that expanding the aliases restores the original values and order before qualification. Do not introduce a new schema or test helper.
- Document nominal dimensions, all edit values and independent housing volumes, position and floor checks, reference provenance and absent source assets.
- Keep CAD source, model CI configuration, pin, process flags, shared infrastructure and publication unchanged.
- Select both variants in isolated full verification. Existing legacy YAML edits and edited reopens are full-only; a separate regression run would not establish these checks. Review measured CAD cost and prior rejected grouped-bore experiment before proposing any construction change.
- Integrate only after exact-head full acceptance and merge-policy checks; record permanent gates and retrospective.
