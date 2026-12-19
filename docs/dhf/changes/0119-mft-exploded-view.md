# Change 0119 — Simple MFT native assembly review view

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Give the existing MFT assembly a stored exploded review view.

## Previous situation and problem

Users needed a readable assembly-order presentation without moving physical occurrences. The existing renderer could not preserve an active view through checkpoint/reopen.

## Implemented changes

Declared one named view with eleven explicit occurrence movements in world mm; kept assembled presentation default. Added model-specific saved-view and restoration checks to existing tests, not a second renderer.

## Verification method

Verified exact stored view and observed occurrence IDs, eleven displacements, displayed bounds/volumes, unchanged physical transforms/BOM, restoration and complete interference. Retained all four original edits and independent reference checks.

## Verification results

Candidate passed 46.93 s CAD / 58.20 s pipeline. Permanent full passed 52.94 / 66.53 s. All eleven movements and restored physical checks passed.

## Deviations and limitations

Stored native view qualification is not website image or visual acceptance. Rendering remains a separate generic adapter correction; offsets are illustrative, not a disassembly path.

## Conclusion and acceptance

Accepted via [#390](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/390) at `e9660bc63ab3b48f981f52ff6cd0b23df0bfe3a0` for model presentation.

## Remaining work

Use same-session capture in Change 0120 and review actual image composition separately.

## Evidence

Historical runs: [48573477837](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48573477837), [48575080360](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48575080360), [48575105929](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48575105929), [48575085175](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48575085175).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0119-mft-exploded-view.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Catalog #45 and #40, first actual consumer requested in CBPF #604. Start from accepted DEV `3bd882503bc16ebae430b8fdf0858568b794f196`. Keep S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0.

### Objective and limits

Declare a named, stored, native exploded view on the existing Simple MFT assembly. Separate the guide and dog upwards, work surface upwards, extension to the right, support rails outwards, and the two brackets/inserts below/outside their respective left corners. Use exact named child references and fixed presentation-only displacements in world mm; no changed physical occurrence, component definition, design parameter, reference or acceptance limit. The authoring guide and S128 `components.with-exploded-view`, `show-exploded`, executable `examples/exploded_views`, and native view acceptance prove this vocabulary. Keep assembled presentation as default.

The existing snapshot configuration accepts `exploded_view`, but historical checkpoint/reopen rendering loses active presentation at this pin. Generic same-session screenshot selection remains #45 and the template #113, not a second renderer in model code. This first change qualifies the stored model view and actual displayed geometry; do not activate an exploded website snapshot or claim image acceptance yet. HUB75 #40 follows the MFT consumer and generic renderer.

### Acceptance

1. Existing MA-01–MA-05, all eleven bodies/placements, all four parameter edits and original independent reference checks remain green in full qualification.
2. Reopened saved assembly contains exactly the named view, with one observed native occurrence for each of the eleven intended model-local movements. Verify requested displacements independently of the authoring source.
3. Select the observed view ID, verify displayed body bounds translate by the expected world XYZ offsets without volume/closure changes; verify physical occurrence transforms and BOM remain unchanged. Restore assembled in `finally`, then verify original body bounds and complete interference again. Use the existing model-specific test and saved document; no new model roots, generic test framework, extra parameter transaction or physical geometry workarounds.
4. Review the exact candidate and integrate only through `/merge` after a successful full gate. Permanent DEV evidence required before declaring the model change accepted. Visual review and publication remain pending generic snapshot support.
