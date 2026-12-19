# Change 0065 — Sheet-metal source quality

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Replace coordinate-picked sheet edges with public semantic selections.

## Previous situation and problem

Fixed XYZ edge picks obscured the physical flange/hem choices. M8 fold and pattern setup needed clearer explanation.

## Implemented changes

Applied TOP+FRONT/BACK, TOP+RIGHT and TOP+LEFT in the original sequence. Documented bracket and rail cross sections and positive initial pattern count; M8 executable source unchanged.

## Verification method

Ran original bracket and M8 consumer inventory, retaining STEP, twenty bracket edits, thickness reopen, bend allowances and 37 rail/assembly edits.

## Verification results

Five cases and 57 edits passed in 87.01 s CAD / 98.19 s pipeline. No non-comment rail source lines changed. Permanent checks passed.

## Deviations and limitations

No new library capability, manufacturing unfold proof or controlled speed comparison. Parked owners not automatically rerun.

## Conclusion and acceptance

Accepted via [#315](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/315) at `603e3b9bda05f8732f1ce32e33cdfd06ebd940d1`. Original physical contract retained.

## Remaining work

Prefer semantic selection where supported; retain fold datum until equivalent evidence exists.

## Evidence

Historical runs: [48344272212](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344272212), [48344878820](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344878820), [48344900420](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48344900420). See the [accepted delivery review](../history/reviews/step0038-sheet-metal-source-quality.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0065-step0038-sheet-metal-source-quality.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0038; #5, #133 A06. Base DEV 6dc163e4, CBPF S128.

### Objective and limits

Use the accepted S122+ public cardinal/Anchor selectors for the actual
Sheet Metal Bracket, replacing fixed XYZ picks. Explain the flat blank,
edge selection and bend order directly in code. Add the source diagrams
and valid-initial-pattern authoring rule to MountingRailM8 without changing
its executable expressions. No other sheet-metal geometry or API change.

### Checkpoints

1. Compare exact S128 library source fixture
   tests/integration/source/test_sheet_bracket_selection_source.py,
   accepted #5 handoff and current actual bracket.
2. Adopt TOP+FRONT/BACK, TOP+RIGHT, TOP+LEFT in the original sequence.
   Retain the source polygon, dimensions and native rule.
3. Add ASCII top view and comments to bracket; add folded/developed
   cross-section, pattern stations and initial-size comments to M8.
4. Full existing bracket suite and actual M8 consumers on same pin.
   Independent nominal STEP, 20 bracket changes and thickness reopen,
   four bends/allowances; M8 37 existing edits. No new test machinery,
   tolerance, reference, process flag or publication change.
5. Merge policy and permanent gates; report actual source changes.
