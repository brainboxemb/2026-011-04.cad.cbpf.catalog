# Change 0182 — Prepare complete assembly release packages from MAIN

| Field | Value |
| --- | --- |
| Status | Read-only assembly candidate verified; permanent DEV acceptance pending |
| Author | ChatGPT, at maintainer request |
| Decision | Extend the successful EXP release pilot to real assemblies before production activation |
| Issue | [#492 — Model releases](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492) |
| Base revision | `6679c8adc0e88834d1f5715a46752497e8ab9f80` |
| Dependencies | EXP Change 0181; existing Changes 0154–0157 and retained MAIN verification |

## Summary

A released assembly needs both its own CAD files and the files of its components. Prepare a read-only release package using the exact built MAIN source and its generated output. Reuse the existing full verification proof, even when the ordinary MAIN build used baseline verification. Do not publish a production release yet.

## Problem

The first EXP package covers a single active model. The real Simple MFT assembly imports several components, and the corner bracket requires a generated rail during verification. The MAIN public build plan excludes internal verification cases. It can also describe a baseline build backed by a separately retained full proof.

## Behaviour

| Current EXP pilot | Intended MAIN package candidate |
| --- | --- |
| One active owner | Selected owner and all transitive declared dependencies |
| Full build only, original plan reconstructed | Original completed plan retained and checked; baseline allowed only with matching retained full proof |
| No generated dependency inputs | Include all public component variants and their exact generated files |
| Internal cases unsupported | Include their verification evidence, not their product CAD exports |
| Experimental branch publication | Read-only candidate, no Git ref writes |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Require exact source and generated Git commits. Validate the existing complete MAIN scope, without substituting a moving ref. |
| R2 | A baseline build must have the existing exact promotion receipt and retained full proof for the identical source tree, configuration and observed runtime image. A full build must have its matching full proof. Reject unsupported reuse or missing proof. |
| R3 | Discover the selected owner and every transitive declared dependency from the exact source. Preserve owner-local source, verification, reference and project files, ancestor group configuration and the build module. Reject missing watched inputs. |
| R4 | Include every public variant of that closure and its declared exports. Keep the requested owner's variants distinct from component variants. Never distribute internal qualification CAD files. |
| R5 | Retain original public and completed plans, host report, full proof receipt, plan and selected proof reports. Record exact commits and SHA-256 file inventory. |
| R6 | Stage a versioned candidate atomically outside the source checkout. Identical retries are a no-op; differing content at the same version is rejected. No release or source refs may change. |
| R7 | Rebuild a representative actual assembly and its components from the packaged source, using the recorded runtime identity and existing full model verification. |

## Out of scope

Production branch creation, automatic release authorization, license selection, website downloads, changes to CAD geometry, pins, model activation or ordinary CI rules. The EXP branch and its published pilot are retained.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Exact MAIN proof | R1, R2 | Use existing scope and promotion validators against immutable Git inputs; alter source identity, mode, receipt, runtime identity or reports in tests. | Valid inputs pass; altered inputs reject. |
| Closure | R3, R4 | Synthetic multi-owner Git fixture including private case and an execution dependency; real Simple MFT package. | All declared dependencies and public files included; unrelated owners and private CAD outputs excluded. |
| Evidence and staging | R5, R6 | Compare source/output blob bytes and manifest hashes, repeat request and test collision. | Identical file contents; no ref writes. |
| Reproduction | R7 | Read-only CI diagnostic using the actual accepted MAIN source/build pair and a clean source package checkout. | All selected owner and dependency cases pass existing full checks; runtime ID matches. |

## Rollout

1. Reserve this change and select build/CI module tests only.
2. Transfer the reviewed EXP assembly concepts onto a fresh DEV-based branch. Reuse the current MAIN and promotion validators.
3. Run focused unit and real-Git tests and a separate read-only diagnostic on the actual MAIN assembly. No normal PR CAD selection is needed.
4. Review the evidence before integration. The normal permanent DEV impact of a build/CI module change must be qualified; do not copy EXP's historical pin or activation flags.
5. Handle production authorization, branch protection and downloads as separate work.

## Risks and rollback

Missing or ambiguous proof rejects the package. Existing MAIN output may use older built source or a different promotion reuse path; do not accept those until explicitly validated. A package includes separately retrieved external pinned tools, not their binaries. If candidate checks fail, keep the production release path disabled and revise the candidate.

## Open questions

- [ ] Generalize additional valid MAIN reuse paths after the exact promotion case.
- [ ] Confirm licensing before a public production release.
- [ ] Agree final version/approval interface and branch protection.
- [ ] Decide whether to distribute ZIPs through the catalog site or GitHub releases.

The initial diagnostic uses MAIN source `288b801ad4ec0bdd48eabb28bc004b646cd51992` and generated commit `12e09a4ee2e298f204c38711b484547545658783`. The current stable decision records baseline verification backed by the exact full promotion receipt for `6c92a0cd4047f73980dadda2e08f66db3a7409d5`. These inputs are observed, not yet package acceptance evidence.

## Evidence

The immutable MAIN fixture has 61 public variants and 64 completed cases. Its baseline build report and separate full qualification report identify the same runtime image. The exact promotion receipt identifies the second parent of the built MAIN commit and the identical Git tree. The candidate reuses the existing complete-scope and full-bundle checks; it does not change ordinary build or qualification selection.

The Simple MFT closure contains seven owners, eight public variants and one internal rail qualification case. It includes the three declared STL exports and the generated rail used by the corner bracket checks. Independent Git-tree inventory: 185 source files, 103 public build files and 49 selected evidence files, 337 original files total, plus generated README and manifest. The package excludes unrelated owners and internal CAD exports. The original complete plans remain intact even though only selected proof reports are copied.

Candidate `c6292381f23174f67ba2a0a7210ce8d8579eda29`: [CI 49579394492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49579394492) passed 332 build and 175 CI tests. [Diagnostic 49579394597](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49579394597) assembled the package twice and rebuilt all nine cases from a clean source-only checkout. Full verification passed with the same runtime image ID. Total build pipeline time: 86.22 s; CAD build and verification time: 76.71 s. Artifact 16897254843 retains the candidate and rebuild evidence.

The follow-up candidate adds a byte-inventory check and independently hashes every copied file against its original Git blob and mode before staging. The new negative test modifies a file and rewrites its manifest hash; the original Git blob comparison still refuses it. [CI 49580190956](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49580190956) passed 337 build and 176 CI tests, including 16 release-specific tests. The final diagnostic assembles the checked package twice; its clean rebuild evidence is tracked in [49580191013](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49580191013). The one-off workflow is removed before normal DEV integration.

The candidate is deliberately read-only. The production publisher still needs accepted remote-history checks, explicit authorization, generated-branch merge exclusions and protection. The immutable runtime digest is recorded and checked; the historical rebuild command still obtains the configured image tag and refuses a different observed image. A future release rebuild command should retrieve the recorded digest directly. No production release or rights declaration is implied.
