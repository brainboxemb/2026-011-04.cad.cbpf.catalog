# CBPF / SolidCraft Catalog

[Browse the catalog](https://brainboxemb.github.io/2026-011-04.cad.cbpf.catalog/) · [Development catalog](https://brainboxemb.github.io/2026-011-04.cad.cbpf.catalog/dev/)

A catalog of parametric CAD models built with [CBPF (CAD-Bridge Python Forge)](https://github.com/brainboxemb/lib.py.cad.cbpf), a lightweight, kernel-less Python CAD library. The catalog currently qualifies its models with SolidCraft and contains reusable components, subassemblies and complete assemblies.

The catalog was split from the fully qualified S107 `exp` lane of [the original SCPF catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft). Git history and independent geometry references are retained. The original SCPF catalog remains a separate project.

## Architecture

- `main`: stable source; `dev`: active CBPF development; `exp`: isolated experimental source (activation tracked in #383).
- Root `ci.yml` pins the exact accepted CBPF source commit and CAD runtime.
- Each physical model owner has its own `ci.yml`, `model.yml`, source and verification.
- Generated CAD output is stored in the separate `build` branch; the generated site is stored in `gh-pages`.
- Stable and development promotion follow the repository-local `/merge` policy.

Read the [Repository and CI Architecture](site/content/architecture.md) for workflow diagrams, configuration ownership, selection rules, implementation links and publication. See [the repository plan](docs/plan.md), [agent guidance](AGENTS.md) and [model verification](docs/model-verification.md). Sheet-metal and drawing consumer work will continue here; unqualified models remain parked.

## Open in CBPF Remote

Open the catalog folder as the Explorer workspace, then use **File > Open Project** on the desired owner's `cbpf/proj.yml`. For example, `models/components/hub75_frame_coupler/cbpf/proj.yml` lists all ten public couplers in the Target dropdown. Single-entry models use schema 1; variant families use schema 2. Shared import paths are relative to the project file. The descriptors do not change CI model sources. Actual Run and Apply with project imports depend on a Remote version that supports these operations; legacy dotted imports still require review (see #119).

## Licensing

Our original CAD designs, including their Python model definitions and generated CAD files, use [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Noncommercial use and adaptation are permitted under its terms, with attribution, a license reference, an indication of changes and share-alike for distributed adaptations.

Our repository-owned Python infrastructure under `modules/` uses [MIT](https://opensource.org/license/mit). Third-party rights and notices remain unchanged. See [Licensing](LICENSE.md) for the exact scope and MIT notice.
