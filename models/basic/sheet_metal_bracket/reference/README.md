# Reference files

| File | Purpose and provenance | Git blob |
| --- | --- | --- |
| [SOURCE.md](SOURCE.md) | Original source provenance, checksums and design notes. | `4d1bba03aef60f85ab6a4b84ba4c346864f26ab1` |
| [Sheet Metal Bracket.json](Sheet%20Metal%20Bracket.json) | Owner-supplied SolidCraft model JSON export, 2026-11-25. | `f587c469e3bd535336b5f9e8973791f6b6ce6080` |
| [Sheet Metal Bracket.sc](Sheet%20Metal%20Bracket.sc) | Owner-supplied SolidCraft model document, 2026-11-25. | `e30985e53c7cdb43c6fee9bc2fb235cf49d7c9a9` |
| [production-reference.step](production-reference.step) | Retained historical production geometry; see provenance below. | `c6323c6ebe53cfcdc5f5af10e0578235ab646326` |

The blob IDs identify the retained bytes, not a fresh regeneration.

## STEP provenance

| Field | Verified provenance |
| --- | --- |
| Local file | `production-reference.step` |
| Git blob | `c6323c6ebe53cfcdc5f5af10e0578235ab646326` |
| Located publication | 2026-11-28 10:13:07 UTC |
| Original artifact | [main/models/sheet-metal-bracket/model.step](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/sheet-metal-bracket/model.step) |
| Build revision | `e510a554cd7effb2f944bcf232b37a90fce4c2e0` |
| Source | [models/basic/sheet_metal_bracket/scpf/model.py](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/f11194fff7f49c36d2eeecdca1a41e2384bd6cbe/models/basic/sheet_metal_bracket/scpf/model.py) at `f11194fff7f49c36d2eeecdca1a41e2384bd6cbe` |
| Forge | v0.26.0 / `cfb8979495adf4c98ae41aacda2ba2ddb3d154dd` |
| SolidCraft | 0.50.0 |
| Runtime | `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8` |
| Runtime digest | `sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7` |
| Evidence | [CI 46133468672](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672), [build plan](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/build-plan.json), [native commands](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/sheet-metal-bracket/solidcraft.json) |
| Parameters | Original entrypoint defaults; evaluated native inputs in the pinned command JSON. |
| Export timestamp | Not established; publication time is verified. |

### Retrieval and regeneration

In a separate historical repository checkout (Bash, Python 3.12 and Docker):

```bash
git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/sheet-metal-bracket/model.step > /tmp/sheet-metal-bracket-archived.step
git hash-object /tmp/sheet-metal-bracket-archived.step
git checkout --detach f11194fff7f49c36d2eeecdca1a41e2384bd6cbe
python -m pip install PyYAML==6.0.2
# In this disposable checkout only, set dependencies.solidcraft.image:
# ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7
PYTHONPATH=modules/build/src python -m cad_model_build --repo . --namespace main --model sheet-metal-bracket --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
```

Generated result: `build/main/models/sheet-metal-bracket/model.step`. Verify against the
unchanged retained asset; do not overwrite or publish it. The archived bytes
match the recorded blob. Fresh historical native replay is not yet demonstrated.

The [historical S107 migration checkpoints](../../../../docs/dhf/history/design/models/basic/sheet_metal_bracket/migration-checkpoints.md) preserve the earlier draft and activation evidence. They are not current instructions.
