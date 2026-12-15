# Change 0181 — Independent CAD model releases (EXP)

Status: proposed; design preparation only. Controlling issue: [#492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/492).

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

Version format, final production approval policy, licensing review and release ZIP convenience are open design decisions. No claim of implementation or qualification is made by this record.
