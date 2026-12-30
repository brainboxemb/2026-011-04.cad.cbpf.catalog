# CBPF / SolidCraft Catalog

[Browse the catalog](https://brainboxemb.github.io/catalog.cad.cbpf/) · [Development catalog](https://brainboxemb.github.io/catalog.cad.cbpf/dev/)

A catalog of parametric CAD models built with [CBPF (CAD-Bridge Python Forge)](https://github.com/brainboxemb/lib.py.cad.cbpf), a lightweight, kernel-less Python CAD library. The catalog currently qualifies its models with SolidCraft and contains reusable components, subassemblies and complete assemblies.

The catalog was split from the fully qualified S107 `exp` lane of [the original SCPF catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft). Git history and independent geometry references are retained. The original SCPF catalog remains a separate project.

## Architecture

- `main`: stable source; `dev`: active CBPF development; `exp`: isolated experimental source (activation tracked in #383).
- Root `ci.yml` pins the exact accepted CBPF source commit and CAD runtime.
- Each physical model owner has its own `ci.yml`, `model.yml`, source and verification.
- Generated CAD output is stored in the separate `build` branch; the generated site is stored in `gh-pages`.
- Stable and development promotion follow the repository-local `/merge` policy.

Read the [Repository and CI Architecture](site/content/architecture.md) for workflow diagrams, configuration ownership, selection rules, implementation links and publication. See [the repository plan](docs/plan.md), [agent guidance](AGENTS.md) and [model verification](docs/model-verification.md). Sheet-metal and drawing consumer work will continue here; unqualified models remain parked.
