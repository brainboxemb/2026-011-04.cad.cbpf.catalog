# Change 0073 — Forge model-authoring skill

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Require a CAD-specific workflow before model design, review or modification.

## Previous situation and problem

Earlier reviews assumed general Python or backend behavior rather than consulting the accepted public CAD contract.

## Implemented changes

Added a mandatory repository-local skill with a five-step workflow and linked it from AGENTS.md. Requires actual pinned model-authoring guide and public API reading, explicit upstream-gap handling and separate source/geometry review.

## Verification method

Reviewed links, examples and scope; ran documentation checks without selecting CAD. Checked S128 source documentation rather than using generated S136 context as S128 evidence.

## Verification results

Exact candidate and permanent ordinary/independent DEV gates passed without CAD selection. No model, test, reference or dependency changed.

## Deviations and limitations

A written rule is not proof of compliance or product quality. No engineering or performance improvement is measured by a documentation gate.

## Conclusion and acceptance

Accepted via [#333](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/333) at `57397e55ee2d367020b21d6bf7e68f3add1a22c0`. Mandatory authoring policy established.

## Remaining work

Apply the skill before source decisions; evaluate actual engineering outcomes independently.

## Evidence

Historical runs: [48383974038](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48383974038), [48385863641](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48385863641), [48385883578](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48385883578), [48385868633](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48385868633).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0073-forge-model-authoring-skill.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue [#332](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/332), related #133, #329–#331.

### Objective and scope
Require a CAD-specific authoring workflow before creating, modifying or reviewing model code. Add a repository-local skill and make it mandatory in AGENTS.md. Use the actual pinned CBPF authoring guide and public API contracts, not assumed Python or backend semantics. This is a documentation-only governance improvement; no new model milestone, dependency, geometry, test, qualification or publication changes.

### Checkpoints and acceptance
- [x] Read the live catalog guidance and the library's model-authoring guide and developer context; identify the authoritative reference for the catalog pin.
- [x] Add a discoverable SKILL.md with the maintainer's five-step workflow, concrete modeling examples, parameter and placement review, and explicit upstream-gap handling. Distinguish source readability and intent from measured geometry.
- [x] Link the skill from AGENTS.md before any model design, review or edit; require explicit file reading even if the agent has no automatic skill discovery. Preserve existing governance and qualification rules.
- [x] Review links, examples and the actual diff; run applicable documentation checks. Use the established PR integration policy. No changes to model or reference bytes.
