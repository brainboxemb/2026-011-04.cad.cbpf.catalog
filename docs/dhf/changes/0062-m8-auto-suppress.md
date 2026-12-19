# Change 0062 — Actual folded M8 rail automatic suppression

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Use automatic suppression of the short rail's transverse opening pattern.

## Previous situation and problem

The rail used an explicit switch. Direct construction at a size too short for a positive initial pattern was incorrectly treated as a required capability.

## Implemented changes

Enabled auto_suppress with a nonnegative count on the exclusive transverse sketch pattern. The short case starts at valid 250 mm and explicitly edits to 50 mm before save; the reusable component does not silently enlarge. The owner clarified that initial 50 mm construction is not required.

## Verification method

Checked standard and short rail with existing 30 edits, opening and fold geometry, reopens and both consuming assemblies. Corner linked rails cross the suppression threshold.

## Verification results

Final four cases and 37 edits passed in 66.20 s CAD / 80.19 s pipeline. The 50 mm rail had one round opening, one longitudinal slot, no transverse opening, four bends and volume 3951.400313430594 mm³ within existing limits. Permanent gates passed.

## Deviations and limitations

Repeated full runs followed documentation and concurrent integration conflicts. Upstream #803 was withdrawn because the positive initial count is intentional. Direct initial 50 mm construction was not demonstrated. No controlled performance gain.

## Conclusion and acceptance

Accepted via [#306](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/306) at `619b93da2760d1a5ad6986e3aa0aba02d1db8f2d`. No upstream pin or physical design change.

## Remaining work

Retain initialization contract and independent suppression identity checks. Settle shared work request conflicts before full CI.

## Evidence

Historical runs: [48334076174](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48334076174), [48338215598](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48338215598), [48339147302](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48339147302), [48340043984](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48340043984), [48340071108](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48340071108), [48340054599](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48340054599). See the [accepted delivery review](../history/reviews/step0035-m8-auto-suppress.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0062-m8-auto-suppress.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

#305; reserved on DEV 7a9f6344f949c03861e6ef1dc1c1e6cb0d2cab8e; S128. Candidate adoption after consumer qualification.

The maintainer requests a tested 50 mm actual rail and the new automatic
pattern option. Existing explicit-switch model passes direct 50 mm and
native 50→100→50 (run 48332797472). S127 requires positive initial count:
a later zero suppresses the exclusive cut. This is an intentional
contract, not missing support for subsequent 50 mm native edits.

Evaluate count=max(0,...) and auto_suppress=True with no explicit
feature switch, on the actual folded component. Author the short-stock
entry at its valid 250 mm default, explicitly set 50 before save, then
reuse all 30 existing native edit tests, exact openings, folds, volume
and reopens. Do not silently enlarge inside the reusable component.
Maintainer clarification 2026-12-09: construct at dimensions that fit the
pattern initially, then edit the dimensions. Direct initial 50 mm construction
is not required. CBPF #803 was withdrawn; S127 remains unchanged.

Qualify the two actual consuming assemblies at their existing valid initial
sizes (corner rails 150 mm; MFT rails 1000/519 mm), including their existing
saved edits and independent placement, fit and geometry contracts. Check
linked rail edits through the zero threshold in the corner assembly. Keep
all independent references and tolerances unchanged. No pin, model-ID,
physical geometry, activation or publication change.
