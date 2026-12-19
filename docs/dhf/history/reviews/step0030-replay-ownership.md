# Step0030 — Retained replay source ownership

## Objective

Separate active CAD source from independent historical replay and reference assets.

## Previous situation and problem

Replay scripts and immutable historical command fixtures were mixed with active model source. The old draft no longer represented the current owner layout.

## Implemented changes

Moved seven replay scripts to owner-local verify directories and three immutable JSON fixtures to reference directories. Updated the relevant watches and links without changing active product geometry.

## Verification method

Compared the moved Git blobs, checked cross-owner dependencies and links, and ran the affected baseline inventory and CI tests.

## Verification results

Two script blobs were unchanged; five had path-only edits. All three fixtures retained their exact blobs. Final candidate passed 122 CI tests and 15 baseline cases in 17.29 s CAD / 29.12 s pipeline.

## Deviations and limitations

A remaining Panel README link was found after the first run started; that run was superseded. A broad inventory lookup exceeded the connector limit. No fresh historical CAD regeneration was performed. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 as ownership cleanup. No new historical reproduction, product change or full-catalog audit is implied.

## Remaining work

Resolve historical regeneration under #72. Check all dependent links before starting the first CI run, and keep historical assets independent of current model execution.

## Evidence

Accepted on DEV on 2026-12-09; #133 A01, Change 0057, PR #294. Reconciles old draft #134 without replacing current model specifications.

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| Initial | 823671b7 / 48322957299 | Cancelled by newer head after link correction | — | — |
| Final | fa0ceda0 / [48323117926](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48323117926) | 122 CI tests and 15 baseline cases passed | 17.29 | 29.12 |
| DEV primary | 48323515242 | Passed | — | — |
| DEV qualification | 48323535852 | Passed | — | — |
| Cleanup | 48323520814 | Passed | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0030-replay-ownership.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
