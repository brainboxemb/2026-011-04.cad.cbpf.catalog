# Change 0036 — Basic reference documentation

Issue [#223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/223). Documentation follow-up to steps 0003–0013; no new functional milestone.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Inventory and document every existing basic-model reference file with provenance.

## Previous situation and problem

Reference directories needed owner-local navigation and explicit source history; original assets must remain independent and unchanged.

## Implemented changes

Audited eleven owners, added/completed six reference READMEs with relative links, purpose and provenance; no empty reference directories created.

## Verification method

Compared each listed path and Git blob against original tree, checked relative links and ran normal DEV integration gates.

## Verification results

Six existing directories, five owners without directories; 16/16 original assets inventoried, all original blobs unchanged, 18/18 relative links resolve. Candidate and permanent gates passed. PR CI job 36 s, selected project step 25 s including overhead.

## Deviations and limitations

Unknown historical provenance remains unknown. No separate CAD timing or active labor measurement; elapsed PR creation to permanent acceptance 2 min 37 s is not labor.

## Conclusion and acceptance

Accepted through [PR #224](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/224) at `db3dc6726522b08d9df5195ce3d6b2eac71906a9`. Documentation-only follow-up; no new functional milestone.

## Remaining work

Maintain inventories when references change; keep original source records.

## Evidence

Historical runs: [48253330799](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253330799), [48253590072](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253590072), [48253609693](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253609693), [48253622819](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253622819), [48253612994](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48253612994).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0036-basic-reference-readmes.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and scope

Audit all eleven basic model owners. Each existing reference directory must have a README that lists every other file with a relative link, purpose and known provenance. Keep original assets, source records, CAD code, verification contracts, dependency pins and activation unchanged. Do not create empty reference directories or change other owners, EXP, MAIN or publication.

### Checkpoints and acceptance

1. Inventory the DEV Git tree and existing provenance.
2. Add or complete owner-local README inventories; retain historical source records and identify unknown provenance.
3. Compare every listed path and reference blob against the original Git tree; require zero missing entries and zero changed reference assets.
4. Submit a DEV-targeted PR with the existing CI and merge policy. Record actual acceptance status.
