# Change 0058 — Curved clamp slot qualification

Step0031, #296, #133 A02; reserved on DEV f362355f2279b42b6f8dca833086135bf0066147, S128.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Determine whether the public curved-slot operation preserves editable clamp fit on S128.

## Previous situation and problem

S121 draft failed an edited envelope assertion; nominal simplicity alone did not establish associative behavior.

## Implemented changes

Tested rotated solid and rotated sketch-plane alternatives, then inspected solved sketch before extrusion. Rejected both construction replacements; restored original four-arc common.py byte-for-byte. Accepted only clearer diagnostics and independently derived lip centers, radii, sweep and bore direction using existing observations.

## Verification method

Compared both actual Free variants after interference 0.4→0.3 mm. Preserved independent geometry and tolerances, no extra native edits or face query. Final full checked both variants and eight edits.

## Verification results

A and B failed the first edit: X-max 5.086574669942 vs 5.136574669941 mm expected. C confirmed wrong sketch width: centreline R5.85 correct; outer R6.80 vs 6.85, inner R4.90 vs 4.85, lip R0.95 vs 1 and wall 1.9 vs 2 mm. Final verification-only candidate passed 6.46 s CAD / 19.05 s pipeline. Permanent gates passed.

## Deviations and limitations

Three deliberately failed experiments retained. Rotating sketch instead of solid did not fix the issue. Nominal geometry not proof of edits; engine/backend fix ownership not established. No unrelated consumer qualification or adopted speedup.

## Conclusion and acceptance

Verification-only accepted through [PR #297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/297). Curved-slot replacement rejected at S128; original model source retained.

## Remaining work

Keep existing profile until upstream CBPF #791 demonstrates the required edited geometry; qualify actual consumers before adoption.

## Evidence

Historical runs: [48326571726](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48326571726), [48326810091](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48326810091), [48327075153](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48327075153), [48327586701](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48327586701), [48327925758](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48327925758), [48327960694](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48327960694). See the [accepted delivery review](../history/reviews/step0031-curved-clamp-slot.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/b2437a0fca83d9dcddab47ef646480becc3dd70a/docs/dhf/changes/0058-step0031-curved-clamp-slot.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Use the public curved-slot primitive for the existing Free clamp ring if
both nominal and edited geometry remain identical. Historical S121 draft
#136 failed its first native edited envelope assertion. Establish whether
the accepted S128 pin resolves the actual consumer failure.

### Acceptance

- Both Free variants retain exact independent nominal and four edited
  geometry states each, complete 270-degree bore, material and existing
  STEP reference/tolerances. No physical design or parameter changes.
- Diagnose actual versus expected values on any failed native edit.
  Test actual clamp owners first; only expand to affected assemblies
  after the component candidate passes. Keep existing edit transaction
  count and independent geometry assertions.
- Distinguish a missing feature or association from an incorrect consumer
  orientation or test assumption. No private API, baked parameters or
  tolerance relaxation. If blocked, record exact rejected evidence and
  retain the accepted four-arc construction.
- No pin, process flag or publication change. Use normal exact-head
  qualification and policy integration for any accepted code.

### Checkpoints

Reserve change; review source and historical failure; focused actual
component full qualification; investigate and verify any public alternative;
qualify consumers if accepted; integration and retrospective.
