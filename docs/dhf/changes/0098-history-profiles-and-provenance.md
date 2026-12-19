# Change 0098 — Verification history profiles and run provenance

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Expose latest results by verification profile and the exact provenance of every displayed attempt.

## Previous situation and problem

The collector stored per-profile results but the report displayed only the overall attempt and full evidence. Source rows lacked the exact CBPF pin, observed runtime identity and plan digest. An independent label relied on source SHA without checking the selected owner/profile contract.

## Implemented changes

The existing report shows baseline, focused, regression and full attempts separately. A provenance table lists exact run and attempt, source, CBPF pin/snapshot, SolidCraft version/image, observed digest or unknown, resolved plan digest and timestamp. Independent evidence requires the qualification selection to match owners and per-owner full overrides.

## Verification method

Extend fixtures for mixed profiles, parked and unbuilt variants, unknown observed runtime, missing or mismatching selection and regression overrides. Ensure later failed or reduced attempts do not replace successful full results. Run the existing CI suite.

## Verification results

135 CI tests passed on the exact candidate. Permanent ordinary CI, independent qualification and cleanup succeeded. No workflow or CAD decision changed.

## Deviations and limitations

The report describes the available evidence; it does not provide a complete durable history or independently authorize promotion. Unknown runtime identity remains unknown.

## Conclusion and acceptance

Accepted via [#363](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/363) at DEV `e5c095417daf69806835d01ff54b331d80ec566d`. Per-profile provenance and independent classification are implemented.

## Remaining work

Authenticated CLI retrieval, automatic refresh and durable retention remain separate. Change 0099 addresses exact rerun identity.

## Evidence

Candidate `6a726055ce307ce0781926a7a40780cc0ba293f5`: [48513809825](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513809825). Permanent [48513976020](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513976020), [48513991585](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513991585), [48513980148](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48513980148).

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0098-history-profiles-and-provenance.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Scope

Expose latest recorded attempts for baseline, focused, regression and full in the existing report; retain the main overview and distinguish successful full and independent full. Provide one provenance row per displayed run/attempt, with exact source ref/SHA, CBPF pin/snapshot, SolidCraft version/image and observed runtime digest (or unknown), resolved plan digest and timestamp. Confirm that independent qualification selection matches the resolved model owners and per-owner verification profiles before labeling a result independent. Preserve the existing full-result criteria and build decisions. No new history store, automatic refresh, new workflow, model activation, promotion, publication or CAD checks.

### Checkpoints and acceptance

1. Review the existing history collector/rendering, plan digest, host completion and actual qualification-selection schema, including run 48513033803 artifacts and the retained promotion boundary.
2. Extend the existing collector and report with explicit profile columns and exact provenance; unknown identity is not inferred. Keep one row per displayed run/attempt and avoid replacing a successful full result with failed or reduced attempts. Independent evidence requires exact selected owner/profile match; mismatching or missing selection cannot establish independent qualification.
3. Extend existing unit fixtures for mixed profile/latest full, parked and unbuilt variants, unknown observed runtime digest, matching and mismatching selection and regression full-owner overrides. Run CI module tests on the exact candidate. No CAD selection needed for the report-only changes; permanent CI/qualification remain unchanged.
4. Review the exact-head tests and merge through /merge only. Report authenticated CLI retrieval and durable history as still open unless demonstrated. Do not equate history evidence with promotion receipts.
