# Change 0214 — Keep purchased HUB75 panel dimensions fixed

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN |
| Author | ChatGPT, at maintainer request |
| Decision | Keep the measured panel fixed; retain the shared component factory |
| Issue | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559) |
| Base revision | `40635ab4f41e68a708b2d28a8f512575d16dc8c8` |
| Dependencies | CBPF S159, Change 0212, existing assembly verification |

## Objective

Represent the specific purchased HUB75 module as fixed hardware, retaining its complete nominal independent geometry.

## Previous situation and problem

Detailed exposed eleven measured hardware dimensions as user inputs. Five edits and their restores required ten parameter transactions and four edited reopens. Changing mount positions or internal ribs would no longer represent the same purchased panel.

## Implemented changes

Collect Detailed from the existing component factory without selected-root numeric binding. Preserve the shared housing, Basic entrypoint, consumers and cabinet inputs. Retain the original nominal contract with an empty saved parameter table.

## Verification method

Inspect the saved table, all eight closed bodies, pose, material, interference, six blind bore axes, radius, floors and ends, nominal reopen and zero-loft check. Run both panel variants and all declared consumers, then permanent gates.

## Verification results

| Full Detailed panel | Before | Candidate | Independent DEV |
| --- | ---: | ---: | ---: |
| Model elapsed | 48.87 s | 10.42 s | 7.69 s |
| Parameter changes | 10 | 0 | 0 |

All 13 affected cases and 143 Pages tests passed. Nominal Detailed assembly contract remained byte-identical; Basic and consumers retained their source and contracts. Full candidate CAD 168.96 s / 185.96 s pipeline; independent DEV CAD 130.10 s / 147.12 s pipeline.

## Deviations and limitations

Different runner and batch conditions prevent a controlled speedup claim. Removed edits remain historical evidence. No physical panel fit, different hardware variant or cabinet parameter change was established.

## Conclusion and acceptance

Accepted on DEV and MAIN via #565 and #567. Both panel representations now have fixed saved dimensions; original nominal requirements passed.

## Remaining work

Retain useful cabinet inputs. A different purchased panel requires a separately specified variant rather than arbitrary adjustment of the measured module.

## Evidence

Before [50277865689](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50277865689); candidate [50287719000](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50287719000); ordinary DEV [50289279791](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50289279791); independent [50289306598](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50289306598). DEV `f2a8cf53978eebdc6f7997fc7a7e3fd5cce0fd8f`. MAIN promotion [50290006536](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50290006536) (755 tests, 82 full; 355.91 s CAD); permanent [50291355309](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50291355309) (82 baseline; 169.70 s CAD). MAIN `48787f36b683f31094dbb70952c359d0c67c3f74`; Pages [50292145145](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50292145145) / [50292246564](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50292246564) / [50292326233](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50292326233).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0214-fixed-hub75-panel.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Detailed and Basic must expose no editable user parameters in their saved documents. |
| R2 | Detailed must retain eight closed bodies, exact component pose and ownership, nominal bounds, volumes, appearance and interference requirements. |
| R3 | The six blind mounting bores must retain X = ±72 mm, Y = −152, 0, +152 mm, radius 1.5 mm, floor Z = 2 mm and upper end Z = 15 mm. |
| R4 | Retain the independent saved nominal document check, including the complete assembly observation, and the zero-loft assertion. |
| R5 | Keep the shared factory, Basic geometry, all eleven dependent CAD cases, cabinet inputs and pins unchanged. |
| R6 | Preserve the earlier edit evidence in Git and update the current model documentation to describe fixed hardware. |


### Out of scope

No new panel variant, geometry refactor, factory API change, cabinet
parameter removal, test framework change or reduced nominal tolerance.
No changes to the current TEST publication promotion #564.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R4 | Existing full saved-parameter verification | Empty user table, no edits, saved nominal assembly identities unchanged |
| R2 | Unchanged nominal Detailed YAML | Eight bodies; exact pose and ownership; ±0.0001 mm; ±0.05 mm³; appearance and interference pass |
| R3 | Existing cylindrical wall and floor inspection | Same six axes, radius, depth and floor; existing limits unchanged |
| R5 | Full candidate selection of panel, frame, screens, Wood V1 and Wood V2 | 13/13 CAD cases, unchanged consumer contracts |
| R6 | Pages tests and document/source diff | 143 Pages tests pass; historical geometry and edit evidence retained in earlier revisions |


### Risks and rollback

Automatic root collection could differ from the documented expectation.
The explicit empty parameter contract and full geometry checks must
detect this. Do not use a private binding workaround. Restore the earlier
entrypoint and contract through normal integration if the candidate
cannot satisfy the unchanged nominal requirements.
