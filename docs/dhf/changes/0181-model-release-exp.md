# Change 0181 — Independent CAD model releases (EXP)

Status: EXP release pilot accepted; general production transfer remains open. Controlling issue: [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492).

## Objective

Package a selected model version with the exact editable source and generated CAD files. A catalog update is not a product release.

## Scope and design

Pilot on EXP with the existing Bolted Flange owner. A generated release-exp branch is the proposed experimental destination; a single generated release branch is the proposed production destination. Neither is a source lane. No production release, Pages change, model geometry change or dependency pin change is in scope.

Proposed layout:

```text
models/bolted-flange/0.1.0-exp.1/
    README.md
    manifest.json
    source/
        ci.yml
        models/basic/bolted_flange/...
    build/
        models/bolted-flange/model.sc
        models/bolted-flange/model.step
        models/bolted-flange/model.png
        models/bolted-flange/solidcraft.json
    evidence/
        build-plan.json
        host-performance.json
```

Include the owner's actual source/config, applicable license, verification and project files, transitive declared dependencies and required reference inputs at their original relative paths. Include only public variants in product artifacts. Keep original evidence intact, including internal qualification evidence where applicable. Include STL, drawings and other declared exports when present; do not generate or promise formats absent from the accepted build. Record source and build commit, per-variant provenance, toolchain pins including observed image digest, version, and SHA-256 inventory. A package must not depend on a moving catalog branch. Document any separately retrieved pinned toolchain inputs.

Require an explicit owner/version request and full successful verification. Reuse existing discovery and build-plan validation rather than inventing a second model registry. Validate per-row provenance against exact source, not merely the rolling plan header. Incremental plans may contain older rows; reject unsupported or ambiguous evidence rather than guessing. Reject missing artifacts, path traversal, symlinks, mismatched pins, failed preview evidence and overwrite of an existing different package. Identical retries are no-ops. Publication must be atomic, append-only, and non-force-pushed.

## Dependencies and baseline

The EXP plan and host report published under build/exp identify source 6cf99228adae1311e871c209b8901f0963211efc, CBPF S121, SolidCraft 0.57.0, full verification, one variant, status passed. Use this as a read-only fixture; resolve the exact build commit before copying. The existing experiment pin and single active owner remain unchanged.

## Checkpoints and acceptance

1. Review the design and reserve the change before implementation.
2. Implement read-only package assembly in the existing build architecture, with no production writes. Unit and real-Git tests must prove matching bytes and complete transitive dependencies; use a synthetic multi-owner fixture without activating another EXP owner.
3. Reject missing/failed evidence, mixed source/build identities, missing dependency/artifact, unsafe paths and version collisions; demonstrate identical retry.
4. Publish one experimental package to release-exp only after successful checks. Compare main/dev/exp/build/gh-pages refs before and after the publication operation; no sibling package may change.
5. Extract and inspect the package, regenerate using pinned dependencies in a clean checkout, compare geometry using independent verification. Record exact commits, test counts and timing.
6. Transfer accepted code separately on DEV with independent qualification. Production activation and website release links require a separate decision.

Version format, final production approval policy, licensing review and release ZIP convenience are open design decisions. No production release or qualification is claimed before the recorded gates pass.

## First implementation candidate

The existing build module now owns the read-only `cad_model_build.release` command. It accepts exact Git commit SHAs, one EXP owner and an explicit experimental version. It reads tracked Git blobs, not files from a moving or dirty checkout. It writes one package atomically outside the checkout; a byte-identical retry is a no-op, and changed content at an existing version is rejected. It preserves the root configuration, owner and transitive source dependencies, ancestor group configurations, original pinned build module, applicable tracked licensing files, generated variant files and original reports. The manifest contains hashes, byte sizes and executable bits for all files other than itself.

The published EXP plan is not byte-identical to the completed run plan: publication adds per-row `built_toolchain`. The current single-owner/no-internal-case pilot reverses only this known change and requires the original completion-report digest. A local calculation on the actual published Bolted Flange plan reproduced the recorded SHA-256 `8254f907cbe43bcc18f4b3e13c6eae54170f02eec33d372ad0522a71b5466bea`. This is a digest check only, not a package or regeneration test. Multiple active owners, internal qualification cases, generated-input dependencies and external watched inputs are deliberately rejected in this first implementation. General release support must retain and validate the unmodified completed plan and the required dependency build evidence instead of weakening these gates.

### Read-only fixture command

Run from a checkout containing both immutable commits (fetch them if needed):

```sh
PYTHONPATH=modules/build/src python -m cad_model_build.release \\
  --repo . \\
  --source-sha 6cf99228adae1311e871c209b8901f0963211efc \\
  --build-sha cd1a42acda67eb6d59b82f6a38efc4738bb30535 \\
  --owner bolted-flange --version 0.1.0-exp.1 \\
  --output /tmp/exp-release
```

A temporary read-only PR workflow qualifies the actual fixture, retries assembly and attempts an independent full CAD rebuild from a clean copy of the package, checking the recorded runtime image identity. Normal EXP CI also runs the real-Git synthetic tests. The historical fixture has no tracked root license and no project descriptor; neither is invented. Public redistribution rights and a current Remote project descriptor remain separate decisions. The diagnostic workflow will not be transferred to DEV. No release ref or production output is written by this implementation.

