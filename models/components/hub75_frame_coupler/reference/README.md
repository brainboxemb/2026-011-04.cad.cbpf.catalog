# HUB75 frame coupler — independent STEP assets

These are independently replayed Medium reference states from the original
authoring documents, not exports of the candidate. The original source
JSON [hub75-screen-2panel-couplers.json](hub75-screen-2panel-couplers.json) is pinned at Git blob
`a33efc1531e6e14116bd667f584ff9bb5659c0a7`; see [SOURCE.md](SOURCE.md).
The recorded upload digest discrepancy is preserved. Tube interfaces also
use the pinned [receiver source](../../../subassemblies/hub75_display_frame_2panel/reference/hub75-screen-2panel-couplers-clamp%283%29.json) blob `11d33d7c67e54bb993df1cb6c1005bf351d4a7c3`
and recovered [rail source](../../../subassemblies/hub75_display_frame_2panel/reference/hub75-screen-2panel-couplers-clamp.json) blob `2c2d566ff80d00b798f63758b751fc98117999f1`.

## Asset inventory

| File | Git blob | Generation family |
| --- | --- | --- |
| [center/production-reference.step](center/production-reference.step) | `a4276df8726df1909f2c38e87cde47a36f8c1f5d` | Center |
| [corner/left-patterned-reference.step](corner/left-patterned-reference.step) | `8acdfabe3e6c27a70af34690b7d995d738108eec` | Patterned |
| [corner/left-reference.step](corner/left-reference.step) | `aee56830a866a80c17bfd8d197e65480d00e4e8c` | Corner plain |
| [corner/left-tube-patterned-reference.step](corner/left-tube-patterned-reference.step) | `a976d0cea21d8dbc0cd3d4e6e0395139915aec78` | Tube interfaces |
| [corner/left-tube-receiver-patterned-reference.step](corner/left-tube-receiver-patterned-reference.step) | `409fb913b13bcc25a95b8bd14ec2b008bbb4af47` | Tube interfaces |
| [corner/left-tube-receiver-reference.step](corner/left-tube-receiver-reference.step) | `64a0baac00f7f0fc5b22587800f302d892ce4597` | Tube interfaces |
| [corner/left-tube-reference.step](corner/left-tube-reference.step) | `d7283bd0d6755fe575f3b4120cd5891cbc9fc608` | Tube interfaces |
| [corner/right-patterned-reference.step](corner/right-patterned-reference.step) | `f6332f954b92562778bf2dc4d51c2772dd55ae10` | Patterned |
| [corner/right-reference.step](corner/right-reference.step) | `44175fd54620991fca20148396fa60bd8633440e` | Corner plain |
| [corner/right-tube-patterned-reference.step](corner/right-tube-patterned-reference.step) | `f7d7762b3bda48bcac1615b15dbeb2b8a6a6b681` | Tube interfaces |
| [corner/right-tube-receiver-patterned-reference.step](corner/right-tube-receiver-patterned-reference.step) | `d6786f81e6afaf0d3f8bf4228b85d1eb540b848d` | Tube interfaces |
| [corner/right-tube-receiver-reference.step](corner/right-tube-receiver-reference.step) | `8f7c6aa57375918b7cd463ecf40a3c8f1f443598` | Tube interfaces |
| [corner/right-tube-reference.step](corner/right-tube-reference.step) | `a6b651fe09832e8bd0917c65fbc9060e604cd006` | Tube interfaces |
| [edge/patterned-reference.step](edge/patterned-reference.step) | `f3462cfac601dacc6374fcb7f5cd50f08127e913` | Patterned |
| [edge/production-reference.step](edge/production-reference.step) | `96c41ad2d93dcb038b5b0ec07074cf96438fe5ad` | Edge plain |
| [edge/tube-patterned-reference.step](edge/tube-patterned-reference.step) | `bdbc07b3752fc0a446618e7a4e935faf9f25573e` | Tube interfaces |
| [edge/tube-receiver-patterned-reference.step](edge/tube-receiver-patterned-reference.step) | `9b211eaaa07b6221113f615e4e99e21f76118cb0` | Tube interfaces |
| [edge/tube-receiver-reference.step](edge/tube-receiver-reference.step) | `275f0c96741d6301b01c9ee203ff02d62e54e57e` | Tube interfaces |
| [edge/tube-reference.step](edge/tube-reference.step) | `341b162c8fc8f741ac790a44422250af3c8f0c6d` | Tube interfaces |

