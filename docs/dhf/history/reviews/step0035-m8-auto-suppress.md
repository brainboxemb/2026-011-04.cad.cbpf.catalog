# Step0035 — M8 automatic pattern suppression

## Objective

Use the public automatic suppression mechanism for the short rail's transverse opening pattern.

## Previous situation and problem

The existing source used an explicit suppression switch. Direct construction at a length too short for the initial pattern was incorrectly treated as a requirement.

## Implemented changes

Enabled auto_suppress on the exclusive transverse sketch pattern. Retained a valid initial length of 250 mm and changed the short variant to 50 mm afterward. Updated the contract to reflect the agreed behavior.

## Verification method

Verified the standard and short rail, linked corner and consuming MFT with the existing independent opening, bend, volume and edit/reopen checks.

## Verification results

The final candidate passed in 66.20 s CAD / 80.19 s pipeline. The 50 mm rail had one round opening, one longitudinal slot, no transverse opening, four bends and volume 3951.400313430594 mm³ within existing limits. Standard and short rails passed 28 and two edits; linked corner three and Simple MFT four.

## Deviations and limitations

Repeated full qualification followed documentation updates and conflicts with a concurrently accepted clamp change. The original CBPF #803 request misinterpreted the agreed positive initial count and was withdrawn. Direct initial 50 mm construction was not demonstrated. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for automatic suppression under the stated initialization contract. No upstream change was required.

## Remaining work

Check public API semantics before opening a capability issue. Complete overlapping integrations before editing shared work requests and change indices. Keep the independent geometry and suppression identity checks.

## Evidence

Accepted on DEV on 2026-12-09; #305, Change 0062, PR #306.

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Standalone experiment | 48334076174 | Two cases, 30 edits passed |
| Full consumers | 5a330905 / 48338215598 | Four cases, 37 edits passed |
| Final full | 41c68654 / [48339147302](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48339147302) | Four cases, 37 edits passed |
| DEV primary | 48340043984 | Passed; no model owners selected |
| DEV impacted | 48340071108 | Passed; no model owners selected |
| Cleanup | 48340054599 | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0035-m8-auto-suppress.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
