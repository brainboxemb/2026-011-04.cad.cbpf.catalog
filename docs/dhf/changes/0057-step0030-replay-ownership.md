# Change 0057 — Retained replay source ownership

Step0030, #133 A01, reconciles stale draft PR #134. Reserved on DEV 9363a7a80b1df3be1aca7e7d30bb7850caf5fa82; S128.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Separate active CAD source from retained independent replay and reference assets.

## Previous situation and problem

Replay scripts and immutable historical JSON were mixed into active authoring; stale draft #134 no longer matched current layout.

## Implemented changes

Moved seven scripts into owner-local verify directories and three JSON fixtures into reference directories. Updated watches, links and regeneration instructions; retained independent cross-owner evaluator and actual product geometry in their correct owners.

## Verification method

Compared exact Git inventories/blobs, checked dependencies and links, ran affected baseline and module CI. No historical regeneration requested.

## Verification results

Ten old paths removed and ten intended destinations added. Three JSON and two script blobs identical; five scripts changed one path-only line each. Final 122 CI tests and 15 baseline cases passed in 17.29 s CAD / 29.12 s pipeline.

## Deviations and limitations

Broad connector inventory exceeded its call budget. Remaining Panel README link found after first run started; superseded run recorded. No fresh historical CAD regeneration or full-catalog audit.

## Conclusion and acceptance

Accepted on DEV at `12b8c30968c9404aafaa1a183cb5ca5435ee7d8f` through [PR #294](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/294). Stale draft reconciled without reverting current specifications.

## Remaining work

Resolve historical regeneration under #72; inspect dependent links before CI.

## Evidence

Historical runs: [48322957299](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48322957299), [48323117926](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48323117926), [48323515242](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48323515242), [48323535852](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48323535852). See the [accepted delivery review](../history/reviews/step0030-replay-ownership.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/b2437a0fca83d9dcddab47ef646480becc3dd70a/docs/dhf/changes/0057-step0030-replay-ownership.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Keep active cbpf/ exclusively for public model authoring. Move the seven
retained independent replay helpers to owner-local verify/ and the three
immutable JSON inputs to reference/. Keep the historical audit and update
its current dispositions without reverting newer model specifications.

### Scope and acceptance

- Exactly the seven listed replay scripts and three JSON fixtures moved.
  JSON blobs identical; script changes limited to paths required by relocation.
  Active model code, variants, independent expected results, STEP, pin,
  process flags and publication unchanged.
- Current watches, links and regeneration instructions point to the new
  paths; cross-owner numeric evaluator remains independently owned.
  Keep actual product geometry such as edge/reference_features.py in cbpf/.
- Current module CI tests and baseline builds of the four affected owners
  (normal configured dependency expansion) pass. This is path/ownership
  cleanup, not new geometry or fresh historical native replay qualification.
  Existing independent model evidence is preserved.
- Reconcile old audit #134 with exact current DEV; do not overwrite newer
  verification specs. Supersede stale draft only after accepted replacement.

### Checkpoints

Inventory current and proposed Git blobs; inspect script paths and live
references; relocate preserving content; validate exact tree; CI and
policy integration, permanent gates and retrospective.
