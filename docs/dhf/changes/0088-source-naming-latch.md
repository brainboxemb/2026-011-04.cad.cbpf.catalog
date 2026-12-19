# Change 0088 — Model module naming: Latch family

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Establish lowercase snake_case for reusable Python filenames.

## Previous situation and problem

Mixed-case reusable filenames complicated consistent flat imports. Physical class names should not be changed merely to normalize filenames.

## Implemented changes

Renamed Latch.py and LatchHook.py to latch.py and latch_hook.py in one Git tree. Preserved original module blobs, updated two entrypoints and live metadata/README. Added filename rule to mandatory guidance.

## Verification method

Screened 98 maintained Python files for direct imports and checked case-folded destination uniqueness. Ran original Latch and Latch Hook full verification, including both STEP references and nominal reopens.

## Verification results

Exact two-owner candidate and permanent ordinary/independent DEV gates passed. No source geometry blob changed. Separate CAD and pipeline durations are not recorded in this change.

## Deviations and limitations

Linux CI does not establish Windows behavior. Directory and physical class acronym normalization were excluded. No performance effect demonstrated.

## Conclusion and acceptance

Accepted via [#353](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/353) at `ab9bc5de4b9945212072dd6f4c43a7876307ab7c`. Establishes filename rule, not a physical rename.

## Remaining work

Continue coherent owner groups; keep aliases out and verify Windows execution separately.

## Evidence

Historical runs: [48502237531](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48502237531), [48502439774](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48502439774), [48502458670](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48502458670), [48502443468](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48502443468).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0088-source-naming-latch.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351, source audit #133. First coherent filename migration.

### Objective

Establish one rule for reusable flat Python modules: lowercase snake_case.
Preserve physical class, definition, occurrence and parameter names. The
existing model.py and named variant entrypoints remain unchanged.

### Scope

Rename Latch.py to latch.py and LatchHook.py to latch_hook.py in their
respective owners. Update imports and live source links; preserve the
geometry modules byte for byte, references and verification criteria.
Do not rewrite historical records. Owner directory changes and acronym
normalization of physical class names are outside this first migration.

Read AGENTS.md, the Forge authoring skill, pinned S128 model-authoring guide,
the Latch and Latch Hook entrypoints and verification specifications.
The guide permits ordinary imports from unique configured flat module
names. No modeling API or construction changes are needed.

### Acceptance

Check the flat import inventory for case-folded collisions and declared
consumer dependencies. Change filenames and imports together in one Git
tree; no alias modules or duplicate files. Run full Latch LA-01–LA-05 and
Latch Hook LH-01–LH-05, including retained STEP and nominal reopens. Keep
original definitions, geometry, material and sheet checks. Record Linux
qualification separately from Windows compatibility; do not claim a
Windows run from Git path inspection alone.
