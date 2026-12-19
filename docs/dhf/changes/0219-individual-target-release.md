# Change 0219 — Release an individual CAD part

| Field | Value |
| --- | --- |
| Status | Accepted on MAIN, 19 December 2026 |
| Author | ChatGPT, at maintainer request |
| Decision | A public CAD target can have its own release, independent of source ownership |
| Issue | [#578](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/578) |
| Base revision | `97b47244224a64e966e2eea2ea74c66e645b624f` |
| Dependencies | Changes 0181–0191; existing exact MAIN build and full qualification proof |

## Summary

The release selector currently accepts a model owner, not an individual
part. This prevents a user from releasing a part stored inside an assembly
family. Use the existing public target ID for independent releases and retain
the current source layout and qualification requirements.

## Problem

The Simple MFT owner defines 23 public targets. These include the assembly,
five subassemblies and 17 parts. The rail corner bracket already has its
own STEP, STL and SolidCraft document. Selecting it must not require
releasing the other 22 targets or moving it to a new owner.

## Behaviour

| Before | Intended |
| --- | --- |
| Release selects an owner and all its public variants. | Release can select an existing public target, including an assembly or a part. |
| All variants share the owner's release version. | Each selected target has an independent version and downloadable package. |
| The website associates releases with the owner. | The website shows the matching target's releases without assigning them to siblings. |
| Source and dependency closure are copied for reproduction. | Retain that conservative source closure. Source ownership does not imply product release. |

For example, release `mft-rail-corner-bracket` at 1.0.0 without releasing
`mft-rail-corner-insert` or `simple-mft-assembly`. Use the existing
public target IDs; do not introduce a second product registry.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Resolve the selected public target uniquely from the exact accepted MAIN inventory. Refuse unknown, parked and qualification-only targets. |
| R2 | Give each released target an independent version, package path, ZIP and tag. Record its real source owner separately. |
| R3 | Include the selected part's generated CAD files. Retain the immutable source closure, notices and full verification evidence. Do not label other parts as released. |
| R4 | Retain the existing complete assembly release capability. Distinguish assembly component files from independently released products. Do not infer assembly membership from directory ownership alone. |
| R5 | Show the selected target's version and downloads on the corresponding catalog view; do not attach the version to sibling targets. |
| R6 | Preserve explicit owner authorization, immutable package bytes, collision refusal, idempotency, exact source and build proof, and historical releases. |

## Out of scope

No CAD model changes, ownership reorganization, parameter changes, scheduling
changes, new release service or actual production publication. Do not change
the EXP pilot's historical package.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1 | Multi-target fixture plus unknown, parked and private IDs | Only an active public target can be selected. |
| R2/R3 | Package two sibling parts at 1.0.0 and inspect manifests and ZIPs | Distinct paths/tags; each public product inventory contains its selected part only; exact original source, CAD blobs and proof. |
| R4 | Existing assembly release fixture and explicit assembly-content test | Assembly can still include required component files without creating sibling releases. |
| R5 | Pages fixture with two independently versioned siblings | Only the intended target receives each link; family navigation remains usable. |
| R6 | Real-Git publication, duplicate and negative tests; normal DEV and MAIN gates | Previous versions unchanged, conflicting package refused, no stale or unverified release, no implicit publication. |

## Rollout

1. Reserve this change and inspect existing release and Pages contracts.
2. Resolve target identity and source closure through the existing pipeline.
3. Keep target selection consistent through preview, publish and distribution.
4. Update website indexing and the operator documentation.
5. Verify the multi-target and existing assembly fixtures, then follow normal
   DEV and MAIN acceptance. Do not start a production release.

## Risks and rollback

Owner IDs can coincide with public target IDs. Define the selector semantics
explicitly and avoid an ambiguous family fallback. Existing manifests and
historical versions must remain readable and immutable. Retain source
dependencies conservatively rather than inferring Python imports.
Revert the source change through normal merge policy if validation fails;
do not rewrite generated release history.

## Selection decision

The existing release workflow input will identify a public target by default.
Keep explicit family selection for an intentional complete family package,
using the existing owner closure. This is not a second release service.
The release key remains the selected ID. If an assembly target shares its
ID with the family owner, the two package scopes cannot occupy the same
version: existing immutable collision rules refuse different bytes.
Family packages are labelled as such and are not separate releases of
each contained sibling. For a target package, include generated inputs
only for the existing declared execution dependency closure. Keep all
source-owner dependencies and their qualification evidence.

## Open questions

- [x] Retain the existing complete family package as an explicit selection. Do not infer more detailed assembly membership than the existing owner contract.
- [x] Candidate implementation, tests and permanent acceptance.
- [x] No production model or version was chosen or published; the first real release is a separate owner decision under #492.

## Acceptance

PR #581 integrated on DEV. Candidate 50531747513, permanent DEV 50531974657, and independent full DEV 50532005972 passed. The MAIN promotion #623 and permanent MAIN 50533335675 passed. MAIN rendering, trusted publication and deployment succeeded. The release capability is accepted; no production package was created. See the [final engineering review](../history/reviews/change0219-0223-0225-final-delivery.md) for the exact evidence and measurements.
