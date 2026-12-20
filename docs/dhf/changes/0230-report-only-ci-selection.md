# Change 0230 — Avoid CAD builds for report-only pull requests

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN; #259 completed |
| Date | 2026-12-20 |
| Decision | Maintainer approved the catalog follow-up plan |
| Controlling issue | [#259](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/259), follow-up to #10 and Change 0223 |
| Base revision | `dfa87f8ab7489c8bcfb94696fff6820b6a34183e` |
| Dependencies | Existing CI selection, Git history and regular-file change inspection |

## Summary

A retrospective documentation pull request must not rebuild the catalog solely because its work request names an older branch. CI will inspect the exact pull request revisions before using the existing full-selection fallback. A proven report-only change runs the CI and Pages software tests without CAD work. All other cases retain the existing selection.

## Problem and behaviour

PR #621 changed five Markdown files but run 50527381736 selected 791 software tests and all 84 CAD cases (144.49 s CAD; 161.84 s pipeline). The same fallback affected #624. The current CLI calls `full_selection()` when `load_build()` finds no matching branch. Permanent DEV already selects by changed inputs, so it does not need this correction.

| Current | Intended |
| --- | --- |
| Unmatched report branch selects all items | An exact, same-repository documentation PR to DEV may select CI and Pages tests only |
| Unmatched mixed or uncertain change selects all items | Unchanged |
| Explicit work request, MAIN promotion, EXP and permanent CI | Unchanged |

## Requirements and verification

| ID | Requirement | Independent verification |
| --- | --- | --- |
| R1 | Apply only to unmatched `docs/` PRs targeting DEV in the same repository; prove the event head, base and checked-out revision. | Real temporary Git repositories and event fixtures; mismatched context must return the old fallback. |
| R2 | Accept only nonempty changes to regular non-executable controlled Markdown reports, review files or the open plan. Reject watched CAD inputs. | Added/modified/deleted report, mixed code, rename from code, mode/symlink, explicit dependency, stale/missing history tests. |
| R3 | Select existing CI and Pages tests; select no model and no build task. | Selection assertions and a real report-only candidate after integration; inspect selected-items log, job steps and absence of CAD build. |
| R4 | Preserve explicit requests, promotion, EXP, missing-history fallback and permanent acceptance. | Existing tests plus targeted negative tests; normal exact-head PR, permanent DEV and promotion checks. |

## Out of scope

Do not change CAD models, runtime pins, merge policy, publication authority, report schemas, EXP or NRK. Do not remove any workflow route in this change.

## Rollout

1. Reserve this record and use a focused CI/Pages work request for the implementation candidate.
2. Reuse exact Git history and regular-file inspection. Reject ambiguous input rather than guess.
3. Add regression tests and update current architecture/CI guidance.
4. Verify the exact implementation PR, integrate through /merge and verify permanent DEV.
5. Run a real Markdown-only retrospective PR with an unchanged work request. Record actual selected items and elapsed times before closing #259.

## Risks and rollback

A shallow or advanced base may prevent proof; use the existing full fallback. An unfamiliar or executable path must never be treated as a report. A watched report may affect a CAD owner; fall back rather than skip its checks. Revert the bounded selection change through the normal PR process if any mixed candidate loses coverage.

## Open questions

- [x] Measure history retrieval cost and actual report-only candidate duration after implementation (see implementation checkpoint).
- [x] Confirm permanent DEV acceptance.
- [x] Confirm MAIN promotion and permanent MAIN acceptance.

## Implementation checkpoint — 2026-12-20

The implementation PR [#625](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/625), exact head `020c7b6628df34fd02dc4ba0564af1f1adbb6728`, passed the [CI candidate](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594483077). All 11 new Git/event regression cases passed. The CI and Pages suites reported 253 and 147 test methods respectively, with four Hugo-dependent skips in Pages. The selected-items step took 41 s (07:05:24–07:06:05 UTC). The separate [Pages check](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594483134) passed. This candidate used an explicit test-only work request, so it is not proof of the new automatic path.

The merge policy integrated the change at DEV `3b3872ff3ae1c873b04efe94e28cf999e63fef61`. The [ordinary DEV run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594625949) and [independent DEV run](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594666924) have started. Both passed all 84 CAD cases. Ordinary DEV reported 121.86 s CAD and 137.50 s pipeline; independent DEV reported 348.38 s CAD and 364.87 s pipeline. Both reported 809 software test methods, including four Pages skips. The independent CAD result exceeds the existing 240 s target; this change does not claim a permanent-build speedup. [DEV Pages](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594939504) passed.

This checkpoint changes only this Markdown report, from that exact DEV revision. It leaves root `build.yml` unchanged and deliberately uses an unmatched `docs/` branch. The first exact report-only [candidate #626](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/626), head `c1bb900079b4e5f425543b56a5cfb419eeed3668`, passed [run 50594728625](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50594728625). The actual selection message at 07:08:13 UTC preceded unittest output. Exact ancestry took 0.73 s. The selected-items step took 38 s, the CI job 48 s, and the workflow 55 s from creation to completion. The suites reported 253 CI and 147 Pages test methods (four skips). No CAD case ran, and no TEST preview was requested. The prior 161.84 s timing describes the old CAD pipeline, not the same job boundary; do not quote it as a directly comparable end-to-end speedup. This record update itself requires another exact-head report-only check.

## Final acceptance

See the [delivery review](../history/reviews/change0230-0232-ci-publication-cleanup.md) for actual candidate, permanent DEV, MAIN and publication evidence, including the writer failure and verified correction. MAIN `75845c08` is accepted; no new milestone.
