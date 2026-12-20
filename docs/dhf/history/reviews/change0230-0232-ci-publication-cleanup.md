# Delivery review — Changes 0230–0232: CI selection and publication cleanup

Status: draft evidence collection; DEV acceptance complete, MAIN permanent acceptance still pending. No new milestone is assigned by this review.

## 1. Objective

Avoid rebuilding CAD for an exact report-only pull request. Retire the earlier TEST staging module and full-site publisher without losing their necessary checks. Keep one CAD pipeline and independent website scopes.

## 2. Previous situation and problem

An unmatched documentation branch fell back to the full catalog. PR #621 changed only five root Markdown paths but selected 791 software test methods and 84 CAD cases. The CAD build and verification took 144.49 s; the build pipeline took 161.84 s. This consumed runner capacity without a changed CAD input.

The older TEST Python package still appeared in the module inventory. The earlier Pages writer could replace the whole website, although current workflows use a trusted writer for one scope at a time. The old code contained request and cleanliness checks that could not simply be deleted.

## 3. Implemented changes

| Change | Implemented behaviour |
| --- | --- |
| [0230](../../changes/0230-report-only-ci-selection.md) | For a same-repository docs PR to DEV, prove the exact regular-file change set and select CI and Pages tests only for controlled, unwatched report paths. Mixed inputs, uncertain history and explicit requests retain their existing selection. |
| [0231](../../changes/0231-retire-test-publication.md) | Verify the TEST output against the committed model request before upload. Verify the downloaded artifact tree before rendering. Move the three lifecycle tests unchanged to Pages and remove the old staging package. |
| [0232](../../changes/0232-retire-whole-site-writer.md) | Apply the old clean-input guard in the permanent renderer and trusted writer. Retire the earlier complete-site writer and retain all current scope workflows. |

The old source/test subtrees measured 53,636 bytes combined. The PR diffs for 0231 and 0232 contain 464 insertions and 1,143 deletions, a net reduction of 679 lines including documentation. The renamed lifecycle test file has identical Git blob identity. No model geometry, verification expectations, runtime pin or NRK files changed.

## 4. Verification method

- Exercise regular additions, deletions, mixed changes, mode changes, shallow history, stale/missing history, watched inputs and explicit work requests.
- Use an actual unmatched Markdown-only PR to prove the new selection outside unit-test fixtures.
- Verify the committed request, artifact paths, toolchain, exact source and dirty-input rejection. Build and publish an actual Simple Box TEST preview using the new request gate.
- Exercise the permanent renderer and trusted writer against dirty inputs, source/build movement, unrelated CAD history and sibling-scope writes. Verify all existing Pages routes.
- Retain the normal merge procedure, ordinary DEV, independent full DEV and MAIN promotion checks. A successful Pages-only run must not be mistaken for a full catalog CAD run.

## 5. Verification results at the DEV boundary

| Evidence | Software test methods | CAD | CAD build and verification (s) | Build pipeline (s) | Result |
| --- | ---: | --- | ---: | ---: | --- |
| #621 report-only before correction | 791 | 84 baseline | 144.49 | 161.84 | Passed, unnecessary CAD |
| #625 implementation candidate | 400 | none | — | — | Passed |
| #626 first unmatched Markdown candidate | 400 | none | — | — | Passed; selected-items step 38 s, CI job 48 s, workflow 55 s |
| #626 final evidence update | 400 | none | — | — | Passed; selected-items step 45 s |
| #625 permanent DEV ordinary | 809 | 84 baseline | 121.86 | 137.50 | Passed |
| #625 independent full DEV | 809 | 84 full | 348.38 | 364.87 | Passed |
| #627 implementation candidate | 764 | 1 full Simple Box | 0.98 | 15.62 | Passed; actual TEST package published |
| #627 permanent DEV ordinary | 809 | 84 baseline | 193.37 | 211.45 | Passed |
| #627 independent full DEV | 809 | 84 full | 262.43 | 278.02 | Passed |
| #628 implementation candidate | 400 | none | — | — | Passed |
| #628 permanent ordinary DEV | 145 | none | — | — | Passed; Pages only |
| #628 independent DEV | 145 | none | — | — | Passed; Pages only |
| #629 MAIN promotion candidate | 803 | 84 full | 319.11 | 334.35 | Passed; no complete exact DEV proof, normal full fallback |

Counts are the reported unittest methods, not all executed assertions. The Pages suite includes four Hugo-dependent skips in normal CI; the separate Pages workflow runs its Hugo-specific checks. The permanent #626 record update required no CAD work. The exact TEST publication of #627 produced a receipt and model page at Pages commit `f9648f526357e8c4409635f4e1980389bde6c7b1`. Its candidate and separate Pages checks passed.

## 6. Deviations and limitations

The 55 s new workflow is not directly comparable to the prior 161.84 s CAD pipeline, which has a different timing boundary. The reduction from 84 CAD cases to zero is proved; an equivalent-work system-wide speedup is not.

The two DEV full-profile samples used different runner CPU types. They have the same model inventory, toolchain and observed runtime image digest. The remaining 90 s baseline and 240 s full CAD targets have not been consistently met. Seven current variants lack scheduling weights. They are a separate performance investigation, not justification to remove required verification. Private external callers of retired internal CLIs cannot be exhaustively verified; Git history preserves them.

The final #628 permanent DEV runs intentionally selected only Pages. The promotion therefore ran all 84 full cases rather than assume that this source had complete full DEV proof. The actual promotion check passed. The trusted MAIN writer at the new source must still be verified through permanent publication.

## 7. Conclusion and acceptance

DEV changes 0230–0232 are integrated and their required permanent checks passed. MAIN promotion #629 is in progress at the time this draft is prepared. Final acceptance must be updated only after the actual MAIN build and publication complete.

## 8. Remaining work

- MAIN permanent acceptance and publication; close #259 only after acceptance.
- A3: consolidate overlapping read-only PR render routes with equivalent checks.
- A4: improve impact selection only for proved input boundaries.
- A5: retire the migration dispatch fallback in separate Change 0233.
- #10: refresh missing scheduling weights from exact profile evidence and measure comparable actual workloads.
- #348: durable latest-attempt and latest-full reporting off the PR critical path.

## 9. Exact evidence

Repository: [CBPF Catalog](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog). Accepted DEV revisions: 0230 `3b3872ff3ae1c873b04efe94e28cf999e63fef61` and evidence update `9879d60abb42bf29f8e15b590c067613a1f30f0c`; 0231 `f676d0af307055a59a8a5a27bd042897a564a078`; 0232 `67ea0c8c2ae9a0e4fed29f551dde8ffebd48a143`. Promotion PR [#629](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/629).

The following appendices record actual Actions job/step metadata. Job times overlap. A skipped step or missing timestamp is not measured as a completed operation. Nested worker phases and RPC times overlap and must not be added to wall time.
