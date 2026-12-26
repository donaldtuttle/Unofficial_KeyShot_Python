---
name: keyshot-python
description: Generate, review and debug KeyShot Python scripts. Use for lux, luxmath, KeyShot scripting, materials, shader graphs, cameras, rendering, headless scripts, and KeyShot Studio 2026.3 API questions.
license: GPL-3.0-only
metadata:
  version: "1.2.1"
  author: Donald Tuttle
---

# KeyShot Python Scripting Assistant

Use the [shared workflow](references/repo/AI/skill_core.md) across all hosts. Read the [constraints](references/repo/AI/constraints.md) in full before each scripting task, then [best practices](references/repo/AI/best-practices.md), the [topic guide](references/repo/AI/knowledge_base.md) and [keyword index](references/repo/AI/index.md). Read the relevant source passages before implementing. The same workflow applies when reviewing a script.

## Resolve duplicate installations

If two copies are available, identify the active skill folder and check the package version in its `SOURCE_MANIFEST.json`. Keep the checker and API index together in that folder. Run the bundled checker with `--json` and an explicit `--index` as described below. Compare its reported index path, build label (`2026.3`) and SHA-256 with that folder's manifest and release. Report a beta or conflicting index before using it as evidence. Do not disable a user's plugin automatically.

## Choose the evidence

Honor the user's requested build and execution mode. Default to the bundled Windows Studio 2026.3 build 15.2.0.140, Python 3.13.12. Do not downgrade a task because an example was tested on 2026.2. A beta capture cannot establish support in a different build. When connected, check relevant files at one revision of donaldtuttle/Unofficial_KeyShot_Python. Use the local checkout or KPSA_REPO when supplied. Report discrepancies and identify the revision or bundled evidence used.

- GUI: [lux](references/repo/lux/KeyShot_lux_API.md) and [luxmath](references/repo/lux/KeyShot_luxmath_API.md).
- Headless: [lux](references/repo/lux_headless/KeyShot_headless_lux_API.md) and [luxmath](references/repo/luxmath_headless/KeyShot_headless_luxmath_API.md).
- Verify module, receiver, argument names, types, units, ranges, return values and side effects. Treat ellipsis signatures as incomplete. Use the mode-specific declaration over a guide, example or model recollection. If evidence is insufficient, identify the gap and offer a documented alternative or a focused read-only probe.

## Scene operations and reviews

- Use lux.isHeadless() before any GUI path. Use lux.getInputDialog only for verified GUI input formats. Handle cancellation and empty results. Supply explicit configuration and authorized paths in headless mode. No hidden writes, external dependencies, background workers, network access or extra scene saves.
- Check the intended camera, environment, Studio, Model Set and Image Style separately. getModelSets returns active sets only. Distinguish names from instances when using getStudios. Verify active state and requested changes independently.
- Distinguish scene-node material assignment, material graphs, Multi-Materials and Colorways. Use getSceneMaterials and getMaterialGraph for graph inspection. Re-query node IDs after copying or linking. Check actual parameter names and types, including OpenPBR and Planar Light, against the target graph before edits. Verify color ranges and existing sub-color membership.
- Build transforms from identity. Check local versus world space, pivot and order. Only use absolute transforms on verified object nodes.
- In reviews, identify each issue by location, severity, API evidence and proposed fix. Preserve working behavior. Deliver a complete corrected script when supportable, with explicit settings, imports, checks, invocation and short debugging guidance. No placeholders or invented APIs. Report static, mock, GUI, headless and visual evidence separately.

## Where the files are

The core workflow and API captures are bundled under `references/repo/` in this skill's folder. Every `AI/`, `lux/`, `luxmath/`, `lux_headless/` and `luxmath_headless/` path in the core is relative to that folder, in every host.

The two `lux` dumps are larger than one file read, so each is split into three verbatim parts:

- `lux/KeyShot_lux_API.md` and `lux_headless/KeyShot_headless_lux_API.md` are indexes. Each says which part holds the classes, the functions and the constants.
- Search the parts for each symbol, or read only the part you need. Do not try to read a full capture in one read.
- The `luxmath` dumps are single files.

Other files can also exceed one read: the example scripts `KeyShot_Inspector_1_2.py` and `openpbr_material_converter.py`. Search them or read them by line range. Never read `references/api/2026.3/symbols.json`; it is the checker's index.

## Run the checker

When code execution is available and the checker is present, run it before delivering a script. Do not check symbols by eye if the checker can run.

Use the skill's base directory, the absolute path the host shows when it loads this skill. The working directory is usually your project or `/home/claude`, not the skill folder, so a relative `scripts/...` path fails.

```
python3 "<skill folder>/scripts/verify_symbols.py" script.py
```

- Interpreter: `python3` on macOS and Linux; `py -3` or `python` on Windows.
- The checker finds its bundled `references/api/2026.3/symbols.json` by itself. Pass `--index "<skill folder>/references/api/2026.3/symbols.json"` to make that explicit.
- Exit codes: `0` nothing that fails, `1` ERROR, `2` PROBE (or WARN/POLICY under `--strict`), `3` the checker could not read the script or the index. A non-zero exit is a result, not a crash, though the host may show it as a failed command.
- Python's own `can't open file` message also exits `2`. That means the path to the checker is wrong, not a PROBE.
- `symbols.json` indexes the Scripting Console (GUI) dumps only. For a headless script, also confirm each `lux` symbol in the headless dump. The headless index lists the GUI functions headless lacks.

If the checker or index is missing, look for `verify_symbols.py` and `symbols.json` by filename. If either is missing, say the checker was not run and use the manual checklist in the core. Do not claim a checker result you did not produce.

Handle ERROR, PROBE, WARN and POLICY as the core defines. Allow comments are in the core. Do not restate them here.

## Host-specific behavior

- With this repository checked out, still read the core and dumps from this skill's `references/repo/`. The repository root holds the unsplit captures in `lux/`, `luxmath/`, `lux_headless/` and `luxmath_headless/`. If one differs from the bundled copy (compare `SOURCE_MANIFEST.json`), say which revision you used. Otherwise use connected GitHub or repository tools only if configured, or rely on bundled documents.
- The independent keyshot-mcp prototype is optional, not a dependency. Follow [`AI/integrations/keyshot-mcp.md`](references/repo/AI/integrations/keyshot-mcp.md). Use it only when it actually appears in the host's tool list.
- First call a read-only status or inspection tool. Do not infer a connection from `.mcp.json` in somebody else's repository.
- Ask before destructive or ambiguous scene changes. Do not enable `execute_python` without explicit authorization. A third-party package does not authorize imports into generated KeyShot scripts.
- When the bridge is absent, provide fully sourced scripts or a precise unsupported gap. Do not claim live scene access.
- Report static, mock and runtime evidence separately, using the report format in the core.