## Accepted assembly checkpoint

PR [#493](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/493) merged to EXP at `d21174a5d21fba3d250c3ee54fb1666a2f0a1c75`. Exact PR CI [49573378380](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49573378380) passed all five module suites (543 tests discovered, one skipped, including nine release tests) and one full CAD variant. The read-only fixture run [49573378656](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49573378656) successfully assembled the exact accepted package twice, then rebuilt it in a separate clean checkout with full verification and the same runtime image ID. Total build pipeline: 18.39 s; container phase including CAD build and verification: 10.62 s. Artifact 16896093676 contains the package and rebuild evidence. Ordinary accepted EXP CI 49573950092 passed. No release ref was created at that checkpoint.

## Explicit experimental publication

The second checkpoint adds a manual `cad_model_build.release_publish` command, restricted to origin/release-exp. It requires the exact source and build commits to be ancestors of the advertised origin/exp and origin/build refs. The publisher builds a separate Git index, creates a clean parentless initial release commit (or appends to the previous release commit), and uses one non-forced explicit refspec. It never writes the normal checkout's index or any other source/build/Pages ref. An identical version is a no-op; differing content at the same version, an unrelated existing release ref, mirrored remote or lost provenance fails closed.

The EXP CI pilot adds a separate write job only for a newly committed explicit `release-request.yml` at the exact accepted EXP dispatch SHA. The normal PR gate is read-only. The ordinary accepted EXP build must pass first; no normal source-only commit, PR, push, DEV or MAIN build can request a release. The file is the explicit authorization, not the build itself. An unchanged request on a later commit is ignored. Retrying the same exact accepted request is idempotent. This is an experimental request mechanism, not the final production release approval interface.

Example request (not yet committed at this checkpoint):

```yaml
schema: 1
owner: bolted-flange
version: 0.1.0-exp.1
source_sha: 6cf99228adae1311e871c209b8901f0963211efc
build_sha: cd1a42acda67eb6d59b82f6a38efc4738bb30535
```

Real-Git bare-remote tests must prove a parentless initial release, append-only updates, identical retry, unchanged other refs and input checkout, version collision rejection, unaccepted build rejection, request freshness, and rejection of unrelated existing release branches. Only after these tests and ordinary EXP acceptance may the separate request be committed and the actual isolated release branch published. No production release branch or website change is authorized.

## Publisher acceptance and the first explicit request

PR [#494](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/494) merged at `d65a0c30620063d54a2868491cd5da60495d6c89`. Exact PR CI [49574919243](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49574919243) passed 551 discovered module tests (one skipped), including 16 release tests, and one full CAD variant. Real bare-remote tests proved a parentless initial release commit, append-only updates, identical retry, unchanged other refs and checkout, rejected version collisions, rejected unaccepted build and unrelated release branch, and explicit request authorization. The PR write job was skipped.

The first release request selects the previously independently reproduced Bolted Flange source/build pair, not the current rolling EXP build. Its version is `0.1.0-exp.1`. No actual production release is requested. Verify the resulting remote Git tree against the original source/build blob identities, and verify a release-job retry leaves the branch tip unchanged. Record live evidence in issue #492 after publication.

For the later fresh DEV-based transfer, Changes 0155/0156 already retain and validate the original `completed-build-plan.json`; reuse that instead of the legacy EXP reconstruction. Current MAIN has 61 public variants, 64 completed cases including three private cases, a successful baseline host report and retained full promotion proof in `main/qualification/`. General production release must validate the exact source equivalence and full proof alongside actual artifact provenance, and support dependency-generated inputs. Add explicit generated-branch merge exclusions and agree release rights/protection before production activation.

## Live pilot acceptance

The accepted EXP release request [#495](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/495), merge `b7c9fa3833f356a72f493abb5d8a5397c9d90fc6`, passed ordinary EXP CI and its separate release write job in [49576017690](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49576017690). The first [experimental package](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/release-exp/models/bolted-flange/0.1.0-exp.1) is present at release commit `6f4cf2b7114c8167ef63954def99c6449f4501ac`, a parentless generated commit. It contains 95 files, 1,622,798 bytes; all 93 copied Git blob IDs and modes independently match the exact original source/build commits, with only README and manifest newly generated. The manifest covers 94 files excluding itself. The job-only retry (attempt 2, job 152656198086) passed and preserved the identical release ref. The normal EXP build replaced only build/exp, preserving the main/dev/test build subtrees; MAIN and DEV source refs were unchanged. The separate release job did not modify source or build refs. Ordinary Pages publication remains independent.

This completes the scoped pilot. The temporary fixture-specific workflow can be removed: its exact source and evidence remain in #493 and run 49573378656. Leave the accepted release request unchanged as historical authorization; it must not retrigger on a later unrelated commit. The release-exp branch remains generated and append-only. General production release, generated assembly dependencies, internal verification cases, exact retained full promotion proof, licensing and release download integration remain separate work. See #492 for live evidence and transfer conditions.
