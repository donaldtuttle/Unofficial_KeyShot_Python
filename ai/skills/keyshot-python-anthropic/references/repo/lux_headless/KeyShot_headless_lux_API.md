# KeyShot Studio 2026.3 Headless lux API — index

The `help(lux)` capture from the KeyShot Studio 2026.3 Headless runtime, split into three verbatim parts so each part fits in a single file read. Read only the part you need, or search the parts for a symbol.

| Part | Source lines | Contents |
|---|---|---|
| [KeyShot_headless_lux_API.part1_classes.md](KeyShot_headless_lux_API.part1_classes.md) | 1–1169 | capture header, NAME and CLASSES: ColorParameter, Colorway, Env, ImageStyle, MaterialGraph, MaterialMetadata, MultiMaterial, RenderOptions, SceneNode, ShaderEdge, ShaderNode, ShaderParameter, Studio, ThumbnailRenderOptions |
| [KeyShot_headless_lux_API.part2_functions.md](KeyShot_headless_lux_API.part2_functions.md) | 1170–1791 | FUNCTIONS (137 module-level functions) |
| [KeyShot_headless_lux_API.part3_data.md](KeyShot_headless_lux_API.part3_data.md) | 1792–2006 | DATA (210 constants) and FILE |

## Finding a symbol

- Class member: search part 1 for `|  memberName(`.
- Module function: search part 2 for a line starting with four spaces and `functionName(`.
- Constant: search part 3 for `CONSTANT_NAME = `.
- Docstring arguments follow each signature as `name = description` lines; `*` marks a required argument.

## Not available headless

These functions are in the GUI capture but absent from this headless capture. `symbols.json` indexes the GUI capture only, so the checker will not flag them in a headless script:

`lux.dumpTree`, `lux.getActiveConfiguration`, `lux.getBrowserDialog`, `lux.getInputDialog`, `lux.getInputDouble`, `lux.getInputFile`, `lux.getInputFolder`, `lux.getInputInt`, `lux.getInputItem`, `lux.getInputText`, `lux.getMessageBox`, `lux.isUndoEnabled`, `lux.renderConfiguration`, `lux.renderFrames`, `lux.renderMultiMaterial`, `lux.renderXR`, `lux.screenshot`, `lux.setSceneUnit`, `lux.setUndoEnabled`.

## Provenance

- Full capture sha256: `1b86be9b373fe51a4fde0cabba1b8b7fdb340d4cf5645e60ca75ee0f78494eeb`.
- The unsplit capture is `lux_headless/KeyShot_headless_lux_API.md` at the repository root.
- To rebuild it, drop the first three lines of each part and join parts 1–3 in order.
