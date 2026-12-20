---
name: change-report-authoring
description: Write or review a change document, change request or pull request description. Read before creating or editing a numbered change record.
---

# Change document authoring

A reviewer who does not know the history must be able to make a decision
after reading the document once. Write for the engineer who must approve,
implement or verify the change.

## 1. Workflow

1. Identify the reader and the decision they need to make.
2. Collect the facts: problem, current behaviour, intended behaviour,
   affected components and dependencies. Read the actual source when needed.
3. Mark missing facts as **[TO CONFIRM]**. Never invent them.
4. Write the document using the structure below.
5. Write the summary last.
6. Review the document against the checklist before requesting review.

Write the initial change record before implementation. Update its status
and evidence during delivery. Keep the final delivery review separate. Current guidance belongs in DHF architecture, not in a change record; dated investigation and accepted delivery evidence belong in DHF history. Notes is the open plan. Do not create parallel documentation trees.

## 2. Required structure for a proposed change

| Section | Question | Rule |
| --- | --- | --- |
| Title | What changes? | Name the action, actor and result. |
| Metadata | Who, when and what depends on it? | Table with status, author, decision, issue, base revision and dependencies. Include links when available. |
| Summary | What and why? | At most four sentences, without unexplained terms. |
| Problem | Why is it needed? | Explain the effect on the user or team before proposing a solution. |
| Behaviour | What happens now and afterwards? | Compare current and intended behaviour side by side. |
| Requirements | What must be true? | Number each requirement. One requirement per row. |
| Out of scope | What stays unchanged? | Short and concrete. |
| Verification | How is each requirement demonstrated? | Map every requirement to a check, method and expected result. Include limits where applicable. |
| Rollout | In what order? | Number the implementation and integration steps. |
| Risks and rollback | What can go wrong? | State controls, how to detect failure and how to restore the previous state. |
| Open questions | What is undecided? | Checklist; identify who must confirm the missing facts where known. |

For a small change, a section can be one line. For example:
"Rollback: revert the documentation change through the normal merge process."
Do not remove relevant requirements just to shorten a document.
Keep detailed references, actual run results and commit hashes in the metadata
or the appropriate verification row, not in the summary.

## 3. Engineering English

- Use one idea per sentence, preferably no more than 20 words.
- Name the actor: "The workflow checks ..." rather than "Checks are performed ...".
- Use no more than three consecutive nouns.
- Do not use slash chains such as PR/run/attempt/artifact.
- Use one term for each concept. Explain it at first use.
- Use "must" for a requirement and "will" for a consequence.
- Replace vague words such as "proper", "fresh", "usable" and "correct"
  with a condition that can be checked.
- Explain what each ticket number refers to.
- Describe the actual CAD operation or test instead of using "native"
  or "qualification" as a vague label.

## 4. Verification and evidence

Separate requirements, test methods, rollout and actual results.
For every requirement, identify a test with an independently defined
expected result. For geometry, give the expected dimensions and tolerances.
For software, include relevant refusal and failure cases.

Before implementation, check the actual CI selection rules for the proposed
files, including automatic DEV and MAIN checks. Use the existing test project
for infrastructure changes where it demonstrates the required behaviour.
A focused pull request does not automatically imply a focused permanent build.
If unrelated catalog models would be selected, explain why and identify a
narrower test scope. Do not silently remove required checks.

Distinguish a planned test, an automated test result and a live observation.
A successful test suite does not establish that a website was actually
published. Link the exact evidence and record any remaining checks.

## 5. Examples

| Avoid | Write instead |
| --- | --- |
| Owner-authorized rolling TEST publication | Let the repository owner publish a DEV pull request to TEST |
| Keep the existing checks, trusted stable checkout, no candidate code execution | The publication workflow must never execute code from the pull request. |
| Verify output unchanged | Compare file hashes of MAIN before and after publication. They must be identical. |
| Dispatch renderer after success | The workflow starts Pages only after publication succeeds. |

Example requirement and verification pair:

| ID | Requirement |
| --- | --- |
| R1 | The publication workflow must refuse a request from a user other than the repository owner. |

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Request from another user | R1 | Exercise the authorization condition with a non-owner identity. | Publication does not start. No TEST files change. |

Do not claim this example test has run. It illustrates how to write an
individually testable requirement, not a new publication policy.

## 6. Mandatory review before requesting review

