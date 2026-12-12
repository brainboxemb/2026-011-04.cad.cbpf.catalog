# Change 0152 — Check whether change reports leave CAD inputs unchanged

| Field | Value |
| --- | --- |
| Status | Draft; diagnostic only |
| Author | ChatGPT, at maintainer request |
| Decision | Investigate safe reuse of full CAD verification |
| Issue | #259 — avoid redundant CI for documentation changes |
| Infrastructure | i005 |
| Base revision | `228a96c7d010890104f07fb85d86369ef0817db7` |
| Dependencies | Existing CI module and Git history |

## Summary

A change report can invalidate earlier CAD verification even when no CAD input has changed. Add a small Git comparison that checks whether only numbered Markdown change reports changed. Test this comparison independently before allowing it to affect promotion decisions.

## Problem

The promotion code looks for a complete independent DEV result at the exact source revision. A later change report prevents that result from being considered. The promotion then repeats the full model checks. The current policy correctly refuses incomplete evidence; that protection must remain.

## Behaviour

| Current | Intended in this change |
| --- | --- |
| Exact source required for promotion. | Exact source still required. |
| No independent check for changes confined to numbered reports. | CI can calculate whether an older ancestor differs only in regular Markdown change reports. |
| Full fallback when evidence is unavailable. | Full fallback unchanged. |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Accept an identical Git tree or changes confined to regular numbered Markdown reports in `docs/dhf/changes/`. |
| R2 | Reject any other changed file, including model sources, verification contracts, references, dependency pins, CI code and unknown paths. |
| R3 | Reject missing history, unrelated commits, symbolic links, executable files and ambiguous path records. |
| R4 | Do not change the promotion receipt, selection, verification or publication decision in this diagnostic. |

## Out of scope

Skipping CAD builds, changing module impact, expanding the documentation allowlist, changing evidence format, and live TEST publication.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Report edits | R1 | Real temporary Git repository; add, edit and delete a numbered report and compare commits. | True for each pair and identical revisions. |
| Mixed changes | R2 | Change a report and each input category in turn, including unknown paths and rename into the report directory. | False for each pair. |
| Invalid history and file type | R3 | Compare missing and unrelated commits, executable reports, symlinks and unusual paths. | False in each case. |
| Existing promotion tests | R4 | Run the existing CI module suite without changing its promotion callers. | Existing results remain green; no CAD selected on candidate branch. |

## Rollout

1. Reserve this change and set the work branch to CI module tests only.
2. Implement the comparison and its tests within the existing CI module.
3. Run the tests without a CAD engine and review the exact candidate.
4. Keep the PR in draft. A later change must bind the original evidence to the new revision without rewriting the evidence.

## Risks and rollback

A broad file exclusion could hide a changed model input. The comparison allows only regular numbered report files and rejects everything else. The helper is not called by promotion, so this diagnostic cannot weaken the existing gates. Revert the candidate if tests fail. The current permanent CI policy treats changes to the CI module as full impact; integration would therefore trigger full DEV checks. Do not merge this diagnostic until its successor and permanent scope are reviewed.

## Open questions

- [ ] Verify whether additional documentation paths can be safely excluded in a later change.
- [ ] Establish original source and target source provenance in the promotion receipt before enabling reuse.
- [ ] Check the candidate test result and the exact permanent selection before integration.

## Evidence

Diagnostic candidate `456fcaca1c3b575eee23511612cd9d7b7e40c120`, PR #447, [run 48971000236](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48971000236): 151 CI tests passed in 1.649 s, including all seven new methods. No CAD owner selected. Permanent integration not attempted. Change 0153 extends the tested helper to the promotion path.
