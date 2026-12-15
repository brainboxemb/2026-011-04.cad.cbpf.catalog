# Change 0181 — Independent CAD model releases (EXP)

Status: implementation candidate; qualification pending. Controlling issue: [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492).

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
