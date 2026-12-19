# Change 0102 — Human-readable catalog titles

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Use ordinary engineering titles in catalog presentation rather than concatenated Python names.

## Previous situation and problem

Website labels such as CsgCube and BasicHub75Screen2Panel were difficult to read and mixed source identity with presentation.

## Implemented changes

Updated eight model.yml files with readable titles and related prose/alternative text. Extended existing Pages metadata test to cover all public variants including parked owners, excluding qualification-only cases.

## Verification method

Compared intended metadata strings and unchanged CAD/ci.yml/reference/expectation blobs. Ran Pages and CI module suites and permanent checks.

## Verification results

59 Pages and 138 CI tests passed. Exact candidate and permanent gates and cleanup passed; no CAD source changed.

## Deviations and limitations

Pages rendering remained frozen; no live website observation or Windows execution demonstrated. No product identity or geometry change.

## Conclusion and acceptance

Accepted via [#367](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/367) at `d48842865b64afcd0fb32c2aac2b9aa40b0c8a6f`. Readable presentation metadata established.

## Remaining work

Verify actual published titles after publication restoration; preserve physical acronyms and identifiers.

## Evidence

Historical runs: [48520612867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48520612867), [48520915747](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48520915747), [48520933152](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48520933152), [48520919123](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48520919123).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0102-catalog-display-titles.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351. Complete the presentation-name review after the source path normalization. Current model metadata contains Python-style names such as CsgCube, SamplePlate, CornerBracket, FlexBenchDog, GuideRail and BasicHub75Screen2Panel. These are website labels, not Python identifiers.

### Scope and design impact

Use ordinary engineering titles with spaces and consistent capitalization: CSG Cube, Sample Plate, Corner Bracket, Flex Bench Dog, Guide Rail, Basic HUB75 Screen (5-Panel / 2-Panel), and Simple MFT Assembly. Preserve acronyms, dimensions, product names and variant distinctions. Edit only presentation labels and their human-readable prose/alternative text in the affected model.yml files; retain deliberate references to Python classes where relevant. Do not rename physical CAD definitions, occurrences, parameters, public IDs, aliases, source paths or reference files. No CAD construction or verification change. No publication or model activation.

### Checkpoints

1. Review the existing owner metadata and Pages metadata adapter; use the complete public variant inventory rather than the temporarily active subset.
2. Update the eight affected model.yml files. Verify that only intended human-facing strings change; all ci.yml, CBPF sources, expected values and reference blobs remain identical.
3. Extend the existing Pages metadata test to check all configured public variants, including parked owners, and require human-readable titles. Qualification-only cases remain excluded. No new framework. Run the existing Pages and CI module tests on the exact candidate; inspect any metadata failures rather than disabling the checks.
4. Integrate with the normal /merge path after a successful candidate. Confirm independent permanent qualification and branch cleanup. Actual generated-site rendering and Windows CAD execution are outside this metadata-only change and the publication freeze remains in effect.
