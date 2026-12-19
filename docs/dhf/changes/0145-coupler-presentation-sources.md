# Change 0145 — Show shared HUB75 coupler sources

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Expose the shared mounting and reference modules on all public coupler pages.

## Previous situation and problem

The new mounting module was necessary for every coupler and the Center supplementary list lacked shared reference features.

## Implemented changes

Declared both shared modules once in root metadata, removed redundant variant entries and explained revolved screw seats, locator and optional blind holes. Kept variant-specific dependencies.

## Verification method

Ran existing Pages tests and permanent gates; intended live verification covers ten pages showing both actual code tabs.

## Verification results

Exact candidate CI and permanent ordinary/independent DEV passed. Metadata integration confirmed; CAD source/reference unchanged.

## Deviations and limitations

Actual rendered ten-page inspection is not independently recovered during rewrite. No CAD performance effect or new model qualification implied.

## Conclusion and acceptance

Accepted via [#429](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/429) at `c65bcd1ac2aa249c41642d128c6893badf9a7b77`.

## Remaining work

Retain actual shared source inventory; verify rendered tabs when changing presentation.

## Evidence

Historical runs: [48950837250](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48950837250), [48952259198](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48952259198), [48952268201](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48952268201), [48952260816](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48952260816).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0145-coupler-presentation-sources.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Step0045, #415. Base DEV `34f7b4791132992a2feb7782b49adf2a3cf2f977`. The mounting module introduced by Change 0140 and extended by 0144 is a required source dependency of all ten public couplers. The reference-feature module is shared by all three families but was missing from the Center supplementary file list.

### Objective and acceptance
Declare both shared modules once in root model.yml source_files, retain appearance and dimension files, preserve each variant's own family and tube dependencies, remove redundant variant declarations of the reference module. Explain that the screw seat, locating pad and pin, and optional rear blind holes use dimensioned revolved sections. No CAD source, reference, tolerance, variant ID, pin, pipeline or renderer change. Run the existing Pages tests; after permanent DEV publication check all ten rendered pages for both shared source tabs and actual code content. Preserve normal DEV gates; no MAIN promotion.
