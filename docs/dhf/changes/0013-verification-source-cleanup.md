# Verification source cleanup

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Make authored expectations and Actions orchestration maintainable without replacing the verification runner.

## Previous situation and problem

65 authored JSON expectation files and inline workflow programs were hard to review; generated evidence and design contracts needed distinct formats.

## Implemented changes

Converted 65 expectations to readable YAML with compact coordinates; existing loader rejects obsolete JSON, malformed inputs. Kept generated evidence JSON, independent assets and tolerances. Moved embedded workflow programs/publication policy into tested existing module CLIs; human-readable logs retain evidence filenames/counts. CI YAML 387→364 lines; Pages 227→189; no new jobs or changed boundaries.

## Verification method

Host module tests, exact full catalog gate, stale path audit and actual shared-loader regression; permanent DEV verification.

## Verification results

First 47908660693 passed 361 host tests (228 build,101 CI,32 Pages), but native failed because MFT assembly helper loaded retired JSON worktop contract; 54 attempted not successful. Corrected loader, fast regression and audited 36 owner Python verification files. Exact #130 CI 47910521368 and Pages 47910521229 passed; permanent DEV ordinary/independent passed.

## Deviations and limitations

Initial failure was source-path migration defect. Shorter YAML/workflow text is not a measured runtime speedup. Large repeated design tables remain separate cleanup. No test removal or numerical equivalence inferred merely from host tests.

## Conclusion and acceptance

Accepted #130 at 42c7b41ebc372eb907b5a77b5eddac1ccdc92ae0.

## Remaining work

Simplify owner-specific tables only while retaining actual independent geometry and coverage.

## Evidence

Historical runs: [47908660693](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47908660693), [47910521368](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47910521368), [47910521229](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47910521229), [47911882390](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47911882390), [47911902725](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47911902725).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0013-verification-source-cleanup.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

The Latch consolidation #127 is merged; one actual model replaces ten former cases. This change converts the 65 remaining catalog-owned expectation files to readable YAML, retaining the existing fields, numeric tolerances and independent references. It does not replace the model verification runner or change test selection. Source-side JSON is rejected; generated evidence remains JSON. The new manual documents the authoring contract and examples. Existing large assembly and edit tables still require a separate design-specific simplification; no tests are removed merely to reduce size.

Qualification: pending exact-branch host tests and full native catalog gate. No claim of numerical equivalence or successful integration until verified.

First full attempt: [47908660693](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47908660693). All 361 selected host tests passed (228 build, 101 CI, 32 Pages), but native verification failed because the actual Simple MFT assembly helper still loaded the retired JSON worktop contract. 54 native variants were attempted, not a complete successful inventory. The helper now uses the shared YAML loader and a fast host test exercises the actual retained profile data without CAD. All 36 model-owned Python verification files were checked for stale expectation paths. Successful verification logs now print human-readable results, counts and evidence filenames rather than dumping complete measurement, edit, reference and performance JSON. Artifact schemas and native assertions are unchanged. Exact corrected-head qualification remains required.
