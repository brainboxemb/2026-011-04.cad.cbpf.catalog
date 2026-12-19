# Change 0159 — Open catalog models as Remote projects

| Field | Value |
| --- | --- |
| Status | Accepted structural delivery; Remote execution not established |

## Objective

Provide one owner-local Remote project descriptor for each catalog owner, with public targets and relative dependency paths.

## Previous situation and problem

Public CAD entry points were available through CI, but Remote needed an explicit project contract without exposing qualification-only cases.

## Implemented changes

Added 33 proj.yml files covering 51 public entries (25 single-entry projects and eight multi-target families), in CI order. Added descriptor inventory validation and refusal tests. No geometry, pin or reference changes.

## Verification method

Compare descriptors against owner CI targets, local and transitive declared dependencies; run existing CI and permanent gates.

## Verification results

PR #452 exact candidate passed 48992177641; DEV ordinary 48993426124 and independent 48993436335 passed. Integrated at 29b0c24dc9df69b8c6af7ec986594387285cd944. Included in MAIN promotion #463.

## Deviations and limitations

Structural validation is not actual Remote Run/Apply. Historical Remote DEV blocked configured imports and named-target execution; legacy dotted imports needed separate review. No execution proof recovered here.

## Conclusion and acceptance

Accepted descriptor delivery, not a claim that every target executes in Remote.

## Remaining work

Follow #119 and the separate Remote runtime work; obtain actual consumer execution evidence.

## Evidence

Historical runs: [48992177641](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48992177641), [48993426124](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48993426124), [48993436335](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48993436335).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0159-remote-project-descriptors.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Decision | Maintainer requests project files, 2026-12-12 |
| Author | ChatGPT |
| Tracking | #119; supersedes closed drafts #128/#129 |
| Base | DEV `e874754b46aee903c97bef418b51160d995736d3`, accepted S146 |
| Remote contract | tool.rs.cbpf.remote DEV `2e3d4b2c8096a0afdbb3a5ca91f08df00fce2c71`, I080; import and Run candidates #203/#218/#222 |

### Summary

Each CBPF model owner receives a Remote project file beside its model code.
Single entries use schema 1; multiple entries use schema 2 named targets.
Remote can open the same public source scripts that catalog CI builds.
No model geometry changes.

### Problem

Users currently have to configure projects manually. Variant selection must not
accidentally open a helper or a qualification-only script.

### Behaviour

| Before | After |
| --- | --- |
| No tracked project descriptors | One cbpf/proj.yml per eligible owner |
| Manually select Python scripts | Public variants in CI order; first is default |
| Manually configure imports | Relative local and transitive dependency directories |

### Requirements and verification

| ID | Requirement | Verification and expected result |
| --- | --- | --- |
| R1 | Every CBPF owner has exactly one descriptor. | Inventory from ci.yml; 33 owners, 51 public entries at this revision (25 single-entry and eight named-target projects). |
| R2 | Targets use the existing Remote schemas and public entries in CI order. | Schema and exact ordered source comparison; reject missing, duplicate, escaping and qualification-only entries. |
| R3 | Import directories are relative and inside the catalog workspace. | Check local helpers and transitive declared dependencies; compare exact ordered scope. |
| R4 | Geometry and public model identity stay unchanged. | Compare changed paths; no Python model, ci.yml, reference or parameter changes. |
| R5 | Future projects must contain valid descriptors. | Lightweight check in existing CI and refusal tests; authoring guidance. |
| R6 | Actual Remote execution must be verified before closing #119. | Open and run representative standalone, multi-target and cross-owner projects with the supported Remote release. |

### Out of scope

No new Remote schema, execution permission, alternative import resolver,
model geometry changes or MAIN promotion. The template is a separate repository.

### Rollout

1. Reserve this change and derive descriptors from current accepted model inventory.
2. Add structural CI validation and refusal tests.
3. Run focused CI module tests; retain ordinary permanent build gates.
4. Record actual Remote execution separately once supported; link any missing capability.
5. Integrate only after the applicable acceptance gates; do not close #119 on structural checks alone.

### Risks and rollback

Remote DEV supports schema 2 selection but still refuses configured imports and
named-target execution. Its candidate import implementation snapshots flat Python
modules; legacy qualified local imports (e.g. Guide Rail and Simple MFT Assembly)
are not proven to work. Use the catalog root as the Explorer workspace when
cross-owner imports are needed. Do not widen permissions or rewrite source to
hide this limitation. Revert the descriptor change through normal review if needed.
