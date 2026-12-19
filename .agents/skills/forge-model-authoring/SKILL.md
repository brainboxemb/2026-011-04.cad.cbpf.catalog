---
name: forge-model-authoring
description: Design, write, modify and review declarative parametric CAD models using the public CBPF (Forge) API. Read before any CAD model source work, including reviews and refactors.
---

# Forge model authoring

CBPF is a CAD modeling language hosted in Python. Write the construction a
mechanical designer intends, not a Python implementation of geometry algorithms.
A successful build or matching STEP is not sufficient evidence of good model code.

## Required reading before designing or editing

1. Read the catalog AGENTS.md, the model's actual source and independent design
   requirements. Read root ci.yml to identify the exact CBPF dependency revision.
2. At that revision of [CBPF](https://github.com/brainboxemb/lib.py.cad.cbpf),
   read model-authoring.md. Consult the relevant public API records under
   api/modeling/ and their linked executable examples. Read the placement,
   coordinate frame, parameter and feature contracts that the construction
   needs, not just signatures. Use the API reference and cheat sheet for
   discovery; confirm support in the selected revision.
3. For an unfamiliar operation or an apparent gap, inspect the corresponding
   public implementation and qualification evidence. The generated developer
   context (doc/dev, agent/index.json and manifest.json) is useful only when
   its source revision matches the revision being assessed. Do not silently
   rely on a newer DEV feature or confuse CBPF with historical SCPF.

Record the pin and relevant contracts in the work record. If access to the
required information is blocked, report the gap rather than guess.

## Mandatory five-step workflow

1. **Design as a mechanical engineer.** Identify the real part, functional
   dimensions, datums, local coordinate frame, manufacturing features,
   construction order, repetitions, symmetry and assembly relationships.
   Decide which values are independent parameters and which are derived.
2. **Translate into public Forge operations.** Select the most direct
   documented CBPF primitives, sketches, features, patterns, placement
   and assembly operations. Preserve associative dimensions. Write a clear
   construction sequence using the vocabulary of CAD rather than coordinate
   manipulation or custom Python geometry routines.
3. **Review design intent in the source.** Read the proposed code as a CAD
   designer. Can the reader understand the part, profile, axis, placement,
   feature order, and parameter relationships without reverse-engineering
   tuples, signs, or loops? Simplify using the appropriate public API.
   Add a small ASCII section or orientation diagram where it helps. Label real dimensions or parameters and keep the drawing consistent with code. Use concise English comments and docstrings that explain intent rather than restating operations.
4. **Identify library gaps, not workarounds.** If the intended construction
   cannot be expressed with supported operations, establish the exact
   limitation from the pinned contract and source. Search existing CBPF
   issues, link the real consumer and provide the minimal desired usage,
   geometric intent and acceptance criteria. Separate available syntax
   from proposals. Do not invent a private wrapper or change the library
   pin just to hide a limitation. Preserve the accepted model until the
   required capability and consumer migration are qualified.
5. **Only then qualify geometry and parametric behavior.** Inspect the
   source, IR, parameter exposure and construction history; run the
   existing independent model checks, edited-state and save/reopen checks
   and affected consumer checks. Keep source-quality review and geometric
   qualification results separate. Never relax the existing design
   requirements to make a source refactor pass.

## Modeling rules and review examples

### Profiles, axes and placement

Prefer a primitive when it expresses the feature directly. For a connected
dimension-driven profile, use Path2D with Start, Right, Up, Left, Down,
LineTo, Close and appropriate arc operations where supported. Derive
dimensions from the design, not lists of precomputed absolute points.
Polygon2D remains appropriate for genuine point-defined contours; do not
replace it mechanically or distort a retained reference.

For a full turn around the X axis, use the public principal axis:

```python
with Sketch("Radial section", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
body = profile.revolve(axis=Axis.X)
```

A 360-degree revolution does not require a negative direction merely
because the section extends along negative X. Do not write Vector(-1, 0, 0)
or -Axis.X for that reason. Direction can matter for partial sweeps.
AxisLine is appropriate for a genuinely offset or non-principal axis;
do not remove a necessary origin and thereby change the solid.

Define reusable geometry in its local frame; use the supported placement
and rotation operations instead of transforming each polygon vertex.
Check whether placement preserves the intended direct cut, pattern and
parameter history. If a local-frame revolve is not supported at the
selected revision, track that gap; do not assume transformed sketches
can be revolved simply because they can be extruded.

### Features, repetitions and parameters

Use a documented hole or cut operation that actually expresses the
required section. A standard countersink is not a substitute for a
different compound seat. Use native feature or sketch patterns for
design-driven repetition instead of generating independent coordinates.
A fixed Python loop over distinct physical operations can be legitimate;
do not introduce a general tuple interpreter for a simple forming sequence.

Publish independent design inputs only. Use unit-bearing names such as
length_mm and angle_deg, uppercase fixed constants and symbolic derived
expressions. Use supported cadmath where necessary. Do not resolve
symbolic geometry with num(), float() or int() merely to make Python
arithmetic or control flow work. Native parameter changes do not rerun
Python loops or conditionals; verify the saved model's actual behavior.

Prefer semantic face, edge and profile selectors and the appropriate
public placement methods. Distinguish relative move from absolute at
and face-local placement from owner coordinates. Keep the intended
construction order and native editability.

### Components and assemblies

Use physical product names for components and assemblies. Reusable Python
modules use lowercase snake_case filenames and ordinary imports; owner and
group directory names use lowercase snake_case as well. Component
and assembly classes use PascalCase. Keep stable physical definition names,
parameter names and public variant IDs distinct from source filenames. Male and Female
can be different parts; Free and Installed describe states of a part.
Use a qualified parameter or configuration for state, rather than duplicate
physical component definitions. Reuse shared geometry only for the same
design intent. Keep material and presentation choices outside reusable
geometry wherever the existing model contract allows.

Keep build() readable as a top-level mechanical construction sequence.
Extract cohesive model-local methods for meaningful engineering steps even
when called once, for example build the head, add the insertion stem, cut
the flexible slots and engrave the logo. Reuse is not a prerequisite.
Keep simple CAD calls inline; avoid both excessive detail in build() and
unnecessary fragmentation into trivial helpers.
Keep a sketch profile, its reflections and its extrusion in the owning
construction method. Do not extract a Path2D element list into a separate
function just to call it once. A genuinely reused profile (for example two
loft sections) or a necessary mathematical calculation may justify a
separate function; explain that purpose. The Stepdown Rule is about
engineering operations, not the number of functions.
Do not hide non-idiomatic modeling inside helper functions. Use the
catalog public wildcard import convention and ordinary short model imports.
Do not use repository-relative dotted model imports. Import a shared dimension
module and qualify its constants rather than importing a long list of names.
Keep verification/tooling imports explicit.
No private CBPF API, raw SolidCraft commands, guessed topology IDs or
verification tooling in model authoring sources.

## Review and completion

For each changed or reviewed model, record:
- the mechanical construction intent and the API records/examples read;
- specific source changes or justified retention, with before/after
  examples and any unresolved upstream gap;
- independent geometry, parameter, persistence and consumer evidence
  required by the existing model contract.

A green build does not close an outstanding source-quality finding.
Do not mark a model source-reviewed on verification results alone.
Follow the existing change-first, branch, qualification and merge policy.
