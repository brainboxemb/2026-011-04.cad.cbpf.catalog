# Change 0182 — Prepare complete assembly release packages from MAIN

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; read-only assembly reproduction demonstrated |
| Author | ChatGPT, at maintainer request |
| Decision | Extend the successful EXP release pilot to real assemblies before production activation |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `6679c8adc0e88834d1f5715a46752497e8ab9f80` |
| Dependencies | EXP Change 0181; existing Changes 0154–0157 and retained MAIN verification |

## Objective

Prepare a reproducible release package for a complete assembly and its declared components, using accepted MAIN source and generated output.

## Previous situation and problem

The EXP pilot handled one active owner. A real MFT assembly has transitive dependencies and private verification cases. The public plan alone does not establish full verification, particularly when the ordinary MAIN build used baseline checks.

## Implemented changes

The package builder validates immutable source and generated commits and the matching complete proof. It collects owner-local source, project and verification files, group configuration, build tooling, every public variant in the dependency closure, and selected verification reports. It excludes private CAD exports and unrelated owners. It stages the version atomically and rejects differing content at the same version.

## Verification method

Use immutable Git fixtures with missing or tampered proof, multi-owner dependencies and private cases. Compare original Git blobs and modes as well as manifest hashes. Assemble a real accepted MFT package twice, then rebuild its source in a clean checkout using the recorded runtime identity and existing full checks.

## Verification results

The MFT fixture comprised seven owners, eight public variants and one internal rail qualification case. It contained 337 original files, plus README and manifest. Final diagnostic [49580191013](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49580191013) independently checked all 337 copied blobs and modes and 338 manifest entries; all nine regenerated CAD cases passed. CAD build and verification took 95.48 s; total build pipeline 105.53 s. The first diagnostic took 76.71 s CAD and 86.22 s pipeline. Both used the same recorded runtime identity. These are separate runs, not a controlled performance comparison. Final PR CI [49580718164](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49580718164) and permanent DEV [49580938010](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49580938010) / [49580967516](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49580967516) passed.

## Deviations and limitations

The fixture was read-only; no production release was created. External pinned tools are retrieved separately, not distributed in the package. The rebuild used the configured image tag and refused a different observed image; retrieving the recorded digest directly remained an improvement. The fixture establishes reproducibility for the tested assembly, not every possible product.

## Conclusion and acceptance

Integrated via [#497](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/497) at DEV `36534a11a1b74cb759e7bf50c002f5ee58b8b7fa` and included in MAIN [#513](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/513). A real assembly package and its full rebuild were demonstrated.

## Remaining work

Production authorization and distribution are separate changes. Audit applicable third-party rights before selecting a real release.

## Evidence

Source `288b801ad4ec0bdd48eabb28bc004b646cd51992`, generated `12e09a4ee2e298f204c38711b484547545658783`, promotion source `6c92a0cd4047f73980dadda2e08f66db3a7409d5`. First CI [49579394492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49579394492), first diagnostic [49579394597](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49579394597), follow-up CI [49580190956](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49580190956). Final artifact 16900760059.

[Issue #492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) records the release work and historical acceptance reports. The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/921e7881c6377beb29d04d199b2a27bcfdbd0de0/docs/dhf/changes/0182-release-assemblies.md) preserves the full chronology, original open questions and detailed evidence. Selected integration PRs and MAIN ancestry were checked during this retrospective; historical test results and timings are taken from the retained reports and issue records. No historical tests were rerun.

## Original acceptance contract

The original requirements, verification methods and delivery controls below are retained as the historical contract, not as a current work log.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Require exact source and generated Git commits. Validate the existing complete MAIN scope, without substituting a moving ref. |
| R2 | A baseline build must have the existing exact promotion receipt and retained full proof for the identical source tree, configuration and observed runtime image. A full build must have its matching full proof. Reject unsupported reuse or missing proof. |
| R3 | Discover the selected owner and every transitive declared dependency from the exact source. Preserve owner-local source, verification, reference and project files, ancestor group configuration and the build module. Reject missing watched inputs. |
| R4 | Include every public variant of that closure and its declared exports. Keep the requested owner's variants distinct from component variants. Never distribute internal qualification CAD files. |
| R5 | Retain original public and completed plans, host report, full proof receipt, plan and selected proof reports. Record exact commits and SHA-256 file inventory. |
| R6 | Stage a versioned candidate atomically outside the source checkout. Identical retries are a no-op; differing content at the same version is rejected. No release or source refs may change. |
| R7 | Rebuild a representative actual assembly and its components from the packaged source, using the recorded runtime identity and existing full model verification. |

### Out of scope

Production branch creation, automatic release authorization, license selection, website downloads, changes to CAD geometry, pins, model activation or ordinary CI rules. The EXP branch and its published pilot are retained.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Exact MAIN proof | R1, R2 | Use existing scope and promotion validators against immutable Git inputs; alter source identity, mode, receipt, runtime identity or reports in tests. | Valid inputs pass; altered inputs reject. |
| Closure | R3, R4 | Synthetic multi-owner Git fixture including private case and an execution dependency; real Simple MFT package. | All declared dependencies and public files included; unrelated owners and private CAD outputs excluded. |
| Evidence and staging | R5, R6 | Compare source/output blob bytes and manifest hashes, repeat request and test collision. | Identical file contents; no ref writes. |
| Reproduction | R7 | Read-only CI diagnostic using the actual accepted MAIN source/build pair and a clean source package checkout. | All selected owner and dependency cases pass existing full checks; runtime ID matches. |

### Rollout

1. Reserve this change and select build/CI module tests only.
2. Transfer the reviewed EXP assembly concepts onto a fresh DEV-based branch. Reuse the current MAIN and promotion validators.
3. Run focused unit and real-Git tests and a separate read-only diagnostic on the actual MAIN assembly. No normal PR CAD selection is needed.
4. Review the evidence before integration. The normal permanent DEV impact of a build/CI module change must be qualified; do not copy EXP's historical pin or activation flags.
5. Handle production authorization, branch protection and downloads as separate work.

### Risks and rollback

Missing or ambiguous proof rejects the package. Existing MAIN output may use older built source or a different promotion reuse path; do not accept those until explicitly validated. A package includes separately retrieved external pinned tools, not their binaries. If candidate checks fail, keep the production release path disabled and revise the candidate.
