# Change 0118 — Corner Bracket principal seat axis

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Use a public principal-axis direction for the vertical screw-seat revolve.

## Previous situation and problem

The vertical seat used Vector(-1,0,0) although full revolution about the same infinite line does not depend on direction.

## Implemented changes

Replaced the direction with Axis.X, retaining symbolic AxisLine origin, section, sweep and pattern. Documented offset axis; no new coordinate transformation.

## Verification method

Ran all three bracket variants and both Wood LED consumers with original geometry, signed cone-axis witnesses, 41 bracket edits, reopens and independent STEP.

## Verification results

Five variants, 93 edits, 32 named checks and three STEP comparisons passed in 95.06 s CAD / 107.18 s pipeline. Permanent gates passed.

## Deviations and limitations

Positioned/rotated sketch-local principal-axis revolve remains unsupported in the pinned contract; upstream #840 and catalog #331 remain open. No controlled speedup.

## Conclusion and acceptance

Accepted via [#389](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/389) at `3bd882503bc16ebae430b8fdf0858568b794f196`. Only axis direction changed.

## Remaining work

Keep symbolic axis-line origin until the public local-origin capability is verified.

## Evidence

Historical runs: [48570953028](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48570953028), [48572175465](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48572175465), [48572196185](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48572196185), [48572181863](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48572181863).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0118-corner-bracket-principal-axis.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Follow-up to catalog step0014, issue #331 and approved Change 0040. DEV baseline `fd07d5d1d0341fcddc5ab5399551f2b74091ac26`; CBPF S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0.

### Objective and limits

Apply the maintainer's explicit principal-axis correction to the vertical screw seat: replace `Vector(-1, 0, 0)` with `Axis.X`, retaining the exact symbolic AxisLine origin. A full 360-degree revolution about the same infinite line removes the same material regardless of the direction of that line. Keep the existing section and direct cut/pattern order. Document why the axis line is offset. The pinned revolve API and its executable turned-cylinder example support Axis.X; `RevolveIR` requires coplanar symbolic axis placement and currently rejects positioned/rotated sketch frames. The desired reusable local Path2D with positioned principal-axis revolve remains blocked by CBPF #840. No interim coordinate transformation or new helper API.

### Acceptance and checkpoints

1. Review the actual bracket source, verification specification, pinned authoring guide, revolve record, example and IR validation. Confirm the full sweep and unchanged line, section, parameters and pattern direction.
2. Select Corner Bracket and its two Wood LED Display consumers in existing full qualification. No other owners, pins, expected values, tolerances, activation or reference assets change.
3. All CB-01–CB-06, all 41 bracket edits, three edited reopens, signed cone-axis witnesses, Fillet production STEP and existing command counts pass unchanged. Both consumer full checks, independent references and edited assembly save/reopen checks pass. If the engine reports a different signed cone axis, investigate; do not weaken the evidence to force acceptance.
4. Review the exact candidate and integrate only through the existing merge policy after successful qualification. Record permanent DEV evidence separately. No claimed performance improvement from a direction-only change.
