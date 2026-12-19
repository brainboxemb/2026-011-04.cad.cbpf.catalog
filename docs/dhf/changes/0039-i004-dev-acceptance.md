# Change 0039 — i004 DEV acceptance

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; full inventory and publication outside original scope |

## Objective

Integrate the reviewed EXP build, CI and website implementation into DEV while retaining the temporary one-owner publication freeze.

## Previous situation and problem

The EXP experiment contained reviewed architecture improvements but also experimental source and selection. Copying its tree wholesale would change accepted DEV inputs and risk generated publication.

## Implemented changes

Transfer 67 reviewed module/site files and two frozen workflow definitions. Reconcile ten overlapping file pairs, retain existing workflow tests and extend TEST request boundary coverage. Preserve all model and reference bytes, verification contracts and root S128 toolchain pins. Keep EXP-only fixtures separate.

## Verification method

Compare exact source trees and overlaps, run all five software modules and full Bolted Flange with nine tests and 16 edits. Require normal merge, ordinary DEV and independent full gates. Verify MAIN and generated branches unchanged.

## Verification results

Exact PR full CAD took 5.02 s, pipeline 18.68 s. Permanent DEV baseline took 0.94 s CAD / 13.55 s pipeline; independent full took 4.26 s CAD / 16.86 s pipeline. All listed gates passed.

## Deviations and limitations

Only one owner was active, so the times do not establish whole-catalog performance. Publication activation and full 52-case verification were intentionally excluded. Later notification defects belong to the subsequent independent Pages cutover, not this original transfer.

## Conclusion and acceptance

Accepted via [#232](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/232) at DEV `1321a7d4eb9f36b74a3676ee290fd1a2d697d653`. The reviewed shared architecture was integrated without model or pin changes.

## Remaining work

See 0111–0115 for complete inventory and publication restoration. Preserve the historical EXP evidence, not its temporary fixtures in DEV.

## Evidence

Candidate [48264503867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264503867), merge [48264715601](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264715601), permanent [48264747831](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264747831) / [48264767440](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264767440), cleanup [48264752334](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48264752334). [i004 review](../history/reviews/i004-ci-build-pages.md); original EXP `122ec9e2055ef0308813921fadf8a3e650f93757`.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0039-i004-dev-acceptance.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Issue #177. Authorized by the maintainer on 2026-12-09.
Base DEV: `9d732dc18ef41a4458b87b2752346d783ada909c`. EXP source: `122ec9e2055ef0308813921fadf8a3e650f93757`.

### Objective

Integrate the reviewed i004 build, CI and website improvements into DEV. Keep the existing reduced catalog and publication freeze from Change 0021.

### Scope

- Transfer the 67 reviewed module and site files and the two frozen production workflow definitions. Preserve the existing production workflow tests and extend them to cover the new TEST request boundary.
- Keep the complete DEV model tree, references, verification contracts and root toolchain pins byte-identical.
- Keep one active owner (Bolted Flange). No model reactivation, MAIN promotion, generated branch writes or publication authorization change.
- Keep EXP-only fixtures and workflow separate. Retain the experiment evidence by exact source links.

### Acceptance checkpoints

1. Verify the ten overlapping DEV/EXP file pairs against the reviewed record; reject unreviewed overlap.
2. Run all five production software modules and full Bolted Flange verification at the current S128 pin. Require the nine model tests and 16 parameter edits, with no changed acceptance limits.
3. Preserve the exact-head CI gate, independent DEV qualification, and normal /merge policy. Both Pages jobs remain frozen. No direct source merge.
4. After integration verify permanent DEV build and independent qualification; confirm MAIN and generated branches unchanged.
5. Record the retrospective and close i004 integration after the permanent checks. Full 52-case catalog qualification and publication activation remain a separate change.
