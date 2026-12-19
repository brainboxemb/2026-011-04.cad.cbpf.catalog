# Change 0052 — Mounting Rail M8 source quality

Step0025, #278; related #5 and #133.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Clarify fabrication-first rail construction and preserve complete opening patterns.

## Previous situation and problem

Developed blank, perforations and folds needed readable physical dimensions and ownership; short rail uses distinct suppression condition.

## Implemented changes

Named section/perforation constants, derived end thresholds, used public rectangular developed blank and symbolic centre. Separated blank, cuts and folds; retained fixed-direction fold datum and four actual bend lengths. Bracket consumes rail-owned fixed dimensions.

## Verification method

Ran standard 250 mm and internal 50 mm rail cases, bracket and both consumers against unchanged independent geometry and edits.

## Verification results

Five cases and 47 edits passed in 62.92 s CAD / 78.77 s pipeline. Standard rail 32.43 s; short 2.83 s; two comparisons 13.54 s. Historical two-opening delta 222.4104647545135 mm³ retained.

## Deviations and limitations

Simple MFT still dominated a worker. Runtime preparation 9.30 s includes overlapping tasks. No controlled before/after speedup; no unnecessary fold-sketch dependencies adopted.

## Conclusion and acceptance

Accepted on DEV at `87a2a1f6987f036d55c589cf29df0a31ac7ba29f` through [PR #279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/279). Parked consumers explicitly checked, not reactivated.

## Remaining work

Investigate costly verification separately; retain existing fold datum until equivalent construction proven.

## Evidence

Historical runs: [48309631689](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48309631689), [48310047176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310047176), [48310065653](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310065653). See the [accepted delivery review](../history/reviews/step0025-m8-rail-quality.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0052-step0025-m8-rail-quality.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Make the single length-driven sheet rail understandable as an example
of fabrication-first CBPF. Name its section and perforation dimensions,
derive complete-profile thresholds, separate blank, openings and folds,
and use the public rectangular sketch primitive. Reuse rail-owned
fixed section dimensions in its bracket consumer. Explain the native
conditional cut instead of introducing a zero-count workaround.

### Scope and acceptance

- Preserve the one public length input, 250 mm default, 50 mm internal
  qualification, fixed 27 × 18 × 1.25 section, 15 mm opening, R1.25/K0.40,
  four 90-degree folds, opening station/radius/count and suppression
  identity. No physical design or material change.
- Keep all independent YAML, STEP reference bytes, verification tolerances,
  28 primary and two short-stock edits and selected edited reopens.
  Preserve the independent historical two-opening delta.
- Select actual rail, bracket, two-rail corner and Simple MFT owner in full
  (five model cases including internal short); all existing checks pass.
  Reuse rail section constants only in authoring, not independent tests.
- Consider a symbolic fold sketch if it simplifies the actual native
  history; prefer the accepted fixed-direction line when a length-dependent
  sketch adds risk or unnecessary dependencies. Record the disposition.
- No upstream pin, model activation, process flag or publication change.

### Checkpoints

Inspect source and independent contracts; refactor; full exact-head
qualification and review; policy merge, permanent checks and retrospective.
