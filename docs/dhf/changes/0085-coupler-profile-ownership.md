# Change 0085 — Coupler profile ownership

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Keep single-use CAD profile construction in the owning sketch methods.

## Previous situation and problem

Three functions returned Path2D element lists used only once, obscuring actual construction without meaningful reuse.

## Implemented changes

Inlined the Center quadrant and Edge/Corner base profiles while retaining every element, radius, expression, sketch plane, reflection and extrusion. Updated the skill and AGENTS guidance; retained shared, loft and mathematical helpers.

## Verification method

Compared exact original element order and bound dimensions; selected ten coupler and five frame cases with original independent references and declared edit contracts.

## Verification results

Exact candidate CI passed; merged PR and permanent ordinary/independent DEV gates and cleanup verified. The initial source screen covered 98 Python files. No detailed final CAD duration is available in the retained change record or checked PR metadata.

## Deviations and limitations

Initial source screen is not engineering acceptance of all models. No evidence that this cleanup speeds up CAD. Remaining owner-specific review tracked by #133.

## Conclusion and acceptance

Accepted via [#349](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/349) at `0201f70201033b4ef4da0da0c6adbcf552543b50`. Original pending status superseded; no geometry or API change.

## Remaining work

Keep meaningful local construction methods; avoid single-use list wrappers and maintain actual shared geometry ownership.

## Evidence

Historical runs: [48492812518](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48492812518), [48493551570](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48493551570), [48493575790](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48493575790), [48493554293](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48493554293).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0085-coupler-profile-ownership.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source audit #133; maintainer review on 2026-12-10.

### Scope

Keep the Center quadrant and the Edge/Corner base profiles directly in
their owning sketch methods. The three module functions only return a list
of Path2D elements and each has one local call site. Preserve every path
element, parameter expression, corner radius, sketch plane, reflection and
extrusion. Keep reusable profiles used for both ends of a loft and genuinely
shared or mathematical helpers until their individual review is complete.
Do not change API pins, geometry, verification expectations or publication.

### Reading

Read AGENTS.md, the mandatory Forge authoring skill, pinned S128
model-authoring guide and Path2D, sketch reflection and extrusion records
during the current source review. The previous scan covered all 98 model
Python files at DEV 71996014e81b8141a7fc7c2d5926936d4d6c0451; it is an
initial screen, not an engineering acceptance of all models.

### Acceptance

- Keep actual CAD construction visible in the owning methods. Update the
  skill and AGENTS.md to reject gratuitous single-use list wrappers.
- Compare exact original path element order and bound dimensions. Full
  ten coupler variants and five dependent frame cases; include independent
  references, 21 coupler edit transactions and patterned assembly evidence.
- Inspect exact-head CI before merge and record permanent gates separately.
- Reporting and performance investigation are tracked in #348 and #10.
  No acceptance based on elapsed time alone.
