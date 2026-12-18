# Change 0215 — Reuse complete CAD evidence for isolated Pages edits

| Field | Value |
| --- | --- |
| Status | Candidate passed; merged to DEV, permanent gates pending |
| Author | ChatGPT, at maintainer request |
| Decision | Extend the existing conservative input comparison, not the promotion pipeline |
| Issue | [#10](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/10) |
| Base revision | `f2a8cf53978eebdc6f7997fc7a7e3fd5cce0fd8f` |
| Dependencies | Existing full DEV evidence and MAIN reuse, Changes 0205 and 0213 |

## Summary

A website-only change currently requires another full CAD build during
MAIN promotion. Allow earlier complete CAD evidence when Git and the
existing dependency selection both prove that the edits are isolated
to Pages and engineering documentation. Retain the promotion baseline
and all software tests. Keep the existing MAIN output reuse safeguards.

## Problem

Promotion #564 changed three Pages publisher sources, two Pages tests
and documentation. It changed no CAD model, CAD configuration or build
module. Both permanent DEV checks selected 143 Pages tests and zero CAD
cases. The promotion still ran 82 full CAD cases (300.39 s); permanent
MAIN ran 82 baseline cases (175.79 s). The existing input comparison
allowed only numbered change reports, their index and the work request.

## Behaviour

| Current | Proposed |
| --- | --- |
| Pages edits make earlier full evidence ineligible | A narrowly defined Pages edit may reuse complete earlier full evidence |
| Full promotion when no exact full DEV evidence exists | Baseline plus validated prior full proof if the existing checks succeed |
| Ordinary MAIN regenerates unchanged output | Existing complete-output reuse may retain the prior output if all checks succeed |
| All module tests, exact source and immutable artifacts | Unchanged |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Admit only regular modifications of existing Pages source/test Python files, site content Markdown and the CI manual/live plan, in addition to the prior report rules. |
| R2 | For the new path classes, require the exact target tree in a clean checkout, the established module/model roots and model-only import pattern. |
| R3 | Use the existing discovered module and model impact selection. Require no CAD owners and only the Pages module (or no module for documentation). A Pages edit must actually select Pages. |
| R4 | Reject additions/deletions of the newly admitted paths, mode changes, renamed CAD inputs, unknown paths, model watches, missing configuration or ambiguous ancestry. |
| R5 | Retain complete original full evidence, current promotion baseline, all software tests, the existing runtime and complete-output checks and exact source identities. |
| R6 | Reproduce the actual #564 changed path set in real Git fixtures and test positive and negative impact decisions. Run the existing full CI and promotion tests before integration. |

## Out of scope

No new workflow, verification profile, receipt format, artifact
retention rule or reduction of CAD tolerances. No generic exemption
for workflow, dependency, module configuration or arbitrary site files.
No change to the pin or actual-image validation for skipping MAIN CAD.
No claim of a measured production saving until a later eligible
Pages-only promotion has been observed.

## Design

The CAD container imports the pinned Forge wheel and build module;
the catalog imports model source from models/**/cbpf. The Pages module
has self-only impact and consumes generated artifacts. The reviewed
build entrypoint, plan, runtime, configuration, publication and
verification path modules do not import the Pages publisher.
The reviewed CI entrypoint, discovery, selection, runner and promotion
modules likewise do not import it. The module test runner executes
each test suite in its own subprocess.

The full repository is mounted read-only in the CAD container, so
the Python import path alone is not proof of arbitrary file access.
Model owners must declare external dependencies in their existing
watch lists. The new comparison checks those lists using the normal
selection function. It rejects other source changes and unfamiliar
layouts. This is a conservative repository contract for trusted
source, not a sandbox against arbitrary Python.

Use the current Git NUL-delimited raw diff validation. Admit only
modifications of existing regular files in the exact path classes.
For these new paths, discover the actual target project and run
the existing changed_selection function. A clean target tree and
zero affected CAD owners are additional conditions, not substitutes
for the original complete evidence validator.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R3, R6 | Real local Git fixture, actual project configuration and Pages module, reproduce #564 paths | Earlier and target trees differ only by allowed paths; Pages selected, no CAD owner |
| R2, R3 | Wrong checkout, dirty source, external model watch, full-impact Pages module, missing configuration, changed import layout | Input comparison returns false |
| R4 | Added/deleted Pages files, executable/symlink, arbitrary site asset, workflow or model change, existing malformed history tests | No reuse allowed |
| R5 | Existing complete promotion bundle, prior source, current baseline and actual MAIN image/immutable generated tree tests | Original evidence retained; refusal/fallback behavior unchanged |
| R6 | Full candidate CI; normal DEV and MAIN acceptance | All software tests and all 82 CAD cases pass for this CI module change |

## Rollout

1. Reserve this record before code changes.
2. Extend the existing input comparison and its real Git tests.
3. Check all existing promotion and CI tests.
4. Keep this candidate separate until #567 completes its exact promotion.
5. Integrate with full permanent acceptance. Measure the next actual
   eligible Pages-only promotion without manufacturing a model change.

## Risks and rollback

A path not known to the input comparison continues to require the
full gate. A missing, dirty or unexpected configuration cannot
authorize reuse. This change assumes external CAD dependencies follow
the repository's declared watch contract; the full primary baseline
still executes on the target source. Existing proof, runtime and
generated tree validation remains mandatory. Revert through the normal
merge process if the new path classes are not isolated.

## Open questions

- [x] Full candidate acceptance.
- [ ] Permanent DEV and MAIN acceptance.
- [ ] Actual eligible Pages-only promotion and elapsed time.

## Candidate checkpoint

PR #568 at `7e2acb13cd614a3dbf9f6cdd8cd84320ab1c5755` passed full CI
50291066212: 760 software tests, including five new real-Git test
methods, and all 82 full CAD cases. CAD elapsed time was 373.28 s and
total pipeline time 388.73 s. Independent Pages 50291066134 passed.
The normal merge-policy workflow integrated DEV
`e1dc94999715b57d8dfcfbb730d3e076df344ecb` after the preceding MAIN
promotion and deployment had passed. Permanent acceptance remains
open; these times qualify the infrastructure implementation, not a
measured saving from a subsequent Pages-only promotion.
