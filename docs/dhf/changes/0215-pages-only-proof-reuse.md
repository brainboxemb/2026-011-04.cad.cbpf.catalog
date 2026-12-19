# Change 0215 — Reuse complete CAD evidence for isolated Pages edits

| Field | Value |
| --- | --- |
| Status | Accepted on DEV and MAIN; live prior-source reuse measurement open |
| Author | ChatGPT, at maintainer request |
| Decision | Extend the existing conservative input comparison, not the promotion pipeline |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `f2a8cf53978eebdc6f7997fc7a7e3fd5cce0fd8f` |
| Dependencies | Existing full DEV evidence and MAIN reuse, Changes 0205 and 0213 |

## Objective

Avoid repeating full CAD verification for website-only MAIN promotions when complete earlier CAD evidence is still valid.

## Previous situation and problem

Promotion #564 changed three Pages sources, two Pages tests and documentation. Both permanent DEV checks ran 143 Pages tests and no CAD cases, but promotion ran all 82 full cases (300.39 s CAD) because the previous comparison admitted only change reports and the work request.

## Implemented changes

Extended the existing Git input comparison to a narrow set of existing Pages Python and test files, site Markdown and engineering documentation. The target checkout must be clean; the normal impact selection must identify no CAD owners and only Pages or no module. Additions, deletions, unknown paths and explicit model watches refuse reuse. Existing full evidence, current promotion baseline, all software tests and runtime/output checks remain required.

## Verification method

Reproduce the exact #564 path set in real Git fixtures. Test valid isolated edits and wrong checkout, dirty source, changed watch, layout, mode, executable or missing evidence. Run the existing promotion tests and all 82 cases for this infrastructure change.

## Verification results

The candidate passed 760 software tests and all 82 full cases (373.28 s CAD / 388.73 s pipeline). Ordinary DEV: 108.86 s CAD baseline. Independent DEV: 252.86 s CAD full. Promotion: 119.38 s CAD baseline. Permanent MAIN: 133.52 s CAD baseline. Both permanent scopes were published with unchanged sibling trees.

## Deviations and limitations

The promotion of this change reused exact full DEV evidence, not the new permitted earlier-source Pages proof. Real Git fixtures demonstrate the new comparison rules, but a live eligible prior-source promotion and its saving were not demonstrated by this record. The mounted repository can be read by model code, so external dependencies must be declared in model watches.

## Conclusion and acceptance

Accepted on DEV and MAIN via #568 and #569 for the tested conservative comparison. A production saving from the new prior-source reuse path remains unproved.

## Remaining work

Observe a naturally occurring eligible Pages-only promotion, verify exact earlier evidence and measure the actual work avoided. Do not introduce a broader exemption or manufacture a model change solely for timing.

## Evidence

Candidate [50291066212](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50291066212); Pages [50291066134](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50291066134). DEV `e1dc94999715b57d8dfcfbb730d3e076df344ecb`; ordinary [50292540507](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50292540507), independent [50292564477](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50292564477). Promotion [50293587480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50293587480); MAIN `6b0b681fa064364f7f96224531fd2ce58c1c0bf6`, permanent [50294247258](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50294247258); renderer/writer/deploy [50294929180](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50294929180) / [50295040466](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50295040466) / [50295108733](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50295108733).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/1c9533dbff5f8bdc0cb7a7a1b399a62d08af173e/docs/dhf/changes/0215-pages-only-proof-reuse.md) preserves complete historical chronology and detailed evidence. No historical tests were rerun.

## Original acceptance contract

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Admit only regular modifications of existing Pages source/test Python files, site content Markdown and the CI manual/live plan, in addition to the prior report rules. |
| R2 | For the new path classes, require the exact target tree in a clean checkout, the established module/model roots and model-only import pattern. |
| R3 | Use the existing discovered module and model impact selection. Require no CAD owners and only the Pages module (or no module for documentation). A Pages edit must actually select Pages. |
| R4 | Reject additions/deletions of the newly admitted paths, mode changes, renamed CAD inputs, unknown paths, model watches, missing configuration or ambiguous ancestry. |
| R5 | Retain complete original full evidence, current promotion baseline, all software tests, the existing runtime and complete-output checks and exact source identities. |
| R6 | Reproduce the actual #564 changed path set in real Git fixtures and test positive and negative impact decisions. Run the existing full CI and promotion tests before integration. |


### Out of scope

No new workflow, verification profile, receipt format, artifact
retention rule or reduction of CAD tolerances. No generic exemption
for workflow, dependency, module configuration or arbitrary site files.
No change to the pin or actual-image validation for skipping MAIN CAD.
No claim of a measured production saving until a later eligible
Pages-only promotion has been observed.


### Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R3, R6 | Real local Git fixture, actual project configuration and Pages module, reproduce #564 paths | Earlier and target trees differ only by allowed paths; Pages selected, no CAD owner |
| R2, R3 | Wrong checkout, dirty source, external model watch, full-impact Pages module, missing configuration, changed import layout | Input comparison returns false |
| R4 | Added/deleted Pages files, executable/symlink, arbitrary site asset, workflow or model change, existing malformed history tests | No reuse allowed |
| R5 | Existing complete promotion bundle, prior source, current baseline and actual MAIN image/immutable generated tree tests | Original evidence retained; refusal/fallback behavior unchanged |
| R6 | Full candidate CI; normal DEV and MAIN acceptance | All software tests and all 82 CAD cases pass for this CI module change |


### Risks and rollback

A path not known to the input comparison continues to require the
full gate. A missing, dirty or unexpected configuration cannot
authorize reuse. This change assumes external CAD dependencies follow
the repository's declared watch contract; the full primary baseline
still executes on the target source. Existing proof, runtime and
generated tree validation remains mandatory. Revert through the normal
merge process if the new path classes are not isolated.
