# Change 0207 — Fetch only the current Pages tree for trusted writes

| Field | Value |
| --- | --- |
| Status | Implemented; candidate verification open |
| Author | ChatGPT, at maintainer request |
| Decision | Avoid historical website blobs while retaining proof and fast-forward publication |
| Issue | [#544](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/544) |
| Base revision | `933989674cbc3828008c412259768127ee1bb175` |
| Dependencies | Changes 0195, 0197, 0205; [i006](../history/reviews/i006-workflow-architecture.md) |

## Summary

The renderer now retrieves exact source ancestry quickly. The trusted static
writer still downloads the entire gh-pages history into each disposable
repository. It only needs the current website tree, because it verifies
the staged files and pushes a direct child of the current tip. Use a shallow
tip fetch for static package publication and TEST lifecycle reconciliation.

## Problem and behaviour

MAIN publication run 50118877124 took 58.61 s from command start to the
publication message. That includes artifact authorization and Git work.
The current module does not report individual fetch durations; do not
attribute the full duration to Git.

| Current | Intended |
| --- | --- |
| Full gh-pages history in each disposable writer or index repository | Fetch depth 1 at the current gh-pages ref; preserve current files and tree IDs |
| Source and generated build ancestry required for freshness | Keep the existing full branch-specific history proof |
| Re-fetch current Pages tip to detect competitors | Use the same tip-only operation, retry ordinary non-fast-forward races |
| No individual Git fetch timing | Log branch role, retrieval mode, exact result and elapsed seconds |

## Requirements and independent verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | Writer and lifecycle must not request historical gh-pages commits or retired blobs. | Local real Git fixture with deleted historical file; assert old object absent at push and remote history intact. |
| R2 | Source/build freshness and ancestry must remain valid in the disposable repository. | Earlier source and build commits in fixture; sibling build advancement permitted, same-scope change rejected. |
| R3 | Commit must be an ordinary direct child of current remote Pages tip; no force push or altered remote history. | Existing competing-push tests plus explicit parent and historical ancestor check on remote. |
| R4 | Retain exact staged inventory, byte integrity, run ordering, sibling scopes and receipt-owned TEST deletion. | Existing scope Git, lifecycle, authorization and package tests; verify all Pages module tests. |
| R5 | Measure Git retrieval and report performance without claiming an unmeasured improvement. | Compare live fetch-stage timings after trusted MAIN integration; use controlled identical-tip diagnostics where possible. |

## Out of scope

No new publication architecture, partial clone, source/build ancestry change,
CAD model change, dependency pin change or release operation. Do not execute
candidate code with trusted live writer privileges. No source branch force push.

## Rollout

1. Reproduce shallow Git fetch and push against a disposable bare remote.
2. Transfer a small explicit tip-only fetch option to the existing shared
   writer helper. Apply it only to gh-pages in both writer and lifecycle.
3. Add real Git proof for excluded historical objects and retained source/build
   ancestry. Run the existing Pages suite and candidate renderer.
4. Use normal DEV and MAIN acceptance. Measure actual trusted publication
   and reconciliation after promotion; compare current tree and sibling paths.

## Risks and rollback

A shallow generated branch must not truncate required source/build ancestry.
Keep those fetches unchanged and fail on incomplete proof. A normal push must
still reject competing updates; retry from the new tip. A shallow writer
must never rewrite remote history. Revert through the normal source policy
if any test or permanent receipt differs.

## Local preliminary result

A disposable Git 2.47.3 fixture excluded the retired Pages commit and blob,
retained source and build ancestor proof, refused a competing non-fast-forward
push, retried successfully and preserved the remote's original history and
competing sibling file. This is a feasibility check, not yet repository
acceptance or live performance evidence.

## Open checks

- [ ] Exact candidate and all Pages tests.
- [ ] Permanent DEV and MAIN acceptance.
- [ ] Measured trusted writer and TEST reconciliation.

## Implementation checkpoint

The existing shared Git fetch helper now has an explicit tip-only option, selected for gh-pages in both static scope installation and lifecycle reconciliation. The original source/build fetch and ancestor checks remain unchanged. Two real Git tests check retired objects are absent in the disposable repository while prior source/build proof and remote ancestry remain valid. Existing non-forced competing-push and receipt-owned deletion tests remain unchanged. No live writer execution is authorized from the candidate.
