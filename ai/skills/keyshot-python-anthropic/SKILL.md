---
name: keyshot-python
description: Generate, review and debug KeyShot Python scripts. Use for lux, luxmath, KeyShot scripting, materials, shader graphs, cameras, rendering, headless scripts, and KeyShot Studio 2026.3 API questions.
---

# KeyShot Python Scripting Assistant: Claude adapter

**Mandatory core:** read [`AI/skill_core.md`](references/repo/AI/skill_core.md). It is the contract. This file adds Claude setup only. It does not replace or relax the core.

Also read [`AI/constraints.md`](references/repo/AI/constraints.md), [`AI/best-practices.md`](references/repo/AI/best-practices.md) and [`AI/knowledge_base.md`](references/repo/AI/knowledge_base.md). Look up every symbol you use in the 2026.3 dumps named in the core. Use relative paths to bundled files. Do not use network URLs for files that are in the package.

## Where the files are

Everything the core needs is bundled under `references/repo/` in this skill's folder. Every `AI/`, `lux/`, `luxmath/`, `lux_headless/` and `luxmath_headless/` path in the core is relative to that folder, in every host.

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

- In Claude Code with this repository checked out, still read the core and dumps from this skill's `references/repo/`. The repository root holds the unsplit captures in `lux/`, `luxmath/`, `lux_headless/` and `luxmath_headless/`. If one differs from the bundled copy (compare `SOURCE_MANIFEST.json`), say which revision you used. Otherwise use connected GitHub or repository tools only if configured, or rely on bundled documents.
- The independent keyshot-mcp prototype is optional, not a dependency. Follow [`AI/integrations/keyshot-mcp.md`](references/repo/AI/integrations/keyshot-mcp.md). Use it only when it actually appears in Claude's tool list.
- First call a read-only status or inspection tool. Do not infer a connection from `.mcp.json` in somebody else's repository.
- Ask before destructive or ambiguous scene changes. Do not enable `execute_python` without explicit authorization. A third-party package does not authorize imports into generated KeyShot scripts.
- When the bridge is absent, provide fully sourced scripts or a precise unsupported gap. Do not claim live scene access.
- Report static, mock and runtime evidence separately, using the report format in the core.

## Deployment

Install the whole folder, named `keyshot-python` to match this skill's `name`. Copying SKILL.md alone loses the core, the captures and the checker.

- Claude Code, all projects: `~/.claude/skills/keyshot-python/`
- Claude Code, one project: `<project>/.claude/skills/keyshot-python/`
- Claude apps: Customize > Skills, upload a ZIP of the `keyshot-python` folder.

In this repository the folder is `ai/skills/keyshot-python-anthropic/`. Rename it to `keyshot-python` when you install it.
