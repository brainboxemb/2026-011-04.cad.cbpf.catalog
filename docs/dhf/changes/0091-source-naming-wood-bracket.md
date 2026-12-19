# Change 0091 — Wood display and Corner Bracket module naming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Normalize reusable filenames for Wood V1/V2 and Corner Bracket.

## Previous situation and problem

Seven mixed-case module names remained in these separate design owners.

## Implemented changes

Renamed six wood assembly/material/part modules and CornerBracket.py atomically. Five exact blobs retained; two assembly modules changed only module references. Updated five entrypoints, three metadata files and one source link.

## Verification method

Ran three Corner Bracket variants and both cabinet cases under original independent contracts including edits, references, material, assembly and persistence checks.

## Verification results

All five full cases passed in 63.30 s CAD / 74.91 s pipeline. Permanent gates and cleanup passed.

## Deviations and limitations

Windows execution remains unverified. No physical design, public class/ID, owner hierarchy or controlled performance change.

## Conclusion and acceptance

Accepted via [#356](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/356) at `1bd42ea4cb39859289e90b0ccc80edd8e348719f`. Two cabinet designs remain independent.

## Remaining work

Preserve owner-local geometry and apply naming convention without compatibility aliases.

## Evidence

Historical runs: [48505618327](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48505618327), [48506916628](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48506916628), [48506930830](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48506930830), [48506920983](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48506920983).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0091-source-naming-wood-bracket.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351. Continue accepted snake_case reusable Python module naming.

### Scope

Rename the six V1/V2 assembly, material and part modules and CornerBracket.py. Change only module imports, qualified module references and live source links. Keep physical class names, model IDs, owner directories, design parameters, independent references and qualification policy unchanged. Do not retain duplicate aliases. Keep the two cabinet designs independent.

### Acceptance

Follow the mandatory Forge model-authoring skill and S128 guide. Review actual imports and owner verification: CB-01–06 across three variants, V1-01–08, V2-01–08. All five full cases must retain existing edit, persistence, geometry, material, assembly and reference checks. No change to process flags or toolchain pins. Record Linux results separately from untested Windows compatibility.
