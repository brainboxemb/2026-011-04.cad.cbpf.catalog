# Change 0087 — Catalog verification history

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; authenticated retrieval demonstrated separately |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Provide a read-only overview of latest attempted and successful verification for every configured model variant.

## Previous situation and problem

A per-build report cannot tell whether an earlier full result still applies. Parked, unselected and failed variants may not have current evidence. Candidate success is not independent permanent qualification.

## Implemented changes

The existing history reader retrieves a bounded window of completed Actions records and binds archives to exact run, attempt, source, variant and profile. It distinguishes latest attempt, successful full and independent full. Relevant source/dependency changes mark evidence stale; unavailable history marks it unknown. The report includes parked and internal cases. It does not publish or add a scan to normal CI.

## Verification method

Use fixtures for successful, failed, focused and repeated attempts, wrong source or plan, unselected cases, relevant and irrelevant changes, missing history and independent qualification. Exercise existing artifacts and full five-case HUB75 frame verification as specified.

## Verification results

Nine core fixtures were added. Exact candidate CI [48495750668](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48495750668) passed; permanent DEV CI, independent qualification and cleanup passed. The original report does not retain a separate candidate timing table.

## Deviations and limitations

The overview is bounded by the selected search window and available artifacts. Authenticated live retrieval was not established by this delivery; Change 0100 later demonstrated it. Automatic refresh, durable retention and complete history are not implemented here.

## Conclusion and acceptance

Accepted via [#352](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/352) at DEV `56d8e0cf2f0b3898116c2ad7c61b92452b2298ec`. The read-only cross-run report is a diagnostic aid, not a promotion receipt.

## Remaining work

See Changes 0098–0100 for exact profiles, attempts and authenticated retrieval. Preserve missing-evidence reporting.

## Evidence

Candidate `21647310fd0a8b12258f5b7489be88c96e647be4`: [48495750668](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48495750668). Permanent [48496350096](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48496350096), [48496377797](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48496377797), [48496355846](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48496355846).

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0087-catalog-verification-history.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Objective

Produce a read-only catalog overview from retained Actions artifacts. Every
configured variant, including parked and qualification-only variants, must
appear. Distinguish the latest recorded attempt, latest successful full run
and latest independent full qualification. A work-branch success is not a
permanent qualification.

### Design

Reuse the existing GitHub history reader, artifact retrieval and build-plan
completion validation. Read a bounded explicitly reported window of completed
CI runs, including failures, for the chosen permanent target lane. Include
same-repository PR attempts only when their base lane is independently
identifiable. Identify exact run/attempt, source revision, variant and profile.
Do not infer a rerun's identity from an old artifact with an ambiguous name.
Keep candidates visibly separate from independently qualified permanent
sources. Compare the recorded source to the current source, conservatively
mark changed relevant owner/dependency/shared inputs as stale and unavailable
Git history as unknown. Do not treat unrelated docs as geometric evidence.

The first delivery is an explicit read-only report command. It does not
publish, write a generated branch, change promotion rules, or add network
scanning to every ordinary build. Automatic persistence and a complete
historical backfill remain separate follow-up work. Report the actual search
window and missing/expired/ambiguous evidence; do not claim exhaustive history.

### Acceptance

- Unit fixtures for full/failed/focused/repeated attempts, unselected variants,
  wrong source/plan, candidate vs independent full qualification, missing
  history, relevant dependency changes and unrelated changes.
- Use actual existing artifacts and CI identity where available. No CAD
  checks are added or removed. Full five-case HUB75 frame verification also
  provides individual timing evidence for the slow patterned variants (#10).
- Existing CI and merge gates remain authoritative. No new step, dependency,
  activation, tolerance, publication or geometry change.
