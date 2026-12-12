# Independent STEP reference

| Field | Verified provenance |
| --- | --- |
| Local file | `production-reference.step` |
| Git blob | `75527c31906361eb5e5d85c9cb5cbc9d41e1cc2c` |
| Located publication | 2026-11-28 10:13:07 UTC |
| Original artifact | [main/models/simple-mft/model.step](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/simple-mft/model.step) |
| Build revision | `e510a554cd7effb2f944bcf232b37a90fce4c2e0` |
| Source | [models/components/simple_mft/scpf/model.py](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/f11194fff7f49c36d2eeecdca1a41e2384bd6cbe/models/components/simple_mft/scpf/model.py) at `f11194fff7f49c36d2eeecdca1a41e2384bd6cbe` |
| Forge | v0.26.0 / `cfb8979495adf4c98ae41aacda2ba2ddb3d154dd` |
| SolidCraft | 0.50.0 |
| Runtime | `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8` |
| Runtime digest | `sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7` |
| Evidence | [CI 46133468672](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672), [build plan](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/build-plan.json), [native commands](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/blob/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/simple-mft/solidcraft.json) |
| Parameters | Original entrypoint defaults; evaluated native inputs in the pinned command JSON. |
| Export timestamp | Not established; publication time is verified. |

### Retrieval and regeneration

In a separate historical repository checkout (Bash, Python 3.12 and Docker):

```bash
git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/simple-mft/model.step > /tmp/simple-mft-archived.step
git hash-object /tmp/simple-mft-archived.step
git checkout --detach f11194fff7f49c36d2eeecdca1a41e2384bd6cbe
python -m pip install PyYAML==6.0.2
# In this disposable checkout only, set dependencies.solidcraft.image:
# ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7
PYTHONPATH=modules/build/src python -m cad_model_build --repo . --namespace main --model simple-mft --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
```

Generated result: `build/main/models/simple-mft/model.step`. Verify against the
unchanged retained asset; do not overwrite or publish it. The archived bytes
match the recorded blob. Fresh historical native replay is not yet demonstrated.

The current worktop omits five central holes from the historical 51-hole layout and adds 1 mm top lead-ins to 46 dog holes and eight slots. This original STEP remains the independent unchamfered reference, verified against the retained complete profile in `verify/historical-worktop.yml`; the current geometry has a separately calculated and verified boundary delta.
