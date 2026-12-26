# KeyShot Python 1.2.1

The canonical folder remains [ai/skills/keyshot-python-anthropic](../ai/skills/keyshot-python-anthropic/) to preserve existing URLs. All distributions use its SKILL.md and shared workflow. The OpenAI, xAI and reviewer directories are retained for compatibility. They are not additional inputs to the builder.

## What changed

- Version 1.2.1 reserves `keyshot-python` for the canonical adapter, adds guidance for stale plugin installations and cleans two invisible characters from the Flat reference. Its updated hash is pinned in the manifest. The API captures and checker index are unchanged.

- The scripting assistant now respects an explicitly requested build, preserves working examples, and distinguishes source evidence from live observations.
- The workflow combines mode-aware checks, owner and argument review, safe scene changes and specific correction guidance. The bundled examples are references, never automatic actions.
- Windows 2026.3 build 15.2.0.140 provides separate GUI and headless captures for lux and luxmath. Earlier beta captures remain outside the distribution. The static symbol index covers the GUI capture only. Verify headless calls against the headless reference separately.
- Material work includes OpenPBR, Planar Light and the shader parameter guide. Check names and types in the target graph.

## Maintaining the package

Edit SKILL.md and its metadata version. Run `python build.py --sync-entry` to update just the entry hash and version, then run `python test_build.py` and `python build.py --verify`. Review changes before committing. Reference changes require a separate update to the pinned files in SOURCE_MANIFEST.json. The build checks the split captures, the GUI checker index, license and resource hashes. It never silently accepts new reference hashes.

The tests extract each archive and run its static checker against nine supported calls and four negative cases. They do not run the sample calls in KeyShot. Confirm GUI, headless and rendered results separately in the target application. Only the listed resources and package metadata are included.
