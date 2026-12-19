# Change 0101 — Verification report planned versus recorded checks

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |
| Issue | [#348 — Verification reporting](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348) |

## Objective

Link verification results to independent specifications and show planned versus completed checks even after partial execution.

## Previous situation and problem

The existing report did not make declared edit and edited reopen coverage sufficiently visible. Missing execution could be mistaken for an unrequested check, and selected model-specific tests needed to be distinguished from their recorded results.

## Implemented changes

The report links the owner specification, independent YAML expectations and available local measurements. GitHub links use exact source revisions. It shows planned and completed declared edits and edited assembly reopens by profile, and resolved model-specific coverage separately. Shared edits are not counted twice; missing results are not passes.

## Verification method

Test missing, partial and completed evidence and baseline/focused boundaries. Exercise full Bolted Flange and inspect the actual report against the existing independent contract.

## Verification results

Initial and final candidates each passed 298 build tests and full Bolted Flange. The initial report showed 9/9 model-specific checks, 0/0 declared YAML edits/reopens and separate model-specific parameter edits. Final CAD build and verification took 4.29 s; pipeline 16.51 s. Permanent independent run reported 9/9 model-specific checks and 4.15 s CAD. All permanent gates passed.

## Deviations and limitations

The 0/0 declared edits count does not mean no model-specific edits occurred. Different run timings do not prove a reporting speedup. No CAD commands, expectations or selectors changed.

## Conclusion and acceptance

Accepted via [#366](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/366) at DEV `c9fbdcfb7f02ecab749d2ba45512fb6d9df387aa`. Report coverage and independent contract links are implemented.

## Remaining work

Maintain the distinction between declared and model-specific checks when adding future coverage. Durable cross-run history is separate.

## Evidence

Initial `d91c030221a65b52d42d16b379a68fc7b9bf2fae`: [48516309090](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48516309090); final `814a49359fe1a7cd89f7484cea99fe595ad1f53f`: [48516575375](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48516575375). Permanent [48516809225](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48516809225), [48516825885](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48516825885), [48516813002](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48516813002).

[Original record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2aeb608d5e2f4d129ad11cf245ea2f4eb14cf1af/docs/dhf/changes/0101-report-check-coverage.md) preserves the complete historical evidence and original wording. Integration PRs and selected CI metadata were checked; detailed timings and historical test counts are taken from the retained reports and [issue #348](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/348). No historical tests were rerun.

## Original acceptance contract

The original scope and acceptance expectations follow. They are retained as the historical contract, not as open implementation work.

### Checkpoints

1. Review the existing parameter verification, model test selection and verification path contracts.
2. Link existing owner specifications and independent expectation files, using exact source revision links in GitHub CI and local relative links otherwise. Link recorded nominal measurements when available.
3. Display planned and completed declared edits and edited assembly reopens, respecting the existing verification profile; report selected model test count only when actually resolved. Do not count shared edits twice or infer successful checks from missing evidence.
4. Extend existing unit fixtures for missing, partial and completed evidence and baseline/focused profile boundaries. Run build module tests and full Bolted Flange candidate; inspect actual report.
5. Integrate via /merge only after successful candidate checks; verify permanent gates.
