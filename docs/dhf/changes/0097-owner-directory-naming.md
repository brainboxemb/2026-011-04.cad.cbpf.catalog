# Change 0097 — Model owner directory naming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Complete lowercase snake_case owner-directory naming without changing public routes.

## Previous situation and problem

Three owner roots used mixed case or hyphenated spelling even though maintained Python filenames had been normalized.

## Implemented changes

Moved entire wood_leddisplay_V1/V2 and simple-box trees to wood_leddisplay_v1/v2 and simple_box. Kept all 51 files unchanged, updated current path fixture and naming/discovery checks and guidance. Preserved archival examples and public IDs.

## Verification method

Compared exact Git trees and inspected 71 configuration/metadata files, 32 moved Python files and 103 live Markdown files. Ran selection/discovery and original two cabinet and Simple Box cases.

## Verification results

Exact tree SHAs retained. 132 CI tests, three CAD cases, 52 edits, 12 edited reopens and two STEP comparisons passed in 46.66 s CAD / 61.66 s pipeline. Permanent gates passed; only active Bolted Flange selected for qualification.

## Deviations and limitations

Remote code search reported incomplete results; no exhaustive external-link discovery or Windows execution claim. Four archival links intentionally retained.

## Conclusion and acceptance

Accepted via [#362](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/362) at `7093e347afafba78993c8a9b9fed82bc4481be9f`. Source directory convention complete for the historical inventory.

## Remaining work

Keep public names/routes and source paths separate; do not rewrite immutable historical references.

## Evidence

Historical runs: [48513033803](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513033803), [48513347975](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513347975), [48513364258](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513364258), [48513351186](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513351186).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0097-owner-directory-naming.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351. Complete lowercase snake_case spelling in the maintained model-owner directory hierarchy.

### Scope and design impact

| Existing root | New root | Public owner ID |
| --- | --- | --- |
| models/assemblies/wood_leddisplay_V1 | models/assemblies/wood_leddisplay_v1 | wood-leddisplay-v1 |
| models/assemblies/wood_leddisplay_V2 | models/assemblies/wood_leddisplay_v2 | wood-leddisplay-v2 |
| models/simple-box | models/simple_box | simple-box |

Use lowercase snake_case for source owner/group directories; retain established acronym/version spelling in physical labels and class names and keep existing public IDs, URL routes, group membership and hierarchy. Do not change any CAD source, model configuration, verification or reference bytes. Move each entire owner tree atomically (51 files total), including its locally retained historical sources without editing them. Do not rename archived documentation or public routes. Update the existing selection fixture to reference current source paths; preserve historical deletion examples. Document the convention in AGENTS.md, the authoring skill and manual.

### Checkpoints and acceptance

1. Inventory all 33 model owners and 98 maintained CBPF Python files at DEV ff1278d70b4a169d5d624ff0a964bf5c4681bec9; identify directory spelling and external path references. Audit actual model config/metadata, source references and local documentation, and retain archival links unchanged. No case-folded duplicate destination.
2. Reserve the change, then atomically move exact Git trees. Compare every moved file's mode and blob SHA; the new owner directories must contain exactly the old contents. Confirm owner IDs, process flags, group hierarchy, public routes and exact independent requirements remain unchanged.
3. Exercise existing CI selection and discovery tests using the current source path and discovered model roots, including the complete direct panel consumer set. Add an inventory assertion for maintained owner directory and Python filenames in the existing CI suite, not a new framework. Select both cabinets and Simple Box for full CAD verification. Retain the cabinets' 52 edits, 12 edited reopens and two independent STEP comparisons; Simple Box nominal geometry unchanged. No new CAD checks or activation.
4. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup. No publication or promotion. Windows execution remains unverified unless actually run.
