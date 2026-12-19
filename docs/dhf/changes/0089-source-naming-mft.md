# Change 0089 — MFT model module naming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Apply the reusable module filename rule to the MFT consumer group.

## Previous situation and problem

Three mixed-case module names remained across reusable rail, worktop and bench dog sources.

## Implemented changes

Renamed FlexBenchDog.py, MountingRailM8.py and SimpleMFT.py to lowercase snake_case, keeping exact blobs. Updated seven imports, three live source_files fields and one verification source link atomically.

## Verification method

Screened 98 maintained Python files and 62 MFT live text files; checked flat-root collision absence. Ran original six-owner/seven-case qualification including rail short case and both assemblies.

## Verification results

Seven full cases passed; permanent ordinary/independent DEV gates and cleanup passed. No physical class, independent reference or geometry change. No separate timing reported in this record.

## Deviations and limitations

No Windows run. Guide Rail import architecture excluded. Permanent gate success does not imply parked model cases reran. No measured speedup.

## Conclusion and acceptance

Accepted via [#354](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/354) at `afde15458fc40f51ca65c670eb69bdeb3c59eb61`. Filename migration complete for this group.

## Remaining work

Keep stable public IDs and historical paths; investigate Guide Rail import architecture separately.

## Evidence

Historical runs: [48503277951](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48503277951), [48503711324](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48503711324), [48503724566](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48503724566), [48503714842](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48503714842).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0089-source-naming-mft.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351, follow-up to accepted Change 0088. Apply the established
lowercase snake_case module convention to the MFT consumer group.

### Scope

- FlexBenchDog.py → flex_bench_dog.py
- MountingRailM8.py → mounting_rail_m8.py
- SimpleMFT.py → simple_mft.py

Keep the three geometry blobs byte-identical. Update module imports in
their entrypoints and the short rail case, MFT rail corner bracket,
MFT rail corner assembly and Simple MFT assembly. Update live source
metadata and source links. Do not change class names, model IDs,
physical definitions, design, independent verification, pin or process.
Historical source paths remain historical. Guide Rail import architecture
is a separate issue (#119); do not change it here.

### Review and acceptance

Read AGENTS, the mandatory Forge skill and pinned S128 model-authoring
guide, actual imports and all six owner verification specifications.
The flat source import inventory covers 98 CBPF files; no other direct
imports of the three renamed modules were found. Review the 62 live
text files in the MFT owner group for path references and check unique
case-folded reusable filenames. Apply the migration atomically without
duplicate aliases.

Full seven-case qualification: Flex Bench Dog (FB-01–05), Simple MFT
(MFT-01–05), Mounting Rail M8 nominal and short (MR-01–06), MFT rail
corner bracket (MB-01–05) and both consumers (MC-01–04, MA-01–05).
Retain original independent geometry/profile/STEP, parameter edits,
save/reopen, configurations and material/assembly checks. Record Linux
qualification separately from Windows compatibility.
