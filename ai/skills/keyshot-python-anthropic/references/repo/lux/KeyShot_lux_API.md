# KeyShot Studio 2026.3 GUI lux API — index

The `help(lux)` capture from the KeyShot Studio 2026.3 GUI runtime, split into three verbatim parts so each part fits in a single file read. Read only the part you need, or search the parts for a symbol.

| Part | Source lines | Contents |
|---|---|---|
| [KeyShot_lux_API.part1_classes.md](KeyShot_lux_API.part1_classes.md) | 1–1169 | capture header, NAME and CLASSES: ColorParameter, Colorway, Env, ImageStyle, MaterialGraph, MaterialMetadata, MultiMaterial, RenderOptions, SceneNode, ShaderEdge, ShaderNode, ShaderParameter, Studio, ThumbnailRenderOptions |
| [KeyShot_lux_API.part2_functions.md](KeyShot_lux_API.part2_functions.md) | 1170–1945 | FUNCTIONS (156 module-level functions) |
| [KeyShot_lux_API.part3_data.md](KeyShot_lux_API.part3_data.md) | 1946–2185 | DATA (235 constants) and FILE |

## Finding a symbol

- Class member: search part 1 for `|  memberName(`.
- Module function: search part 2 for a line starting with four spaces and `functionName(`.
- Constant: search part 3 for `CONSTANT_NAME = `.
- Docstring arguments follow each signature as `name = description` lines; `*` marks a required argument.

## Provenance

- Full capture sha256: `35d85e275ec37da647eb8656ccc1180065dec3c8dc6200a78de6bd52d7f4b0e3` (the same file `references/api/2026.3/symbols.json` was built from).
- The unsplit capture is `lux/KeyShot_lux_API.md` at the repository root.
- To rebuild it, drop the first three lines of each part and join parts 1–3 in order.
