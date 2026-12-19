# Change 0018 — i002 assembly and subassembly verification contracts

| Field | Value |
| --- | --- |
| Status | Accepted on DEV as part of i002; independent requirements approach superseded |

## Objective

Consolidate assembly and subassembly verification descriptions while preserving independent geometry and behavior contracts.

## Previous situation and problem

Wood LED V1/V2, MFT and HUB75 assembly requirements were distributed among existing notes and checks. Recreating requirements from candidate geometry would undermine independence.

## Implemented changes

Keep existing requirement IDs and tables, physical body ownership, interference, edit and persistence requirements, reference sources and analytic profile proof. Archive historical notes and apply behavior-neutral readability improvements to model-owned tests and helpers, retaining REUSE_ASSEMBLY_EDITS mappings.

## Verification method

Inspect exact changed tree, independent contracts, selected owners and existing full assembly/consumer scope. Verify unchanged assertion expressions and reference inputs, then qualify combined delivery.

## Verification results

Combined i002 candidate passed 408 module tests and all 52 full cases (306 edits); permanent ordinary and independent full passed. No separately isolated assembly-batch measurement is provided in the original record.

## Deviations and limitations

Documentation changes do not demonstrate new physical fit, full edit-domain coverage or independently accepted requirements. The wider pilot rollout occurred before substantive requirement approval.

## Conclusion and acceptance

Accepted with [#169](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/169) at DEV `238bf59f8cc6bf021f28bf5eacd240ec1c4bedc6`. Geometry, numeric limits and execution policy were preserved.

## Remaining work

Continue separately agreed assembly-specific independent requirements; keep implementation history out of the active product specification.

## Evidence

Final [48058467962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48058467962), permanent [48059617482](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059617482) / [48059634223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48059634223). [i002 review](../history/reviews/i002-engineering-quality.md).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0018-i002-assembly-verification.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Refs #168, Changes 0015–0017. Consolidate current verification contracts for assemblies and subassemblies, keeping actual design-specific independence (Wood LED V1/V2, MFT and HUB75 families). Preserve exact physical bodies, ownership, interference, edit and persistence expectations, reference sources and analytic profile proof. Existing V1/V2 requirement IDs and tables are authoritative; do not rewrite them from observed candidate geometry. Separate historic migration notes, keep source context links and document actual coverage and limitations.

Apply the same Python readability rules to model-owned behavioral checks and helpers; preserve existing REUSE_ASSEMBLY_EDITS mappings and native observation scope. No generic runner change, geometry change or weakened assertions. Review exact changed tree and qualification scope; full catalog and existing permanent gates remain the acceptance boundary. i002 review follows completed acceptance.
