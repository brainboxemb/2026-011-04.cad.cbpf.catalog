# Change 0021 — Temporary DEV model and publication freeze

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; temporary restriction later lifted by 0111–0115 |

## Objective

Keep a usable one-model DEV development lane while isolating the CI redesign on EXP and preserving existing generated outputs.

## Previous situation and problem

Changing CI architecture while normal publication was active risked replacing the website with an incomplete catalog. The temporary reduced inventory could not safely promote to MAIN.

## Implemented changes

Park 32 owners, leaving Bolted Flange active. Freeze DEV generated publication, rolling TEST, Pages dispatch and DEV Pages verification. Block stable promotion while reduced. Preserve every geometry source, reference, toolchain pin and numeric limit. Document focused selection without changing test logic.

## Verification method

Run exact candidate and permanent DEV checks, verify only the selected active model, ensure no publication, and inspect retained generated output. Keep existing Pages software tests.

## Verification results

The initial Pages preview failed because the preserved generated DEV scope still contained the parked owners. The accepted candidate disabled that incompatible preview job during the freeze without altering the website. Exact candidate CI and permanent DEV ordinary/independent checks passed.

## Deviations and limitations

The failed Pages check was a consequence of deliberately retaining the old complete published inventory, not evidence that the models failed. MAIN administrative publication control was a separate concern; no direct MAIN update was authorized.

## Conclusion and acceptance

Accepted via [#179](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/179) at DEV `d2d17c23973817360278dae79eed033880ed5566`. The one-owner freeze supported continued development. Changes 0111–0115 subsequently restored complete inventory and publication.

## Remaining work

Treat the restriction as historical, not current configuration. Never promote a reduced inventory or overwrite unrelated generated scopes to resolve a preview mismatch.

## Evidence

Initial Pages [48126516196](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48126516196), final candidate [48126773852](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48126773852), permanent [48127007216](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48127007216) and [48127028631](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48127028631). Issue #178.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0021-dev-publication-freeze.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Issue #178. Authorized 2026-12-08. Base DEV fb2324e27af00de5ee7b84dfe3324ea4589514b3. Change 0020 is reserved on exp.

### Objective

Keep CAD development available on DEV while the CI architecture is redesigned on exp. Preserve the existing published website and build outputs. Only Bolted Flange is active on DEV.

### Scope and acceptance

1. Freeze build and rolling-test publication, Pages dispatch and DEV's Pages assembly job. No writes to generated scopes during the reduced inventory.
2. Set process:false for the other 32 model owners; keep every source and reference unchanged.
3. Block DEV-to-MAIN promotion while the catalog is restricted; retain the normal model checks. No change to MAIN, toolchain pins or acceptance limits.
4. Clarify the current test selection in the Bolted Flange plan. No executable model verification changes.
5. Qualify the exact candidate and permanent DEV; verify only one active model and no publication. Existing generated branch heads remain intact.

The MAIN publication freeze is a separate administrative action or MAIN-only change: the existing merge policy permits only governance documentation PRs directly to MAIN, and the available connector has no workflow disable operation. Do not bypass the policy or promote the reduced DEV inventory. Preserve the existing website.
