# Agent guidance

This repository owns the standalone CBPF CAD catalog. Do not change the
historical SCPF catalog or upstream CBPF internals as part of catalog work.

## Start work

1. Read the [open work plan](docs/notes/plan.md) and
   [development policy](docs/dhf/architecture/development-policy.md).
2. Reserve a unique numbered change before substantive work. Use the
   [change-report skill](.agents/skills/change-report-authoring/SKILL.md)
   for proposals, change records and final reviews.
3. Start a short-lived branch from current DEV. Set root `build.yml.branch`
   to that exact branch and select the required modules, models and tasks.
   Use `all` for the whole discovered active inventory, not a copied list.
4. For CAD source work, explicitly read the
   [Forge authoring skill](.agents/skills/forge-model-authoring/SKILL.md),
   pinned upstream authoring guide and applicable public API records.
   For infrastructure work, preserve the accepted template architecture; read the
   [repository architecture](site/content/architecture.md) and
   [CI manual](docs/dhf/architecture/ci.md).

## Integration and acceptance

- Temporary branches use the configured prefixes and target DEV or isolated
  EXP. DEV to MAIN is promotion; MAIN to DEV is only for real MAIN-only
  content. Never merge EXP into DEV/MAIN or generated branches into source. Never reset or force-push EXP.
- **Every source integration uses the PR comment `/merge`.** Never call the
  direct merge API, enable auto-merge, use UI merge or choose a merge method.
  Repair a failing merge-policy path instead of bypassing it.
- Preserve exact-head checks, permanent verification and full promotion
  gates. Do not activate unaccepted models on permanent lanes. Ordinary
  DEV builds do not substitute for independent qualification.
- Let the existing cleanup module retire branches. Protect open PR heads
  and bases, permanent/generated refs and unarchived unmerged work.
  See the CI manual for archive and recovery commands.
- Record evidence and deviations in the controlling change/issue and final
  review. Do not assign new milestones to retrospective documentation.

## CAD source and verification

- Follow the shared [Python style](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/python-coding-style.md)
  and [engineering principles](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/engineering-principles.md).
  Use the Stepdown Rule and plain engineering English. Review actual model
  source as well as geometry.
- Each physical owner has model-local `ci.yml`, `model.yml`, `cbpf/`,
  `verify/` and applicable `reference/`. Keep its existing public IDs,
  physical class names and independently retained geometry. Do not create
  duplicate owners or reuse design-specific geometry merely to avoid duplication.
- Use only the documented public CBPF API at the immutable root pin.
  Normal model code uses `from cbpf import *` and short ordinary imports;
  never import private CBPF internals or issue raw backend commands. Report
  missing public capabilities upstream. Follow the authoring skill for
  geometry, construction order, parameters, placement and naming.
- Keep reusable module names unique lowercase snake_case (including
  case-folded names), classes PascalCase and owner directories lowercase
  snake_case. Preserve acronyms in physical names and labels. Do not import
  entrypoint `model.py` as a library.
- Every eligible owner has a portable `cbpf/proj.yml`: schema 1 for a
  single entry, schema 2 named targets for multiple public variants in
  CI order. Exclude qualification-only cases. Declare transitive import
  directories and owner dependencies; no implicit permission grants.
- Keep model verification independent: mirrored `verify/*.expected.yml`
  and necessary `*.verify.py`, with one current design specification in
  `verify/verification.md`. Generic API/runtime mechanism tests belong
  upstream. Never copy observed geometry into expectations or relax
  limits to obtain green CI. Read the
  [verification guide](docs/dhf/architecture/verification.md) and
  [strategy](docs/dhf/architecture/verification-strategy.md).
- Preserve independent reference bytes and Git-blob pins in owner-local
  `reference/`; document origin, retrieval and regeneration. Historical
  SCPF source is not an active CBPF dependency.

## Infrastructure and publication

- Preserve one architecture: each Python capability owns its
  `modules/<id>/ci.yml`, package, source and tests. No root-level Python
  tests or central Python model registry. Declare impact and dependencies
  in the owning item.
- Workflow YAML is orchestration; executable policy belongs in tested
  modules. Initial checkouts specify exact ref, depth 1, no tags and
  credential policy. Recover only required ancestry. Keep workflow
  documentation and tests in sync.
- Root `ci.yml` owns the immutable CBPF commit, runtime and execution
  settings. Qualify every active owner for a dependency pin change.
  `process: false` owners remain parked outside explicit work requests;
  qualification-only cases are never public products.
- Generate artifacts below `build/`. Permanent CAD builds publish only
  their generated scope. Pages render separately; the trusted MAIN writer
  validates the exact package. Independent qualification never publishes.
  Model-specific presentation lives with its owner; no model-name branches
  in shared layouts. See the architecture and manuals for exact rules.

## Documentation ownership

Only `docs/dhf/` and `docs/notes/` belong directly below `docs/`.
Use the [DHF index](docs/dhf/README.md) to locate current engineering
guidance, controlled changes and historical evidence. Notes contains the
open work plan, not completed deliveries or duplicate architecture.

Keep this file an actionable set of agent rules. Put model construction
guidance in the authoring skill, report guidance in the report skill,
technical contracts in DHF, and product requirements/provenance beside the
model. Link instead of repeating. Remove obsolete instructions; retain
historical evidence through numbered records and immutable Git links.
Use clear dimensions and plain language; do not dump work logs into current
guides or model specifications. Do not retain redirect-only model documents;
link historical records directly from the current contract.

## Continuous work and reporting

Continue the agreed task through implementation, verification and integration
within the available session; work on independent in-scope items during CI.
Do not stop merely for a status report or restart CI without a technical
reason. Stop for a real decision, blocker or execution limit. Never promise
unattended work or invent labor duration. Do not expand scope to fill time.
Report actual run/step durations, failures, retries, unknowns, decisions and
remaining work using the [final review standard](.agents/skills/change-report-authoring/SKILL.md#7-final-engineering-review).
