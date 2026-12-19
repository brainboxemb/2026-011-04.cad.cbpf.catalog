# Step0043 — Hinge axis source

## Objective

Use the same physical knuckle coordinates for the hinge geometry and its fixed joint anchor.

## Previous situation and problem

The joint anchor duplicated literal Y/Z coordinates (33 and 4 mm) already defined by the knuckle.

## Implemented changes

Referenced the existing knuckle fields, used the public wildcard import and added local section/orientation comments. Retained the fixed construction-time frame, joint name, limits and model reference.

## Verification method

Ran six joint drives, the 90-degree save/reopen and restored 60-degree pose against the existing independent contract.

## Verification results

The full candidate passed in 1.19 s CAD / 16.99 s pipeline. Only the Hinge model.py blob changed within the owner; independent geometry and expectations remained unchanged.

## Deviations and limitations

S128 AnchorFrame accepts literal coordinates only. The hinge has no user dimensions; this change does not establish an editable joint anchor or continuous collision-free motion. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for removing duplicated source dimensions. No new library capability or physical strength proof.

## Remaining work

Retain the shared coordinate ownership. Request associative joint-anchor behavior only for an actual editable design requirement.

## Evidence

Accepted on DEV on 2026-12-09; #133 A14, Change 0070, PR #325.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Initial full PR | 671fb8b3 / [48366979291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48366979291) | Passed |
| Final full PR | d7544c77 / [48367275071](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48367275071) | 1 case, six joint drives, existing 90-degree save/reopen and restored 60-degree pose passed |
| DEV primary | 48367662206 | Passed |
| DEV impacted | 48367688219 | Passed |
| Cleanup | 48367667199 | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0043-hinge-axis-source.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
