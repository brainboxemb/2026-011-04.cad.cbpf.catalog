# Change 0142 — Correct Simple MFT construction description

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Make published construction prose match accepted worktop source.

## Previous situation and problem

Metadata still described historical 59 circle-profile cut, eight absorbed circles and last corner chamfer, while actual CAD changed.

## Implemented changes

Updated model.yml and page.md to describe four stock chamfers first, one revolved 0.5 mm lead-in, 9×7 pattern with 12 omissions and eight independent slots. No model or reference change.

## Verification method

Ran Pages tests and permanent DEV gates. The intended live check was rendered source prose and unchanged public ID/downloads.

## Verification results

Exact candidate CI and permanent ordinary/independent DEV checks passed. Source/presentation scope limited to two stale descriptions; retained original metadata design basis.

## Deviations and limitations

No separate live rendered-page evidence independently recovered for this rewrite; successful CI is not proof of actual website display. Desktop #420 symptom not resolved. Counts describe historical revision, not later 46-hole design.

## Conclusion and acceptance

Accepted via [#426](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/426) at `af455eff66a5764079c3e24f38448b88d0e3b92c`.

## Remaining work

Keep descriptions synchronized with subsequent 0146/0147; confirm desktop issue separately.

## Evidence

Historical runs: [48890923666](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890923666), [48891071324](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48891071324), [48891084758](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48891084758), [48891074758](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48891074758).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0142-mft-presentation-correction.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Refs #420 and Changes 0135/0138, DEV `bd09582acd50ee90d4a5ede5194a1379d1d2ea55`. Presentation only. The published model.yml stages and page.md still described the historical 59 circle-profile cut, eight absorbed circles and a final corner chamfer; the actual accepted source now uses four stock chamfers first, one revolved dog hole and a 9 × 7 feature pattern with twelve exclusions, then eight independent slots. The published model source was already current. Correct the two stale descriptions and the 0.5 mm top lead-in; preserve the photo-derived dimensions, reference assets, source, test contracts, parameters and pin.

Acceptance: Pages module tests, inspect the exact rendered DEV page for current construction prose and unchanged public model ID/downloads. Existing permanent branch selection and verification policy unchanged; no CAD source or independent reference change. No MAIN promotion. The reported desktop warning remains tracked under #420.
