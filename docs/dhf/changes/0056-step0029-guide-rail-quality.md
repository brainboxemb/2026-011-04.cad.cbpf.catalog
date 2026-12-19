# Change 0056 — Guide Rail profile quality

Step0029, #291. Reserved on DEV acf99da3a51f6c4586b2faaf9bd42907d032e435; S128.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Transfer active section ownership to CBPF and strengthen independent straight-boundary verification.

## Previous situation and problem

Active geometry depended on historical SCPF data; guide centering duplicated the rail width.

## Implemented changes

Copied measured 59/99-point sections to active profile module, retaining historical blobs independently. Used pinned literal reader without importing CAD; reused reader for MFT proof and rail-owned Festool width for assembly centering.

## Verification method

Preserved six original rail length edits and four consumer edits; checked all faces and edges, independent section areas, envelopes, volumes, presentation and nominal saved checks.

## Verification results

Three cases and ten edits passed in 68.41 s CAD / 79.41 s pipeline. Festool 2.24 s, Makita 3.88 s, MFT 67.70 s. Exact final tree merged and permanent gates passed.

## Deviations and limitations

Boundary checks at edited lengths are not all-state saved reopen or physical fit proof. Requirement cross-reference corrected in review; executed test was already correct. No third-party original STEP or controlled speedup.

## Conclusion and acceptance

Accepted on DEV at `614b72c577cc2af64e5889f77c4fc9f587c82015` through [PR #292](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/292). Original independent coordinates and expectations unchanged.

## Remaining work

Keep active profiles owner-local and independent historical source pinned; investigate assembly cost rather than short rail builds.

## Evidence

Historical runs: [48320904882](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48320904882), [48321353821](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48321353821), [48321383937](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48321383937). See the [accepted delivery review](../history/reviews/step0029-guide-rail-quality.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/b2437a0fca83d9dcddab47ef646480becc3dd70a/docs/dhf/changes/0056-step0029-guide-rail-quality.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Give active CBPF ownership of the fixed measured extrusion profiles.
Retain historical SCPF coordinates byte-for-byte as independent design
evidence. Verify every straight boundary segment and surface, not only
stock envelope and volume. Reuse the same independent reader in Simple MFT.

### Scope and acceptance

- Both measured profiles retain exact 59/99 vertices, 184.2 × 10.5 /
  182.5 × 10.28 mm section and 446.7737 / 461.2817955 mm² area.
- Preserve one editable length, profile selection, symmetric extrusion,
  material and the 600 → 400 → 1000 → 600 mm edit sequence. Check all
  faces and edges at each edited state using the existing independent
  profile oracle; retain every existing envelope, volume and presentation
  check and nominal saved-document check.
- Pin original SCPF coordinate blobs and parse literal points without
  importing model code. Share the independent source with Simple MFT
  reference proof. Use the actual Festool width in assembly authoring.
- Qualify both rail variants and actual Simple MFT assembly in full.
  No physical design, independent expected YAML, historical coordinate
  or STEP bytes, tolerances, upstream pin, process flags, new framework
  or publication change. Third-party original STEP is not retained.

### Checkpoints

Source and independent contract review; implementation; full exact-head
qualification and review; policy integration, permanent gates and retrospective.
