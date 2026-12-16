# Change 0194 — Render and publish each website scope independently

| Field | Value |
| --- | --- |
| Status | Read-only rendering passed; EXP producer routing under review |
| Author | ChatGPT, at maintainer request |
| Decision | Each environment owns its renderer; the publisher copies static files |
| Issue | [#514](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/514), related [#465](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/465) |
| Base revision | `82db2a9294fdf0551bb23110b0321e93ed6e7482` (EXP) |
| Dependencies | Existing Pages renderer and durable CAD artifacts; no new CAD dependency |

## Summary

Render each environment with its own code. Transfer a complete static website to a trusted publisher using a small, versioned file contract. The publisher must update only the authorized environment. First prove this on EXP without writing to the live website.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| MAIN renders all four environments and replaces the complete website. | Each renderer produces its own website; the publisher copies one scope. |
| A build configuration change can require MAIN promotion before TEST is visible. | A stable static-file contract carries the output without reinterpreting model configuration. |
| TEST is one rolling preview. | Later, preserve independent previews per active review (#465). |

## Requirements and verification

| ID | Requirement | Test and expected result |
| --- | --- | --- |
| R1 | Render EXP with the exact candidate renderer, not MAIN. | Render the committed EXP CAD scope in read-only PR CI; check renderer and CAD source SHA in Pages evidence. |
| R2 | A package must list every regular file and its SHA-256, with source, renderer and generated build identity. | Package round-trip; reject missing, extra, modified, symlink and invalid-path files. |
| R3 | Only the authorized scope may be changed. | Local publication fixture: replace each scope, remove stale files, preserve sibling byte hashes; reject MAIN packages containing reserved scope directories. |
| R4 | The publisher must not execute a renderer or model code. | Scope-copy module uses the Python standard library only and consumes static files. |
| R5 | No live branch or model change in this pilot. | PR workflow uses read-only permissions; existing publication workflows and CAD pins remain unchanged. |
| R6 | Before live rollout, authenticate exact run/artifact, source and authorized scope; reject stale updates and handle concurrent Git pushes. | Later acceptance: real local Git race/refusal tests and EXP-only live publication with unchanged siblings. |

## Out of scope

No live Pages mutation, MAIN/DEV integration, model geometry change, new release, or change to accepted CAD verification in this pilot. The live TEST authorization and independent per-review retention require subsequent acceptance. Generated HTML on one origin is not a browser security boundary.

## Rollout

1. Reserve this change and select one EXP owner (Bolted Flange).
2. Implement the static-file contract and scope replacement on a local staging tree.
3. Exercise the exact candidate renderer and local scope replacement in read-only EXP PR CI.
4. Add trusted artifact provenance and freshness checks before enabling an EXP-only Git publisher.
5. Transfer proven code onto a fresh DEV-based change; migrate environment routing with permanent qualification and rollback evidence.

## Risks and rollback

Never execute candidate Python in a write-enabled publication job. Reject unsafe paths, incomplete packages and unexpected scope names. Preserve existing source and generated refs during the pilot. Keep the existing live publisher until the new publisher has qualified its authorization and concurrent Git update behaviour. A same-origin TEST page requires an explicit trusted review; filesystem path isolation does not isolate browser scripts.

## Open questions

- [ ] Exact candidate CI and actual EXP render.
- [ ] Live publisher authorization, stale-source checks and concurrent Git publication.
- [ ] Migration of TEST generation and independent review retention.

## First checkpoint

EXP PR #515, source 284c7206: all six package tests passed, including all
four scope replacements. Regular EXP CI 49642748387 succeeded for Bolted
Flange and all selected module suites; CAD build and verification took 5.22 s,
total build pipeline 20.88 s. Pilot 49642748722 rendered 38 static files using
its own candidate renderer in 3.33 s, with CAD source 82db2a92. Uploaded
artifact 16927103628 is 1,844,601 bytes. No live write occurred.

Add a local Git publication fixture: check the exact renderer ref and the
selected generated scope tree, compare the staged sibling blobs and modes,
and retry a real competing non-force Git push. An unrelated build scope
advance must not invalidate an unchanged package. GitHub run authorization
and live activation remain separate gates.

## Second checkpoint

Source 2c2c7a8d passed regular EXP CI 49643292882 and the pilot
49643292976, including the competing local Git push and freshness tests.
The first contract still interpreted renderer-specific pages-build.json.
Current DEV adds release metadata to that file; the stable publisher
must not depend on it. Move renderer-evidence checking to the producer.
The transfer manifest is the only publisher schema. The durable plan
is hashed as opaque bytes, not reconstructed or parsed by the publisher.

Allow an exact, self-contained TEST package with no durable build commit.
Its CAD downloads must be included or have immutable verified locations.
The trusted workflow must authenticate the exact run/artifact and order
before it may publish such a package. This local test does not implement
GitHub authorization or independent live review routing.

Re-run the EXP pilot and verify the new contract against a different
renderer evidence format and a TEST package without build/test.

## Third checkpoint

Exact source c70a9b10 passed ordinary EXP CI 49643645742 and the independent
render pilot 49643645750. The publisher no longer interprets renderer evidence
and can accept a self-contained TEST package without a durable build commit.

Make TEST review identity part of the transfer contract, so an authorized PR
writes only test/pr-N. Preserve the existing TEST root and sibling PRs.
Store a publisher-generated receipt with the exact authenticated run number,
attempt, artifact and manifest hash. Reject older runs and different evidence
for the same attempt, including after a competing push. The local caller
supplies simulated authenticated identities; GitHub authentication and live
routing are not enabled in this change.

## Fourth checkpoint

Source 524143ca passed regular EXP CI 49644172861 and pilot 49644172932,
including independent PR scopes and publication-order checks.
Add the trusted GitHub resolver for permanent renderer runs and owner-authorized
same-repository DEV PR reviews. It derives the destination from exact workflow,
run, attempt, current PR and artifact API metadata. It requires a successful
renderer job and artifact-upload step independently of TEST verification status.
Reject ambiguous, foreign or stale requests. Bind the manifest to the resolved
scope, review number and renderer SHA. Test with independent API response
fixtures; no write-enabled workflow is activated in EXP.

## EXP permanent producer compatibility

DEV integration #516 uses the common static package contract but adds release
navigation not present on this historical EXP renderer. Keep EXP's own
renderer and its exact CAD pin. Add its branch-local producer without
importing DEV release code. The EXP dispatch uses the legacy MAIN route until
the new trusted publisher workflow is present on MAIN. After cutover the
EXP dispatch renders only build/exp, uploads the static package, and never
writes gh-pages. The pilot exercises the same producer against a sparse EXP
checkout. No CAD model or dependency pin changes; the permanent EXP build
and live writer remain subject to normal acceptance.
