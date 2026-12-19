# S121 catalog upgrade and actual length-driven MFT consumer

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; S121 subsequently promoted to MAIN |

## Objective

Adopt exact accepted CBPF S121 and restore the actual length-driven MFT consumer without compiler workarounds.

## Previous situation and problem

Actual consumer failed source compilation on S119; S120 native joint and S121 scalar switch fixes were accepted upstream.

## Implemented changes

Pinned immutable S121 84e953381052c73319491a52aea43ddcc3c7234a and retained SolidCraft 0.57.0/container v0.3.13. Adopted already-reviewed length-driven MFT source under canonical owner; unchanged rail module. Left rail gains intended complete round at 512.5 mm; historic STEP stays missing 17 actual cuts.

## Verification method

Verify upstream snapshot identity, targeted MFT independent geometry and four edits, reconcile #114, full 63-case catalog plus modules, permanent gates before stable promotion.

## Verification results

Targeted 47880199845 passed 213 build tests, 11 bodies, 40/40/21 openings, linked definitions, four edits and left historical 17-region delta 2210.9207250064574 mm³; native 121.12 s / host 135.24 s. Exact full #115 47881292491 and permanent DEV passed. Later 64-case stable S121 #125 included separate Hinge delivery.

## Deviations and limitations

Historical reference discrepancy intentionally retained; one round opening decreases current rail volume 153.39807878857 mm³. No fixed workaround or limit change. Later inventory changes prohibit direct performance comparison.

## Conclusion and acceptance

Accepted #115 at 46a5e6e26d26d0cc9ede6a89062e3b6295be56a2; upstream #620 notified. Hinge separate (0012).

## Remaining work

Maintain exact immutable pin and actual consumer verification; retain physical historic/current delta.

## Evidence

Historical runs: [47877954744](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47877954744), [47880199845](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47880199845), [47881292491](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47881292491), [47883709168](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47883709168), [47883726507](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47883726507), [47894340275](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47894340275), [47895627498](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47895627498).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0011-s121-catalog-mft.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Scope and evidence
CBPF S120 (#628) introduces the native revolute relationship. S121 (#633,
change 0288) fixes fixed scalar expressions in automatic sheet switches.
The accepted source 378aacfef98f915b5409a44dd865249019ebe2f8 and tagged
snapshot/step0121 84e953381052c73319491a52aea43ddcc3c7234a have the same tree
62b5e650cf036275fc876e3efae62fe4a860e326. Permanent upstream qualification
47877954744 passed. Keep SolidCraft 0.57.0 / container v0.3.13 unchanged.

The actual Simple MFT diagnostic at 9eed1ab532555d11fb022c09c7632a88d0acad49
failed at source compilation on S119. Adopt exactly its already-reviewed
length-driven source and independent checks into the canonical owner, retaining
the existing assembly class name and adapting only the reference sidecar path.
The reusable rail source is unchanged (blob 947aa54d66cbe9994a6545e6f8bb2972b4710814).
No fixed parameter workaround, manual repeat count, tolerance or asset change.
The 519 mm left rail gains the source-intended complete round at 512.5 mm;
its independent volume decreases by 153.39807878857 mm³. Its retained
historical STEP intentionally remains missing 17 actual cuts. All other
geometry, four saved edits, two exposed inputs, placement, linked identity
and reference obligations remain unchanged.

### Acceptance checklist
- [x] Verify immutable S121 tag and accepted source tree.
- [x] Targeted actual consumer: all 11 closed bodies, two linked 1000 mm
  rails and one independent 519 mm rail; 40/40/21 complete openings,
  two exposed root parameters, four saved edits, zero unwanted interference,
  independent historical left-rail delta of 17 regions.
- [x] Review exact native evidence; report upstream #620 only on success.
- [x] Reconcile the accepted rear-board verification work (#114) before
  starting full qualification; never invalidate its in-flight run.
- [ ] Full existing catalog (63 active cases) and all module tests on the
  exact final S121 candidate; no additional independent full rerun before
  the required source and gate are ready.
- [ ] Merge by policy and verify permanent DEV qualification.
- [ ] Hinge remains a separate consumer change after the accepted pin;
  no static joint surrogate or premature activation.
