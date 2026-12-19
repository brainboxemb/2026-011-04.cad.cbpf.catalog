# Change 0212 — Verify fixed products without artificial parameter edits

| Field | Value |
| --- | --- |
| Status | Fixed worktop pilot accepted on DEV and MAIN; wider audit parked |
| Author | ChatGPT, at maintainer request |
| Decision | Make the fixed MFT worktop a pilot |
| Issue | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559) |
| Base revision | `7590a396d82e98548ee1abc05e690a269634ece5` |
| Dependencies | Existing model probe and exact promotion evidence; CBPF S159 |

## Objective

Allow a genuinely fixed product to be verified without inventing adjustable dimensions or parameter edits. Use the fixed MFT worktop as the pilot.

## Previous situation and problem

The previous runner required every named model test to change a parameter. The fixed worktop exposed seven dimensions and performed eight edit transactions even though the intended product is a fixed board. Its historical boundary comparison was attached to an unrelated edit.

## Implemented changes

The existing model probe supports an explicit nominal observation on a reopened saved document. Promotion validates this evidence for fixed products with an empty parameter table, and still rejects empty tests. Both worktop entrypoints collect the reusable component with fixed numeric inputs; the reusable factory and consuming assembly contracts remain unchanged.

## Verification method

Test valid fixed nominal observations, unexpected parameters, missing or malformed evidence and empty tests. Inspect both saved worktop targets and verify the independent 805 × 555 × 18 mm geometry, 46 dog holes on the 76 mm grid, eight slots, lead-ins, corner bevels, material and historical boundary proof. Run the full 82-case catalog and permanent gates.

## Verification results

| Full verification sample | Standalone worktop | Assembly worktop export | Standalone edits |
| --- | ---: | ---: | ---: |
| Before (50242487602) | 70.70 s | Not stated | 8 |
| Scheduling update only (50251706605) | 45.74 s | 7.12 s | 8 |
| Fixed candidate (50252934510) | 10.97 s | 9.55 s | 0 |
| Fixed permanent DEV (50277865689) | 7.74 s | 6.47 s | 0 |

Both worktop targets expose zero user inputs. Independent geometry passed. The complete MFT assembly retained its four edit transactions at this revision. Full candidate and permanent gates passed.

## Deviations and limitations

The 89.1% observed standalone reduction from the first sample is not a controlled attribution: the intermediate sample already varied substantially. The fixed contract is appropriate for this worktop, not a general reason to remove useful product adjustments. Physical fit and saw safety were not tested.

## Conclusion and acceptance

Accepted on DEV and MAIN as the fixed worktop pilot. Artificial edits were eliminated while retaining the independent nominal contract. The general model-by-model parameter audit was parked by the maintainer.

## Remaining work

Retain useful wood thickness, cabinet depth, side-panel depth and rail length adjustments. Changes 0214, 0216 and 0217 have separate acceptance records. Do not resume a general parameter-removal campaign without a concrete product requirement.

## Evidence

Candidate #560: [50252934510](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50252934510) (350 build, 220 CI tests; 82 cases). Ordinary DEV [50277840800](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50277840800); independent [50277865689](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50277865689); promotion #563 [50280395121](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50280395121); permanent MAIN [50283791143](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50283791143); MAIN Pages [50284441572](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50284441572) / [50284587033](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50284587033) / [50284653475](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50284653475). DEV `38bc46e18e8f2ceb599feea11ed5aa7be1a9458a`; MAIN `c0c353e5e56b5676605fec5fa498a8c9ff11bf13`.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0212-fixed-product-verification.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | A fixed contract with an explicit empty parameter map must support a model-owned nominal check on the reopened saved document. |
| R2 | A successful named test must record a real edit or, for a fixed independent test, a real nominal observation. Empty tests must still fail. |
| R3 | Promotion must reject missing or malformed nominal evidence, unexpected user inputs, failed tests and incomplete selection. Existing edit evidence and shared assembly evidence retain their rules. |
| R4 | Both standalone worktop targets must expose zero user inputs. Their 805 × 555 × 18 mm geometry, 46 dog holes on the 76 mm grid, eight slots, top lead-ins, corner bevels, material and independent historical boundary checks must remain unchanged. |
| R5 | Reusable component configuration and all consuming assemblies must retain their current geometry, behavior, test selection and parameter contracts. |
| R6 | Record the actual transaction count and timing without treating summed worker durations as wall-clock gains. |


### Out of scope

No removal of useful cabinet inputs, assembly-level thickness edits or
rail length thresholds in this pilot. No changed product geometry, dimensional
limits, pin, scheduler, workers, CI gates, historical reference or new test
framework. Physical saw clearance remains unverified.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R2 | Existing probe tests plus fixed nominal single-body and assembly tests, unexpected parameter and empty-test negatives | Saved document reopened, real geometry and parameter table recorded, zero parameter changes; negatives fail |
| R3 | Existing promotion bundle tests plus nominal evidence and malformed evidence controls | Exact selected names and passing evidence required; fixed nominal only; prior edit evidence accepted |
| R4 | Both actual worktop targets and nominal independent profile/reference proof | Zero public inputs; nominal dimensions within 0.01 mm, analytical volume within 0.05 mm³; existing opening, seam and historical limits unchanged |
| R5 | All build and CI tests and full 82-case catalog candidate, permanent independent DEV and MAIN gates | Existing consumers and test selection pass; no missing evidence |
| R6 | Exact candidate and permanent performance reports | Worktop transactions 8 → 0; actual elapsed time recorded separately |


### Risks and rollback

Automatic root parameter binding may differ from the documented expectation.
The explicit empty parameter contract detects any published input. Do not hide
inputs using unqualified API workarounds. The nominal evidence must contain a
measured saved body inventory and exact parameter table; an empty test remains
a failure. Restore the prior source and contracts through the normal merge
procedure if any physical expectation or existing evidence fails.
