# Development policy — CBPF catalog

Follow the change-first convention of [CBPF](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/dev/docs/dhf/architecture/development-policy.md), adapted to the catalog's existing model ownership and qualification architecture. Engineering documentation is English. [AGENTS.md](../../../AGENTS.md) contains mandatory agent rules. The [DHF index](../README.md) defines document ownership.

## Controlled work

- Before implementation reserve the next unique four-digit change ID in [changes](../changes/README.md). Every substantive model, verification, infrastructure, documentation or experiment change has a record with objective, non-scope, design impact, dependencies, ordered checkpoints, independent SMART acceptance criteria and status. Routine follow-up reporting references its original change; no new milestone just to report.
- Functional delivery packages are catalog-local stepNNNN, numbered monotonically. Infrastructure packages are iNNN, numbered independently. The upstream CBPF step pin in ci.yml is a dependency identity, not a catalog milestone. Group related changes; do not make a new step for every PR, minor correction or retrospective. Do not invent a tag/archive mechanism for milestone identifiers or add CI schema fields for them. The separately approved branch-retirement archive is not a milestone.
- One active coherent delivery per workstream. Keep the [live plan](../../notes/plan.md) current, link one controlling issue, and identify the step or infrastructure number plus change IDs in each PR. Separate experiment branches from acceptance branches. Record outcomes even when rejected; close rejected diagnostics and explicitly defer unrelated candidates with restart conditions.
- Start from current DEV, follow AGENTS.md branch selection and merge policy. Preserve the existing exact-head acceptance, permanent regression, complete promotion and Pages gates. Never relax an acceptance criterion to hit performance goals. Do not advance to MAIN with unresolved correctness or integration blockers.

## Completion and reporting

Record working checkpoints in the controlling issue/PR and change document. Only after required permanent acceptance, write one retrospective at docs/dhf/history/reviews/stepNNNN-topic.md or iNNN-topic.md, as a Markdown-only follow-up. Include scope, exact PRs and revisions, independent proof and qualification run IDs, actual timing, errors and repeated work, waits and unknown measurements, decisions, rejected experiments, remaining risks and next steps. A report does not advance a step, change the upstream pin or republish a snapshot. Retain all historical evidence.

Work in substantial coherent batches (normally about 30 minutes when the execution session permits). Continue useful independent approved work during CI; do not idle to fill time, promise background work or claim unmeasured duration. Stop at a genuine blocker, scope boundary or execution limit and report it. No unrelated implementation while stabilization is active.

## Documentation boundaries

Only DHF and Notes belong directly below `docs/`. Current engineering guidance belongs in DHF architecture; accepted evidence and dated investigations belong in DHF history. Keep one current requirement source and one final review per delivery. The live plan lists open work and links its controlling issues. Put agent instructions in root AGENTS.md and task-specific procedures in `.agents/skills/`. Keep user-facing model descriptions beside each model. Do not create compatibility directories or duplicate working notes. Preserve old revisions through Git history.
