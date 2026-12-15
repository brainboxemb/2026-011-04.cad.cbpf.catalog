# Independent original corner assembly reference

Production STEP blob `c4fb39ba3440a55e04aa8b9548ef52bd835ca01e`, native commands blob `cb5db68f29502cc8c5527a7237d42966c65cc169`
from [historical build](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/tree/e510a554cd7effb2f944bcf232b37a90fce4c2e0/main/models/mft-rail-corner-assembly).
Publication 2026-11-28 10:13:07 UTC, source
`f11194fff7f49c36d2eeecdca1a41e2384bd6cbe`, path
`models/subassemblies/mft_rail_corner_assembly/scpf/model.py`.
Forge v0.26.0 `cfb8979495adf4c98ae41aacda2ba2ddb3d154dd`, SolidCraft 0.50.0,
runtime `ghcr.io/brainboxemb/cad-solidcraft:v0.3.8@sha256:f4a6f4c3ee4cf3bc036c2ac36077a1e5c70586919cb997e02494b7a0687a4ed7`.
[Historical CI](https://github.com/brainboxemb/2026-011-02.cad.solidcraft/actions/runs/46133468672).
Export timestamp not established. Default 150 mm rails, one repeat, 100 mm pitch.

Retrieve with `git show e510a554cd7effb2f944bcf232b37a90fce4c2e0:main/models/mft-rail-corner-assembly/model.step`
and check with `git hash-object`. For fresh regeneration, in a disposable historical
checkout of the source above, Python 3.12 with PyYAML 6.0.2 and Docker, set
the exact runtime image above in ci.yml, then run:
```bash
PYTHONPATH=modules/build/src python -m cad_model_build --repo . --namespace main --model mft-rail-corner-assembly --forge-ref cfb8979495adf4c98ae41aacda2ba2ddb3d154dd
```
Never overwrite the retained reference or publish. Fresh replay not yet proven.
The old bracket predates the approved driver-access design change #28;
retain it unchanged and distinguish this from migration parity.
