# Change 0146 — Remove five central MFT dog holes

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Remove center and four axial-neighbor dog holes as explicitly requested.

## Previous situation and problem

Historical 51-hole layout did not match maintainer's corrected central-cross omission.

## Implemented changes

Retained twelve diagonal omissions and added five central ones (17 total, 46 holes). Shifted seed to lower-left station with start alignment because S139 pattern cannot suppress seed. Retained one revolve, one pattern, stock chamfer first, eight slots. Updated layout SVG and descriptions.

## Verification method

Independently removed five circular loops from historical profile and applied lead-in delta; retained 46 cones/bores, 16 slot ends, original historical STEP, eight standalone/four assembly edits and installed dog checks.

## Verification results

Expected nominal volume 7425434.758476845 mm³, restored material 28314.258288948 mm³ versus previous beveled board, net 27907.029341226 mm³ versus historical STEP. Exact full CI and permanent gates passed.

## Deviations and limitations

Intentional physical design change, not equivalence to former board. Prior promotion #430 closed; no promotion of incorrect design. Separate acceptance timing not provided. No physical manufacture proof.

## Conclusion and acceptance

Accepted via [#432](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/432) at `16865faf83892ad8a8b60d1e20b41d1966c5364d`.

## Remaining work

Qualify separate 1 mm top chamfers before renewed promotion (0147).

## Evidence

Historical runs: [48954000299](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48954000299), [48954510144](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48954510144), [48954518945](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48954518945), [48954511739](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48954511739).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0146-mft-central-cross.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

#431, maintainer approved 2026-12-12. Base DEV `c65bcd1ac2aa249c41642d128c6893badf9a7b77`, CBPF S139 / SolidCraft 0.61.0. Screenshot identifies center and four axial neighbours. Keep twelve diagonal omissions and eight slots; 46 bores with existing lead-ins, no other physical or parameter changes. Shift the seed to the lower-left station with a positioned XZ plane and start alignment, because the documented S139 feature pattern cannot suppress the original. Read pinned revolve, plane move and rectangular pattern contracts and examples. Keep one direct revolve and one feature pattern, chamfer stock corners first.

Independent current geometry: 46 cylindrical bores, 46 cones, 16 slot ends, nominal volume 7425434.758476845 mm³, restored material 28314.258288948 mm³ versus previous beveled board. Historical unchamfered STEP and 51-hole profile unchanged; analytically remove five historical circular loops to obtain the corrected prism, then apply lead-in boundary delta. Net restored volume versus historical STEP 27907.029341226 mm³. Keep all existing tolerances, eight standalone and four assembly edit transactions and complete historical/current boundary verification. Preserve installed dog station and every other assembly requirement. Update 2D expected layout and current descriptions. Require exact full candidate, permanent DEV ordinary/independent checks and Pages. Previous MAIN promotion #430 closed; no promotion of incorrect geometry. New promotion only after corrected DEV acceptance.
