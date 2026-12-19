# Change 0019 — i003 independent verification specification pilot

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; numerical tolerance redesign deferred |

## Objective

Correct the i002 requirement-approval error with one independent Bolted Flange verification plan and a justified routine regression selection.

## Previous situation and problem

i002 presented existing assertions, excessive numerical precision and engine observations as independent product requirements. The user rejected a lengthy research-style model document. Full Bolted Flange also performed 15 edits, more than required for routine regression.

## Implemented changes

Write a general verification strategy and a readable standalone Bolted Flange plan from nominal design inputs, independent calculations and explicit methods. Retain the existing executable numeric limits. Add TC-04, one combined transaction changing all eight inputs; full runs the existing 15 edits plus TC-04, regression runs TC-04 for this owner. Unconfigured owners retain all tests. Impacted DEV runs full for directly changed owners, regression for unchanged consumers or proven pure pin changes; shared inputs, unknown history and explicit full promotion retain full checks.

## Verification method

Review direct SolidCraft measurements, STEP inspection and independent design arithmetic separately. Exercise local geometry defect witnesses and the actual existing verifier. Verify regression selection and fallback with real Bolted Flange, Sample Plate and MFT controls; run full catalog and permanent gates. Keep geometry and numerical acceptance unchanged.

## Verification results

The local STEP inspection accepted the actual nominal flange and 15 independently constructed edited geometries. Seven deliberately defective geometries were rejected by the full existing assertions; the existing wall/ray/hole checks alone missed an extra Ø1 hole and a 2×2×1 pocket. The proposed wider volume band without extra-boundary checks was insufficient. Seven warm local repetitions measured median import and inspection 23.951 ms (build/export excluded).

The real regression control passed three models and nine edits (Flange 1, Sample Plate 4, MFT 4), with 359 host tests. Final full candidate passed 420 host tests, 52/52 CAD variants and 307 edits (368.94 s CAD, 389.17 s pipeline). Permanent DEV full passed all 52 cases and 307 edits (310.25 s CAD, 327.32 s pipeline).

## Deviations and limitations

The local OCCT witnesses are not SolidCraft negative qualification or parametric edit proof. No approval was given for the proposed 0.01 mm dimensional tolerance, derived volume bands or extra boundary checks. A host test initially failed due to escaped newlines; a later review corrected rename-sensitive history detection before integration. Premature reports interrupted work. Different runner samples do not establish a catalog-wide speedup.

## Conclusion and acceptance

Accepted via [#173](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/173) at DEV `4fdedd45ac093457285b2bc81f0ef957512b06ea`. The pilot plan and regression structure were approved; numerical limits and CAD geometry stayed unchanged. No MAIN promotion or general rollout was authorized.

## Remaining work

Resolve numerical tolerance and additional boundary evidence in #174. Do not weaken existing limits until an independent replacement is accepted. Change 0022 subsequently replaces implicit regression naming with explicit model configuration.

## Evidence

Control [48097010291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097010291), initial full [48097551413](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48097551413), rename correction [48112823312](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48112823312), final [48115720023](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48115720023), permanent [48117802480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117802480) and [48117821608](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48117821608). [i003 review](../history/reviews/i003-independent-verification.md). Local witness [issue #172](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/172); original record retains the full defect matrix, measurements, scripts and exact proposals.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0019-i003-independent-verification-pilot.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

### Problem and objective

i002 reverse-documented existing Python/YAML assertions as design requirements and rolled the approach out after technical pilot qualification without a substantive maintainer review. Excessive numerical precision and engine-level observations were presented as product requirements. Correct the approach using one standalone Bolted Flange example.

### Scope and non-scope

Define the general verification strategy and its rationale in the catalog architecture documentation, consolidating the existing S123 comparison evidence. Bolted Flange is the sole model-level reference example; change its executable checks only if the maintainer accepts the proposed specification. Do not change CAD geometry, parameters, public API, pins, other model contracts or MAIN. The maintainer subsequently authorized the regression selection and corresponding CI changes (see below). Retain the i002 original and its evidence. No automatic catalog-wide rollout.

### Ordered checkpoints

1. First document the common verification strategy: native measurement and topology, image/silhouette, independent STEP parity and exchange verification, with their limitations, existing measured costs and selection rationale. Then author a standalone specification from the documented design intent and nominal product dimensions, not the existing expected YAML or Python assertions. Identify assumptions and unapproved numerical tolerances. Separate requirements, verification methods and results.
2. Present this one example for explicit maintainer review. No executable changes or rollout before acceptance. A green CI is not approval.
3. After review, map each accepted requirement to sufficient independent positive and negative evidence. Choose a proportionate geometric tolerance and a minimal justified set of parameter states; distinguish initial qualification from recurring checks. Record any removed, retained or added check and why. Do not reduce checks merely to meet performance targets.
4. Implement the accepted plan in the existing verification framework, qualify the exact owner and demonstrate detection of relevant geometric errors with appropriate controlled evidence. Preserve the existing gates; no unrelated engine qualification.
5. Integrate only after the reference example is accepted and exact CI passes via /merge; verify permanent DEV acceptance. Record final i003 retrospective, including the i002 procedural error and actual work/results. Any wider rollout is a separately approved delivery.

### Acceptance

- One general verification strategy that explains when and why to select native inspection, image/silhouette or STEP, using the existing controlled comparative research rather than inventing new performance claims. Link the model example to that strategy.
- One readable model-local specification understandable without CAD engine or test implementation knowledge, with measurable geometry, parameter relationships, explicit assumptions and pass/fail methods.
- No derived volume decimal, CAD command count or engine-internal test is a product requirement.
- A maintainer-approved numerical model-verification tolerance and justified test coverage; no implied manufacturing tolerance or unverified parameter range.
- Traceable proof of accepted requirements and final permanent DEV evidence. No change to other models.


### Implementation of model tests and regression — authorized 2026-12-08

The maintainer explicitly asked to implement the proposed TC-04 and CI
structure. Implement the distinction in the existing runner, not a second
test framework. Keep all current numeric tolerances and other model
contracts unchanged in this work; the proposed new limits are a separate
decision.

- Use the existing full mode for model qualification, with TC-01–03 and
  the new TC-04 included. This also qualifies the regression case itself.
- Add a regression mode that runs the normal nominal checks and the
  declared regression Python tests (named test_regression_*).
  For Bolted Flange this is one combined parameter change. An owner
  without an explicitly named regression test runs all its existing tests.
  Existing STEP, assembly, joint and legacy edit/reopen checks remain in
  force; no reduced coverage is inferred for those.
- Explicit full qualification and stable promotion remain full; regression
  evidence must never produce a full promotion receipt.
- Automatic impacted DEV regression uses a mixed plan: full tests for
  directly selected owners and regression tests for unchanged downstream
  consumers. A shared build or CI change, project configuration change,
  or missing/unsafe history retains full testing. Use an explicit
  development regression selection to qualify the pilot. Each row records
  its actual mode; mixed regression plans cannot produce full receipts.
- Record actual selected profile and executed tests. Test the selection,
  fallback and full-promotion guard with host tests; run real SolidCraft
  full and regression cases on Bolted Flange. Report timing with the
  same model/pin, without claiming a catalog-wide speedup.
