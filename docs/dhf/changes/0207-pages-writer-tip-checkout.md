# Change 0207 — Fetch only the current Pages tree for trusted writes

| Field | Value |
| --- | --- |
| Status | Accepted; static writer and lifecycle measured |
| Author | ChatGPT, at maintainer request |
| Decision | Avoid historical website blobs while retaining proof and fast-forward publication |
| Issue | [#544](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/544) |
| Base revision | `933989674cbc3828008c412259768127ee1bb175` |
| Dependencies | Changes 0195, 0197, 0205; [i006](../history/reviews/i006-workflow-architecture.md) |

## Objective

Stop downloading retired website files when the trusted publisher or TEST index updates the current website.

## Previous situation and problem

The disposable publisher fetched all gh-pages history although it needed only the current tree. An earlier MAIN publication command took 58.61 s, including authorization and Git work; no per-fetch timing was available.

## Implemented changes

The shared Git helper now fetches only the current gh-pages tip for static publication and lifecycle reconciliation. Source and build ancestry remain complete. Ordinary pushes and competing-update retries remain unchanged. The helper records branch role, revision and fetch duration.

## Verification method

Use real Git repositories with retired website files and competing writes. Verify missing historical objects, retained source/build ancestry, exact commit parent and sibling tree IDs. Run Pages tests, permanent gates and actual MAIN and TEST lifecycle publication.

## Verification results

MAIN publication took 39.91 s versus 58.61 s previously. First Pages-tip retrieval took 0.94 s, renderer history 1.12 s and build history 25.08 s. TEST reconciliation retrieved the tip in 1.02 s and changed only two index files. A competing DEV writer retried successfully.

## Deviations and limitations

Different revisions and runners prevent attribution of the full observed reduction to the shallow fetch. Build-history retrieval remained the dominant cost. The live lifecycle trial did not retire a closed review; that behavior retained real Git test coverage.

## Conclusion and acceptance

Accepted on DEV and MAIN. Current-tree retrieval, history preservation and live publication passed. A controlled whole-command speedup was not established.

## Remaining work

Address the 25.08 s build-history transfer in Change 0208. Retain the exact source, authorization and receipt-owned deletion checks.

## Evidence

MAIN promotion #546: [50121501842](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50121501842) (734 tests, 82 full cases). Ordinary MAIN: [50123062112](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50123062112) (82 baseline; 187.64 s CAD / 200.08 s pipeline). Renderer [50124108967](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50124108967); trusted publication [50124247724](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50124247724); lifecycle [50126428688](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50126428688); competing writer [50126357090](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50126357090). MAIN `85fee665e6ba4045e8ad6e5562a336f22c6fbfc4`.

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0207-pages-writer-tip-checkout.md) preserves the complete historical evidence and chronology. No historical tests were rerun.

## Original acceptance contract

### Requirements and independent verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | Writer and lifecycle must not request historical gh-pages commits or retired blobs. | Local real Git fixture with deleted historical file; assert old object absent at push and remote history intact. |
| R2 | Source/build freshness and ancestry must remain valid in the disposable repository. | Earlier source and build commits in fixture; sibling build advancement permitted, same-scope change rejected. |
| R3 | Commit must be an ordinary direct child of current remote Pages tip; no force push or altered remote history. | Existing competing-push tests plus explicit parent and historical ancestor check on remote. |
| R4 | Retain exact staged inventory, byte integrity, run ordering, sibling scopes and receipt-owned TEST deletion. | Existing scope Git, lifecycle, authorization and package tests; verify all Pages module tests. |
| R5 | Measure Git retrieval and report performance without claiming an unmeasured improvement. | Compare live fetch-stage timings after trusted MAIN integration; use controlled identical-tip diagnostics where possible. |


### Out of scope

No new publication architecture, partial clone, source/build ancestry change,
CAD model change, dependency pin change or release operation. Do not execute
candidate code with trusted live writer privileges. No source branch force push.


### Risks and rollback

A shallow generated branch must not truncate required source/build ancestry.
Keep those fetches unchanged and fail on incomplete proof. A normal push must
still reject competing updates; retry from the new tip. A shallow writer
must never rewrite remote history. Revert through the normal source policy
if any test or permanent receipt differs.
