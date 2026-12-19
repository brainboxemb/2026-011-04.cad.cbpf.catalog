# Change 0107 — Flex Bench Dog construction

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Express the existing cross slot by physical dimensions and a readable mechanical build sequence.

## Previous situation and problem

Absolute cross vertices obscured slot width and arm length. The source decomposition rule needed to distinguish meaningful engineering methods from one-use lists.

## Implemented changes

Separated head, stem, cross cut and logo construction; retained original top chamfer order. Replaced twelve absolute vertices by directional path lengths with four tangent radii. Clarified Stepdown guidance.

## Verification method

Checked ordered theoretical vertices/radius positions against original and ran Free STEP, ten edits, two configuration changes, Installed reopen and four consumer edits.

## Verification results

Both owners passed in 52.59 s CAD / 70.39 s pipeline. Dog 5.65 s; MFT 52.09 s. Permanent gates passed. No independent expectation changed.

## Deviations and limitations

Different worker times are not additive elapsed time. No physical roof rounding, height inputs or controlled speedup.

## Conclusion and acceptance

Accepted via [#374](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/374) at `7673e3e3ee232663c652f6389c0be58db51915bc`. Original geometry and checks retained.

## Remaining work

Keep height inputs in 0108 and rounded root design in #260 separate.

## Evidence

Historical runs: [48529153858](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48529153858), [48529601850](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48529601850), [48529618978](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48529618978), [48529605477](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48529605477).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0107-flex-bench-dog-construction.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #372, parent #133. Express the accepted cross slot through public dimension-driven Path2D and make the component's build sequence readable. Separate functional height inputs (#373) and physical slot roof rounding (#260) are not part of this geometry-preserving change.

### Design and dependencies

Worktop datum Z=0, head and collar above it, tapered Free or nominal Installed stem below it. A single closed cross with four concave tangent radii cuts upwards 16 mm leaving 4 mm of material. Preserve the current logo, dimensions, chamfer selection, operation order, configuration, nominal reference, all saved-edit tests and command counts. CBPF S128 18dfc7c33ce0191dc572619cb4c41fbc374efb17, SolidCraft 0.57.0. Read AGENTS, skill, development policy, live plan, independent Flex Bench Dog verification specification and public Path2D, Start, Right, Down, Left, Up, Polygon2D, Sketch, extrude contracts and editable path radius example. No private API.

### Checkpoints

1. Clarify the Stepdown Rule in AGENTS and the existing skill: a meaningful one-use engineering operation merits a method, a one-use element list does not. Keep sketches and material operations together.
2. Keep build() as a mechanical sequence (head, stem, slots, top chamfer, logo). Replace the twelve absolute cross vertices with directional path lengths and four tangent radii at the corresponding vertices. Check ordered vertex equality and radius placement against the original. No overlapping profiles or new helper mini-language.
3. Full exact-head qualification of Flex Bench Dog and Simple MFT assembly, including nominal Free reference STEP, all existing saved parameter edits/restores, Installed configuration and reopen, consumer checks. Preserve exact expected values and limits; inspect the actual command trace. No activation or publication changes.
4. Integrate with /merge only after successful candidate evidence; inspect permanent DEV gates. Record outcomes, including failures, before calling accepted.
