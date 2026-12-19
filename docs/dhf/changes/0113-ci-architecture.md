# Change 0113 — Repository and CI architecture

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; included in MAIN and published |

## Objective

Maintain one understandable repository and CI architecture document for engineers, without duplicating executable configuration or model inventory.

## Previous situation and problem

The architecture was difficult to follow across workflow files, manuals and historical records. Explicit full model lists duplicated discovery, and the historical EXP omission needed explanation rather than a cosmetic configuration edit.

## Implemented changes

Add one website-backed architecture page, linked from README, AGENTS, CI manual and history index. It documents configuration ownership, exact sources, module responsibilities, selection, qualification, publication and failure handling. It contains 11 flowcharts and 44 source/test links. Full work requests use the existing all selectors.

## Verification method

Review the source and test links, compare documentation with actual modules and workflows, run CI/Pages tests without CAD and render the read-only website preview.

## Verification results

141 CI tests and 59 Pages tests passed with one existing skip; no CAD selected. Read-only Pages passed. Permanent DEV checks and cleanup passed. The stable renderer subsequently published the architecture HTML through #385 and 0115.

## Deviations and limitations

The change documents the architecture rather than altering executable policy. EXP was not activated here; later maintainer direction restored its explicit configuration in 0114. No performance gain follows from documenting the all selector.

## Conclusion and acceptance

Accepted via [#382](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/382) at DEV `a3a6c9861e654c6ae1b08b1bb604eb800ebb119d`, included in MAIN [#385](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/385). A single maintained architecture source is available.

## Remaining work

Keep the page synchronized with later accepted changes, particularly independent publication and EXP routing.

## Evidence

Candidate `110518ef678d9d75e39a7caf82b220da3ea6df6a`: [48543277770](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48543277770), Pages [48543277645](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48543277645). Permanent [48543480563](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48543480563), [48543507106](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48543507106), [48543484331](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48543484331). Issue #381.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/cdea29ec70d18299150b60c861fcc1f4834fef63/docs/dhf/changes/0113-ci-architecture.md) preserves the complete initial requirements, verification plan, detailed chronology and evidence. Selected integration PRs and workflow metadata were checked; historical detailed results are retained from their reports. No historical tests were rerun.

## Original acceptance contract

The original scope, requirements and verification expectations below are historical acceptance conditions, not current work instructions. Where a successor superseded a condition, the conclusion above identifies that decision.

### Scope and acceptance

- One maintained architecture page, in the existing website content tree so the same source is readable on GitHub and rendered by Hugo. Link from README, design-history index, CI manual and agent guidance; keep commands and operational detail in the existing manual. No duplicate architecture document or new logbook.
- Explain configuration ownership, discovery, branch rules, exact SHA, five modules, job responsibilities, end-to-end flow, independent qualification, selection decision flow, evidence reuse, publication and failure handling, with source/test links. Explain why 0112 selected all owners and distinguish measured cost from design rationale.
- Full work-branch selection uses existing `modules: all` and `models: all`; explicit lists are for genuine subsets or parked owners. This documentation/website change selects only CI and Pages software tests and no models. Permanent selection remains unchanged. No model source, toolchain, acceptance limit, workflow or runtime implementation changes.
- EXP was deliberately omitted in PR #3 when CBPF became the standalone catalog; current parser defaults to exp and current experimental tooling supports it. Document the effective default; don't change root ci.yml merely for cosmetic parity (that would select full catalog under current policy). No EXP activation.
- Verify source/test links and actual read-only Pages rendering; inspect exact candidate CI and ensure no CAD models selected. Integrate only via /merge. Website publication still depends on normal stable renderer activation #178/#378; do not claim live publication from a preview.
