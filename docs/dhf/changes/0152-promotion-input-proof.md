# Change 0152 — Check whether change reports leave CAD inputs unchanged

| Field | Value |
| --- | --- |
| Status | Integrated with Change 0153 on DEV and subsequently MAIN; diagnostic verified |
| Author | ChatGPT, at maintainer request |
| Decision | Investigate safe reuse of full CAD verification |
| Issue | #259 — avoid redundant CI for documentation changes |
| Infrastructure | i005 |
| Base revision | `228a96c7d010890104f07fb85d86369ef0817db7` |
| Dependencies | Existing CI module and Git history |

## Objective

Establish whether a later change report leaves the CAD inputs of an earlier verified revision unchanged. Prove the comparison independently before allowing it to influence promotion.

## Previous situation and problem

Promotion required independent full CAD evidence at the exact DEV source. Editing a Markdown report produced a new commit, even though no CAD inputs changed. This could force full verification of unchanged geometry.

## Implemented changes

The CI module gained a restricted Git comparison. It accepts identical trees or changes confined to regular numbered Markdown reports. It rejects unrelated or missing history, unknown paths and unsafe file types. This diagnostic did not change any promotion caller or skip any verification. Change 0153 subsequently connected the comparison to promotion and explicitly extended its permitted paths.

## Verification method

Use actual temporary Git histories to test report additions, edits and deletions. Exercise mixed CAD and documentation changes, renames, missing ancestry, executable files and symbolic links. Run existing promotion tests with the original callers unchanged.

## Verification results

The diagnostic candidate passed 151 CI tests in 1.649 s, including seven new test methods. No CAD owner was selected. The combined delivery with Change 0153 later passed 156 CI tests and the permanent DEV gates.

## Deviations and limitations

The diagnostic tested a file and ancestry comparison, not live reuse. It established no time saving. The shared CI implementation change itself required full permanent DEV checks.

## Conclusion and acceptance

The comparison was demonstrated and incorporated into the combined Changes 0152–0153 delivery through PR #447. The original diagnostic was not integrated separately. Its restricted scope remains essential to evidence reuse.

## Remaining work

See Change 0153 for the binding between original evidence and the promotion source. Do not expand the permitted paths without a separate verification contract.

## Evidence

Diagnostic `456fcaca1c3b575eee23511612cd9d7b7e40c120`: [48971000236](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971000236). Combined delivery [#447](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/447), DEV `f81f4b6c618740a18435150df9eedfb4cb8795d8`, final [48971930436](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971930436). MAIN inclusion via [#450](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/450). See [issue #259](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/259).

[Original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/0fa6017ca7b6de51a35ae99646df92735651ae68/docs/dhf/changes/0152-promotion-input-proof.md) preserves the complete historical evidence, initial open questions and chronology. Selected PR and Actions metadata and issue #259 were checked during this retrospective. Detailed timings are retained from the historical reports; no historical tests were rerun. Later MAIN inclusion was checked through promotion #450 and Git ancestry; this does not establish every live reuse case.

## Original acceptance contract

The original requirements, verification methods, rollout and rollback controls follow. They describe the original contract, not current outstanding work.

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Accept an identical Git tree or changes confined to regular numbered Markdown reports in `docs/dhf/changes/`. |
| R2 | Reject any other changed file, including model sources, verification contracts, references, dependency pins, CI code and unknown paths. |
| R3 | Reject missing history, unrelated commits, symbolic links, executable files and ambiguous path records. |
| R4 | Do not change the promotion receipt, selection, verification or publication decision in this diagnostic. |

### Out of scope

Skipping CAD builds, changing module impact, expanding the documentation allowlist, changing evidence format, and live TEST publication.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Report edits | R1 | Real temporary Git repository; add, edit and delete a numbered report and compare commits. | True for each pair and identical revisions. |
| Mixed changes | R2 | Change a report and each input category in turn, including unknown paths and rename into the report directory. | False for each pair. |
| Invalid history and file type | R3 | Compare missing and unrelated commits, executable reports, symlinks and unusual paths. | False in each case. |
| Existing promotion tests | R4 | Run the existing CI module suite without changing its promotion callers. | Existing results remain green; no CAD selected on candidate branch. |

### Rollout

1. Reserve this change and set the work branch to CI module tests only.
2. Implement the comparison and its tests within the existing CI module.
3. Run the tests without a CAD engine and review the exact candidate.
4. Keep the PR in draft. A later change must bind the original evidence to the new revision without rewriting the evidence.

### Risks and rollback

A broad file exclusion could hide a changed model input. The comparison allows only regular numbered report files and rejects everything else. The helper is not called by promotion, so this diagnostic cannot weaken the existing gates. Revert the candidate if tests fail. The current permanent CI policy treats changes to the CI module as full impact; integration would therefore trigger full DEV checks. Do not merge this diagnostic until its successor and permanent scope are reviewed.
