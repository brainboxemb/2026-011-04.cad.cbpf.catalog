# Step0034 — MFT physical model names

## Objective

Use physical product names for the mounting rail and corner assembly instead of implementation-oriented class names.

## Previous situation and problem

The maintainer identified naming defects that had escaped earlier source-quality reviews.

## Implemented changes

Renamed the reusable rail and corner assembly to MountingRailM8 and MFTRailCornerAssembly. Updated active imports, metadata, README and the assembly definition-name witnesses without changing model IDs or physical operations.

## Verification method

Ran standard and short rail edits, edited reopens, bracket and both assembly checks; inspected live imports and ownership expectations.

## Verification results

All cases passed: standard rail 28 edits, short rail two edits, bracket ten, corner three and Simple MFT four. CAD batch 83.74 s, pipeline 94.58 s. Short rail took 3.45 s.

## Deviations and limitations

Broad connector scans exceeded the call limit; targeted live files were checked, not an exhaustive catalog rename audit. No geometry, tolerances or reference bytes changed. No speedup claimed. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for naming consistency. Prior source-review conclusions were incomplete on this point.

## Remaining work

Check physical naming and owner interfaces explicitly in source review before qualification. Evaluate automatic transverse-pattern suppression separately in step0035.

## Evidence

Accepted on DEV on 2026-12-09; #303, Change 0061, PR #304.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full | f9f265fc / [48332797472](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48332797472) | Five cases, 47 edits passed |
| DEV primary | 48333743424 | Passed |
| DEV qualification | 48333764997 | Passed |
| Cleanup | 48333747854 | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0034-mft-model-names.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