## Exact generation evidence

All independent replay runs below used SolidCraft 0.54.1 and runtime
`ghcr.io/brainboxemb/cad-solidcraft:v0.3.11`, actual digest
`sha256:558ed1e01eee94607f0eb568dc2e37c77c1c66c4385a3f90a8d5cdb551ab5039`
observed in their CI logs. Dates are UTC run start/end, not invented export
timestamps. Exact diagnostic source and configuration live at each linked
source commit. Fresh replay in this cleanup has not been executed.

| CI run | 2026-12-04 UTC | Exact historical source | Forge DEV pin | Artifact |
| --- | --- | --- | --- | --- |
| [47324050799](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47324050799) | 11:18:41–11:20:02 | [42b8c3c4d559b4e6d87262b31ed09320d2bfea35](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/42b8c3c4d559b4e6d87262b31ed09320d2bfea35) | S82 / `1d27a6109fb659420ae7bffe3d06c7004fe9c839` | Retained Git STEP blob |
| [47375486564](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47375486564) | 16:23:58–16:25:01 | [2bfb3fd1e2a11ced8e0063a3ee1461551dc780e0](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/2bfb3fd1e2a11ced8e0063a3ee1461551dc780e0) | S87 / `abb0397c27a4c86a462d7445e0deb053665ab5f3` | [15860368317](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47375486564/artifacts/15860368317) |
| [47373613271](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47373613271) | 16:14:01–16:14:46 | [987d4bc8233f20275612a4764d9f53cbe484b3ff](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/987d4bc8233f20275612a4764d9f53cbe484b3ff) | S87 / `abb0397c27a4c86a462d7445e0deb053665ab5f3` | [15860189332](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47373613271/artifacts/15860189332) |
| [47387067895](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47387067895) | 17:26:43–17:28:19 | [792482b0fc9e0b887157f38780b1b186388d35c6](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/792482b0fc9e0b887157f38780b1b186388d35c6) | S87 / `abb0397c27a4c86a462d7445e0deb053665ab5f3` | [15866668739](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47387067895/artifacts/15866668739) |
| [47396803111](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47396803111) | 18:21:13–18:24:58 | [dce24ed9d0e7c4c227f1fbba7fe646e2d18d24ef](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/dce24ed9d0e7c4c227f1fbba7fe646e2d18d24ef) | S87 / `abb0397c27a4c86a462d7445e0deb053665ab5f3` | [15876350604](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/47396803111/artifacts/15876350604) |

The rows above are ordered Center, Corner plain, Edge plain, Patterned,
Tube interfaces. The retained original numerical state definitions, volumes,
spacing/tolerances, transfer evidence and exceptions are in the model-local
[center](../verify/center/verification.md),
[corner](../verify/corner/verification.md) and
[edge](../verify/edge/verification.md) verification contracts.

## Retrieve and regenerate

Pin the runtime in the disposable historical checkout as described in the
[manual](../../../../docs/dhf/architecture/manual.md), retaining the original exact Forge
DEV pin and snapshot. Do not rely on the image tag alone.

Retrieve any exact archived asset by Git blob in this repository. For example
`git cat-file blob <git-blob> > /tmp/reference.step` in Bash; confirm with
`git hash-object /tmp/reference.step`. Never overwrite the retained asset.

For independent regeneration use a detached checkout of the exact source
commit of the corresponding run in the historical SCPF catalog. Its
original `ci.yml`, matching `build.yml`, CAD build runner and
diagnostic hook are the executable recipe; use Python 3.12 and the pinned
Docker image digest above. The original diagnostic builds use namespace
`exp` and the selected models recorded in the historical build file.
Run the historical workflow's selected build locally without publication.
The retained replay helpers in `../verify/center/reference-replay.py`,
`../verify/corner/reference-replay.py`, `../verify/edge/reference-replay.py`
and `../verify/edge/reference-pattern-replay.py` are independent numeric
source recipes; the exact tube oracle is preserved in its historical source
tree, not a new candidate-derived generator. Compare freshly regenerated
geometry against the corresponding immutable STEP using the existing
contract. No physical Installed fit or new radius-design approval is implied.

The Center numeric fixture [center/reference-source.json](center/reference-source.json)
is retained byte-for-byte (`bd868082a3d1c8e378971e436dfb2db3fe68aa60`).
The replay scripts are verification-only; the current CBPF model does not
use them as geometry inputs.