- [ ] Can someone outside the team explain what changes and why after reading the summary?
- [ ] Are current and intended behaviour shown side by side?
- [ ] Is each requirement numbered and mapped to a test?
- [ ] Does every test have a method and an expected result?
- [ ] Have I checked the actual test selection, including permanent builds?
- [ ] Are risks, controls and rollback described?
- [ ] Are abbreviations and ticket references explained?
- [ ] Are unknown facts marked instead of invented?
- [ ] Do the status and evidence distinguish planned, tested and live behaviour?
- [ ] Are all existing requirements and acceptance limits preserved?

If any answer is no, revise the document. Do not use passing CI as a
substitute for a readable report.

Follow the existing development policy and change index. This skill adds
a writing and review requirement. It does not replace change control,
independent verification or the merge rules.

## 7. Final engineering review

A completed change record and every delivery review must answer the following
questions in this order (closely related sections may be combined):

1. Objective — what outcome was required?
2. Previous situation — how did the product or process work before?
3. Problem — what was insufficient, and why did it matter?
4. Implemented changes — what actually changed?
5. Verification method — what was checked, against which independent expectation?
6. Verification results — what was observed, with measured comparisons where applicable?
7. Deviations and limitations — what failed, was repeated, was not measured or remains unproved?
8. Conclusion and acceptance — was the objective met, and what was integrated or accepted?
9. Remaining work — what concrete work or decision is outstanding?
10. Evidence — exact revisions, CI runs and references supporting the conclusions.

Write for an engineer reading the document six months later. Explain the
functional outcome before referring to hashes, receipts or implementation
checkpoints. Move those identifiers to the evidence section. Update stale
status and open questions after integration. Do not copy a running log into
the final review. Never invent missing historical measurements; link the
original record for detail that is not needed in the main narrative.

For performance claims, identify the measured operation, inventory, profile,
start/end boundary and runner conditions. Distinguish a reduction in work
from a speedup of equivalent work. A green test or an accepted local change
does not establish a system-wide performance improvement. The reviewer must
check the original evidence before accepting a conclusion.

### Build-step timing in every delivery review

The maintainer requires a complete, explained history of every CI run for
the step or PR, not only the final successful run. The author of the review
collects and records this information; it is a reporting responsibility,
not a new CI archive or execution policy.

For each run and rerun, record its purpose, exact run/attempt link, workflow,
source revision, branch, and why that configuration was chosen. Include the
actual contents of the root build.yml used for that run (or identify an
identical configuration already reproduced in the review), and an immutable
link to the exact ci.yml and any relevant local CI configuration. Record the
effective module/model/target list, tasks, verification profile, output scope,
any automatic fallback or reused evidence, the result, and the reason for
each subsequent configuration change. Distinguish the requested list from
the targets actually built. Include failed, cancelled, superseded and
software-only runs; mark unavailable evidence explicitly. A later successful
run does not erase the earlier runs. Keep the report in the existing delivery
review location, with evidence links; do not introduce new CI workflows,
storage or archival code for this reporting requirement.

The maintainer also requires a complete, explained timing breakdown, not just
a CAD total or a list of workflow identifiers. Record the actual job steps
from the exact run, in order, including failed, repeated, skipped and
cancelled steps. Use a table with: stage/job and step, purpose (what work
it performs and why it was needed), elapsed seconds, result, and evidence.
Where the build reports nested phase or model timings, include all measured
phases (dependency and image preparation, setup, model generation, individual
verification operations, saves/reopens, exports and image generation, report
and artifact creation). Include publication and deployment jobs separately.
Record queue/dispatch delays and the full wall-clock interval when available.
Use a separate row for each actual step; distinguish jobs and child phases
whose elapsed times overlap, and never sum them into an invalid wall-clock
total. Explain unexpected work, unchanged files, retries and reuse. Mark
missing instrumentation or unavailable elapsed time as unknown, not zero.
Compare equivalent before/after inventories and profiles where relevant.
Keep the complete table in the review, and link the exact run as evidence.
This requirement changes reporting, not the verification or execution policy.

Use these timing labels consistently: **CAD build and verification time**, **total build pipeline time**, and **CI job time**. Name individual operations (parameter-change time, STEP comparison time, drawing export time). Never describe an inclusive CAD batch as kernel-only calculation or sum overlapping worker durations. Historical machine-readable labels remain unchanged.
