# AUTHOR LUX DT Claude
# VERSION: v0.6.3
# DESCRIPTION: Converts supported KeyShot materials to OpenPBR (lux_openpbr) using dictionary-based parameter lookups.
# NOTE: This converter does not support KeyShot-specific materials that have no direct OpenPBR equivalent, such as Anodized Metals and Ground Material.
# Anodized Metal appearances may not be preserved even if a generic Metal conversion is attempted.
"""
KeyShot 2026.1 — OpenPBR Material Converter v0.6.3

===========================================================================
v0.6.3 — REMAP CEILING COMES FROM THE PARAMETER'S OWN LITERAL
===========================================================================

FIX 13 — the inserted remap node's output range was HARDCODED.
  v0.6.1 wired every edge-driven emission_luminance through a remap of
  [0, 1] -> [0, 666.667]. That is only correct if the parameter's literal
  value happens to be 1.0.

  An animation curve (and a texture) outputs a NORMALISED 0..1 signal. The
  parameter's own concrete value is the PEAK that signal drives it to. So
  the correct output ceiling is the CONVERTED LITERAL, not a fixed factor:

      output_to = convert(literal)

  Measured: an emissive whose 'intensity' literal is 15.0 needs
  output_to = 15.0 x 666.667 = 10000.0, not 666.667. The old value ran the
  animation at 1/15th of its intended peak.

  Phase 1 now reads the literal value of an edge-driven parameter IN
  ADDITION to queueing its edge. Previously it did one or the other —
  an edge short-circuited the literal read entirely — which is why the
  ceiling had nowhere to come from.

  Remap ranges are now produced by _compute_edge_remap(), so each parameter
  can derive its own range from its literal rather than sharing one table.

  NOTE: emission_luminance's ceiling is clamped to 10000 by the same
  conversion that handles literals, so a source intensity at or above 15
  saturates. All four LEDs in the reference scene sit at exactly 15.0 —
  i.e. right at the ceiling. Distinct source intensities above 15 will
  converge to the same converted peak.

  thin_film_thickness and thin_film_ior keep fixed ranges. Their conversions
  are domain remaps (nm -> 0..1) and offsets rather than 0-to-peak scalings,
  and no edge-driven example has been tested. Flagged, not assumed.

===========================================================================
Inherited from v0.6.2 — ANISOTROPIC AS CONDUCTOR + edge type-mismatch fallback
===========================================================================

CAL 6 — ANISOTROPIC CONVERTS AS A CONDUCTOR, NOT A DIELECTRIC.
  A KeyShot Anisotropic with a black diffuse and a grey specular is behaving
  as a metal: 'specular' is the normal-incidence reflectance. In OpenPBR a
  conductor's base_color IS that reflectance, so:

      specular  -> base_color
                   base_metalness                = 1.0
                   specular_color                = 0.75 grey
                   specular_roughness            = 0.25
                   specular_roughness_anisotropy = 0.5
                   specular_ior                  = 1.5

  Established by hand-matching a ground plane against its Anisotropic
  original. This SUPERSEDES the earlier attempt that routed 'diffuse' to
  base_color and 'specular' to specular_color — under OpenPBR, specular_color
  is a TINT on top of Fresnel F0 (0.04 at IOR 1.5), so a KeyShot specular of
  0.0289 became an effective F0 of ~0.0012 and reflections nearly vanished.

  base_diffuse_roughness is deliberately NOT set. At base_metalness 1.0 there
  is no diffuse lobe for it to affect.

CAL 6b — roughness_x / roughness_y ARE NO LONGER READ.
  specular_roughness and specular_roughness_anisotropy are now FIXED values.
  A derived conversion was tried and rejected:

      a = 1 - min/max ;  r = ((max^2 + min^2)/2)^0.25

  It round-trips exactly against the OpenPBR anisotropic GGX formulas and
  gave r=0.379 / a=0.850 for a 6.68:1 source. It was rejected for two
  reasons, both empirical:
    1. The hand-matched result was r~0.25, so the assumption that legacy
       roughness is linear in GGX alpha (which HOLDS for Paint, CAL 1) does
       not appear to carry over to Anisotropic.
    2. At a=0.85 the stretched GGX lobe is visibly noisier. KeyShot's
       Anisotropic has glossy_samples (24 on the test material) to fight
       this; OpenPBR has no equivalent. a=0.5 renders clean.
  The derivation is kept in this comment in case a future measurement
  justifies revisiting it.

  CAVEAT: these are fixed values calibrated on ONE material. They are a
  sane starting point, not a per-material match. An Anisotropic with a
  COLORED diffuse and a specular tint is a dielectric, not a conductor, and
  this mapping will be wrong for it — the shader cannot distinguish the two
  cases from its numbers alone. Expect to hand-adjust.

FIX 12 — EDGE TYPE-MISMATCH FALLBACK (opacity).
  COMMON_EDGE_MAP has always mapped 'opacitymap' -> 'geometry_opacity', but
  the types differ: opacitymap is PARAMETER_TYPE_COLORALPHA (14) and
  geometry_opacity is PARAMETER_TYPE_FLOAT (4). A scalar auto-promotes to a
  color input (verified), but a color does not necessarily auto-demote to a
  float, so newEdge could fail and the opacity connection would be lost with
  only a [FAIL] line in the log.
  Phase 6 now retries any failed edge through a convert_rgba_to_float node
  with an identity remap, which converts colour to scalar. Applies to every
  parameter, not just opacity.
  NOTE: 'opacitymap_mode' (cutout vs blend) has no OpenPBR equivalent and is
  still dropped.

===========================================================================
Inherited from v0.6.1 — EDGE-DRIVEN VALUES NOW GET CONVERTED
===========================================================================

FIX 10 (SILENT WRONG VALUES): value conversions only ever ran on LITERALS.
  Phase 1 branched: if a parameter had an input edge it was queued for
  reconnection and NOTHING ELSE; only the else-branch (literal value) reached
  _apply_value_conversions(). So every texture- or animation-driven parameter
  was rewired faithfully and left in KeyShot units.

  Worst case, and the one that surfaced it: an animated emissive. A Curve Fade
  drives 'intensity' with keyframes around 0-9. The converter rewired that
  curve to emission_luminance unchanged, so the LED was driven at 0-9 cd/m2
  instead of ~6000. About 666x too dim — invisible against a studio HDRI,
  doubly so behind glass. The Phase 5b rescue did not help either, because it
  wrote its default BEFORE Phase 6 attached the edge that overwrote it.

  Also affected, less visibly: any texture-driven roughness, thin film
  thickness, or thin film IOR.

  FIX: Phase 6 now routes an edge through an inline remap node when the
  pending conversion is linear:

      source --> convert_rgba_to_float --> openpbr.<param>
                 input_from  / input_to
                 output_from / output_to

  convert_rgba_to_float is a RANGE REMAPPER, not just a channel picker, which
  makes it an exact scalar multiply. Verified in-scene on an animated LED:
  a scalar output auto-promotes to its COLORALPHA 'input', the float output
  drives a float parameter, and the animation still runs through it.

  Conversions that are NOT linear cannot be expressed this way. Roughness is
  sqrt (CAL 1), so an edge-driven roughness is connected raw and a loud
  [MANUAL] warning is printed naming the material and parameter. Better a
  warning than a silently wrong value.

FIX 11: Phase 5b no longer writes the emissive luminance rescue when an edge
  is inbound on emission_luminance. It was dead code in the animated case —
  Phase 6 overwrote it milliseconds later. Now it detects the edge, skips the
  write, and says so.

UNRESOLVED — read before trusting animated output:
  * convert_rgba_to_float's 'mode' parameter (channel select) is left at its
    creation default. setValue accepted every integer 0-11 without validating,
    so the API gives no way to identify the correct mode programmatically.
    SCALER_MODE below is exposed for a manual override once the dropdown
    labels are known.
  * Whether the remap CLAMPS outside input_from/input_to is untested. If an
    animation curve peaks above 1.0 and the node clamps, the top of the
    animation will flat-top. Check one animated emissive over its full
    duration before batch-converting.

===========================================================================
Inherited from v0.6.0 — MEASURED CALIBRATION
===========================================================================

CAL 1 — ROUGHNESS IS NOW sqrt(), NOT x4.
  The old x4 factor was a single-point linear fit and it SATURATED: any
  KeyShot roughness >= 0.25 converted to 1.0 (fully rough), so the entire
  upper half of the slider collapsed to one value.
  OpenPBR defines alpha = r^2. If KeyShot's legacy roughness is linear in
  GGX alpha, matching alpha gives r_openpbr = sqrt(r_keyshot).
  Measured against KeyShot Paint on matched geometry/lighting, GI disabled:

      r_keyshot    matched r_openpbr    sqrt(r_keyshot)
      0.05         0.224                0.2236
      0.075        0.300                0.2739   (old x4 calibration point)
      0.20         0.500                0.4472

  sqrt fits all three within ~0.05, fits the ORIGINAL x4 calibration point,
  and is monotonic across the full range. The two eyeball-tuned values sit
  slightly above sqrt; the gap widens with roughness, which may be a real
  deviation or may just be that broad highlights are harder to judge.
  Per-shader overrides live in ROUGHNESS_EXPONENT_BY_TYPE if a future
  measurement shows a given shader needs its own exponent.

CAL 2 — PAINT ROUTES TO THE COAT, NOT THE BASE.
  lux_paint has exactly three meaningful parameters: color, ior, roughness
  (confirmed by node dump). There are no separate coat controls because in
  KeyShot Paint the ior and roughness ARE the coat. The old map sent
  roughness to specular_roughness and dropped ior entirely, producing a rough
  diffuse base under a mirror-smooth coat at the wrong IOR — backwards.

      color     -> base_color
      roughness -> coat_roughness      (was specular_roughness)
      ior       -> coat_ior            (was dropped; specular_ior kept 1.5)
                   coat_weight     = 1.0
                   specular_weight = 0.0
                   coat_darkening  = 0.3

CAL 3 — specular_weight MUST BE 0 FOR PAINT.
  Legacy Paint has no base specular lobe. Leaving specular_weight at 1.0 (or
  even 0.1) produces a faint but SHARP secondary reflection that KeyShot Paint
  never shows — base specular_roughness sits at its 0.3 default with nothing
  driving it, so you get a tight glint inside the coat's softer highlight.

CAL 4 — coat_darkening 0.3 IS A COMPENSATION CONSTANT, NOT A CONVERSION.
  Legacy Paint models no multi-bounce coat darkening at all; OpenPBR does.
  0.3 cancels it for this material. Two caveats:
    - Tuned with GI DISABLED. With GI on, bounced light refills the base and
      the matching value rose to ~0.45-0.5. 0.3 is the GI-off number.
    - Darkening depends on base albedo: delta = (1 - K)/(1 - E_b*K), so a
      darker base darkens MORE. 0.3 was measured on a light beige and will
      not be exact for a dark paint.
  Treat as a reasonable default, not a universal match.

CAL 5 — CONFIRMED API NAMES (node dump, KeyShot 2026.1):
      transmission_disp_scale         (NOT transmission_dispersion_scale)
      transmission_disp_abbe_number   (NOT ..._dispersion_abbe_number)
  The candidate-list fallback is kept but these are now first in line.
  Also confirmed absent from lux_openpbr: any AO parameter, emission_weight.
  Oddity: geometry_tangent and geometry_coat_tangent report Type 0, which is
  not in the documented PARAMETER_TYPE_* set. Anisotropy direction may not be
  settable through the normal path — untested.

===========================================================================
Inherited from v0.5.9
Converts supported KeyShot materials to OpenPBR (lux_openpbr)
using dictionary-based parameter lookups.

Preserves texture and utility node connections (edges) by:
 1. Cataloging all input edges on the source shader
 2. Mapping old parameter names to OpenPBR parameter names
 3. Reconnecting source nodes to the new OpenPBR node

===========================================================================
v0.5.9 — BUG FIXES ONLY. No new shader types, no new features.
===========================================================================

FIX 1 (DATA LOSS): animation node type strings were wrong.
  _ANIMATION_NODE_TYPES used 'lux_color_fade' / 'lux_curve_fade'. The real
  constants are lux.SHADER_TYPE_COLOR_FADE = 'animation_color' and
  lux.SHADER_TYPE_CURVE_FADE = 'animation_curve' (KeyShot 2026.1 lux docs).
  The primary type check therefore NEVER matched, and the only thing standing
  between a Color Fade / Curve Fade node and the orphan sweep was the
  signature fallback. Now uses the lux constants directly, so it cannot drift
  again if the strings change.

FIX 2 (SILENT MAPPING LOSS): _build_param_map collided on the source name.
  param_map was keyed old_param -> ONE (new_param, strip) tuple. When two
  mappings shared a source parameter, the later dict write silently destroyed
  the earlier one:
    - Velvet: 'roughness' is documented to drive BOTH base_diffuse_roughness
      and fuzz_roughness. Only one ever landed.
    - Metallic Paint: 'metal_roughness' hit ROUGHNESS_MAP (-> specular_roughness)
      AND EXTRA_MAP floats (-> base_diffuse_roughness). specular_roughness got
      NOTHING, so converted metallic paint had default 0.3 specular roughness
      regardless of the source. (This was previously mis-filed as an intentional
      routing choice. It was not. It was a dict collision.)
  param_map is now old_param -> LIST of (new_param, strip), with explicit
  override semantics preserved for the documented cases:
    - EXTRA_MAP 'colors' entries OVERRIDE a base_color mapping from the same
      source param (Gem / Liquid / Plastic Cloudy / MLO / Emissive rely on this)
    - EXTRA_MAP 'floats' entries ADD alongside (Velvet / Metallic Paint)
  VERIFY: Metallic Paint now also receives specular_roughness from
  metal_roughness. This is the documented intent but changes the render vs
  v0.5.8.2 — eyeball one before batch-converting a library.

FIX 3 (STALE REFERENCES): Phase 1 cataloged edge sources as NODE OBJECTS, then
  used them in Phase 6 after removeNode() had already mutated the graph. This
  contradicts the script's own plan-by-ID discipline used everywhere else.
  Edge sources are now stored as IDs and re-fetched with getNodeFromID() at
  reconnect time.

FIX 4 (DUPLICATE TARGET EDGES): COMMON_EDGE_MAP maps BOTH 'bumpmap' and
  'displacement' to geometry_normal. A shader carrying both produced two
  newEdge calls at the same target socket — the second either failed or
  silently replaced the first. Phase 6 now dedupes by target parameter,
  first-wins ('bumpmap' precedes 'displacement').

FIX 5 (DISPERSION NEVER FIRED): Dielectric, Gem and MLO all set the Abbe
  number but never touched the dispersion scale, which defaults to 0. Per the
  OpenPBR spec the effective Abbe number is
      V_d = abbe_number / dispersion_scale
  so scale 0 means infinite Abbe = NO dispersion. Every converted gem carried
  a correct Abbe value and rendered without fire. Phase 5d now sets the
  dispersion scale whenever an Abbe number was applied.

FIX 6 (LABEL DETECTION): labels were found by excluding only 'surface' and
  'geometry'. Any other non-label root socket would have been misread as a
  label. The root's parameters are now walked and every socket that is NOT of
  type lux.PARAMETER_TYPE_SHADERLABEL is excluded, with the old hardcoded
  exclusion kept as a fallback.

FIX 7 (UNVERIFIED PARAM NAMES): lux_openpbr abbreviates some spec names
  ('transmission_dispersion_abbe_number' -> 'transmission_disp_abbe_number').
  Names that have not been confirmed against a live node dump now go through
  _set_param_any(), which tries a candidate list and reports which one landed.

FIX 8: indentation normalized to 4 spaces. The file previously mixed 3- and
  7-space blocks — valid Python, but one careless edit away from breaking.

FIX 9: removed the unused convert_mlo argument from _convert_one(); the MLO
  skip is decided in convert_material() before the call.

NOTE — still unresolved, deliberately unchanged:
  _convert_thinfilm_thickness_ks_to_openpbr maps nm to 0..1 as (nm-380)/400,
  i.e. slider 0 = 380 nm. The OpenPBR spec says thin_film_thickness is in
  MICROMETERS, so slider 0 should be zero thickness. Both cannot be right.
  This is a design question, not a bug, so it is left as-is. Resolve it by
  setting thickness to 0 in the UI and observing whether the film vanishes.

===========================================================================
Prior history (abridged)
===========================================================================
v0.5.8.2 — individual-material selection resolved by RETURNED VALUE, not by
  re-indexing scene_materials with the dialog's remembered index.
v0.5.8.1 — label attachment ordering: connect-then-clean.
v0.5.8   — multi-material + label walking via getMaterialNodes().
v0.5.7   — Multi-Layer Optics support; Gem/Liquid color -> transmission_color.
v0.5.6   — Plastic Cloudy converts as transmissive.
v0.5.5   — emissive factor 666.667 clamped to 10000; removed 'emission_weight'
           (no such lux_openpbr parameter); _find_source_shader walks 'surface'.
v0.5.0   — mode dialog, roughness x4, emissive intensity, thin film, orphan sweep.

Graph structure: __root <- 'surface' <- shader node <- edges <- texture/utility nodes
                        <- 'labels'  <- label shader(s), PARALLEL edges
"""

import json

import lux

# ===========================================================================
# Constants
# ===========================================================================

OPENPBR_TYPE = 'lux_openpbr'
VERSION = "0.6.3"

# FIX 12: identity remap used to bridge a COLORALPHA source into a FLOAT
# target when newEdge refuses the direct connection (e.g. opacitymap ->
# geometry_opacity). Passes the value through unchanged; the node's job here
# is the type conversion, not scaling.
EDGE_TYPE_FALLBACK_REMAP = (0.0, 1.0, 0.0, 1.0)

# FIX 10: inline remap node used to scale edge-driven values.
# convert_rgba_to_float is a RANGE REMAPPER — it maps
# [input_from, input_to] onto [output_from, output_to] — which makes it an
# exact affine transform on a scalar. Verified in-scene: a scalar source
# auto-promotes to its COLORALPHA 'input' and its float output drives a float
# parameter, with animation passing through intact.
SCALER_TYPE = 'convert_rgba_to_float'

# Channel-select mode. Left at the node's creation default (None = do not
# touch). setValue accepted every integer 0-11 without validating, so the
# correct mode cannot be determined through the API. Set to an integer here
# only once the dropdown labels are known — for a scalar promoted to color,
# a red or luminance mode is right and an alpha mode would read a constant 1.0.
SCALER_MODE = None

# FIX 13: parameters whose edge needs an inline remap. The RANGE is no
# longer stored here — it is derived per material by _compute_edge_remap(),
# because the correct output ceiling depends on the parameter's own literal
# value (an animation curve / texture is a normalised 0..1 signal, and the
# literal is the peak it drives to).
EDGE_REMAP_PARAMS = {
    'emission_luminance',
    'thin_film_thickness',
    'thin_film_ior',
}

# Pending conversions that are NOT affine and therefore cannot be remapped
# inline. Roughness is sqrt (CAL 1). These edges are connected RAW and a
# [MANUAL] warning is printed.
EDGE_UNCONVERTIBLE_PARAMS = {
    'specular_roughness',
    'coat_roughness',
    'base_diffuse_roughness',
    'fuzz_roughness',
}

# Multi-Layer Optics has NO lux.SHADER_TYPE_* constant, so it is referenced by
# the raw type string returned by getType()['name'].
# NOTE: as of KeyShot 2026.1 there is no lux.SHADER_TYPE_OPENPBR constant
# either — OPENPBR_TYPE above is a raw string for the same reason.
MLO_TYPE = 'lux_multilayer_thinfilm'

# When an emissive material's intensity reads as 0 (or cannot be read), or the
# luminance set fails, the multiplier path yields a dark material.
# emission_luminance is forced to this default (cd/m2) instead. Tune to match
# your intended LED / screen brightness.
EMISSIVE_DEFAULT_LUMINANCE = 1000.0

# lux_openpbr clamps emission_luminance to [0, 10000] cd/m2. Out-of-range
# setValue THROWS and the parameter silently reverts to its default, producing
# a black emissive rather than a clamped bright one.
EMISSIVE_LUMINANCE_MAX = 10000.0

# FIX 5: dispersion scale must be non-zero for an Abbe number to have any
# effect (V_d = abbe / scale; scale 0 => infinite Abbe => no dispersion).
DISPERSION_DEFAULT_SCALE = 1.0

# CAL 5: both names CONFIRMED by node dump on KeyShot 2026.1. The spec's
# canonical forms are kept as fallbacks in case a future build renames them,
# but the confirmed abbreviations are tried first.
DISPERSION_SCALE_NAMES = (
    'transmission_disp_scale',              # CONFIRMED
    'transmission_dispersion_scale',        # spec canonical (does not exist in 2026.1)
)
DISPERSION_ABBE_NAMES = (
    'transmission_disp_abbe_number',        # CONFIRMED
    'transmission_dispersion_abbe_number',  # spec canonical (does not exist in 2026.1)
)

# Parameter names that carry roughness values and need KS->OpenPBR conversion
ROUGHNESS_PARAMS = {
    'specular_roughness',
    'coat_roughness',
    'base_diffuse_roughness',
    'fuzz_roughness',
}

# CAL 1: r_openpbr = r_keyshot ** exponent.
# 0.5 (sqrt) is the physically motivated default — OpenPBR defines alpha = r^2,
# so matching GGX alpha against a legacy roughness that is linear in alpha
# gives sqrt. Measured on Paint; assumed to hold elsewhere until a render says
# otherwise. Add per-shader entries below as measurements come in.
ROUGHNESS_EXPONENT_DEFAULT = 0.5
ROUGHNESS_EXPONENT_BY_TYPE = {
    # lux.SHADER_TYPE_PAINT: 0.5,   # measured: 0.05->0.224, 0.2->0.500
    # Add overrides here ONLY with a matched render behind them.
}

# ===========================================================================
# Mapping Dictionaries
# ===========================================================================

# COLOR_MAP: shader_type -> (source_param_name, strip_alpha)
# v0.5.0: lux_window_glass removed — no base_color mapping for thin glass.

COLOR_MAP = {
    lux.SHADER_TYPE_DIFFUSE:              ('diffuse',      True),
    lux.SHADER_TYPE_ADVANCED:             ('diffuse',      True),
    lux.SHADER_TYPE_PLASTIC:              ('diffuse',      True),
    lux.SHADER_TYPE_PLASTIC_TRANSPARENT:  ('diffuse',      True),
    lux.SHADER_TYPE_PLASTIC_CLOUDY:       ('transmission', False),
    lux.SHADER_TYPE_METAL:                ('color',        True),
    lux.SHADER_TYPE_PAINT:                ('color',        True),
    lux.SHADER_TYPE_METALLIC_PAINT:       ('base',         True),
    # CAL 6: Anisotropic converts as a CONDUCTOR. 'specular' is the
    # normal-incidence reflectance, which in OpenPBR is base_color.
    # 'diffuse' is deliberately unused — at base_metalness 1.0 there is no
    # diffuse lobe. specular is PARAMETER_TYPE_COLOR (3 floats), so no alpha
    # to strip.
    lux.SHADER_TYPE_ANISOTROPIC:          ('specular',     False),
    lux.SHADER_TYPE_TRANSLUCENT:          ('diffuse',      False),
    lux.SHADER_TYPE_TRANSLUCENT_MEDIUM:   ('diffuse',      True),
    lux.SHADER_TYPE_EMISSIVE:             ('color',        True),
    lux.SHADER_TYPE_THIN_FILM:            ('color_filter', False),
    lux.SHADER_TYPE_DIELECTRIC:           ('transmission', False),
    lux.SHADER_TYPE_GLASS_SOLID:          ('color',        False),
    lux.SHADER_TYPE_VELVET:               ('diffuse',      False),
    lux.SHADER_TYPE_FLAT:                 ('color',        True),
    lux.SHADER_TYPE_GEM:                  ('color',        False),
    lux.SHADER_TYPE_LIQUID:               ('color',        False),
    lux.SHADER_TYPE_GENERIC:              ('base_color',   True),
    # v0.5.7: Multi-Layer Optics. base_color here is overridden by the EXTRA_MAP
    # 'colors' entry (-> transmission_color); this line's job is to put MLO into
    # SUPPORTED_TYPES so the surface walk recognizes it.
    MLO_TYPE:                             ('color',        False),
}

# SPECULAR_MAP: shader_type -> source_param_name
SPECULAR_MAP = {
    lux.SHADER_TYPE_ADVANCED:            'specular',
    lux.SHADER_TYPE_PLASTIC:             'specular',
    lux.SHADER_TYPE_PLASTIC_TRANSPARENT: 'specular',
    lux.SHADER_TYPE_METALLIC_PAINT:      'metal',
    # CAL 6: ANISOTROPIC removed. Its 'specular' now drives base_color as a
    # conductor reflectance; specular_color is a fixed tint in EXTRA_MAP.
    lux.SHADER_TYPE_TRANSLUCENT:         'specular_color',
    lux.SHADER_TYPE_TRANSLUCENT_MEDIUM:  'specular',
}

# ROUGHNESS_MAP: shader_type -> source_param_name
ROUGHNESS_MAP = {
    lux.SHADER_TYPE_ADVANCED:            'roughness',
    lux.SHADER_TYPE_PLASTIC:             'roughness',
    lux.SHADER_TYPE_PLASTIC_TRANSPARENT: 'roughness',
    lux.SHADER_TYPE_PLASTIC_CLOUDY:      'roughness',
    lux.SHADER_TYPE_METAL:               'roughness',
    # CAL 2: PAINT deliberately absent. lux_paint's roughness drives the COAT,
    # not a base specular lobe — see EXTRA_MAP[SHADER_TYPE_PAINT].
    lux.SHADER_TYPE_METALLIC_PAINT:      'metal_roughness',
    # CAL 6b: ANISOTROPIC removed. roughness_x / roughness_y are no longer
    # read at all — specular_roughness and its anisotropy are fixed values.
    lux.SHADER_TYPE_TRANSLUCENT:         'roughness',
    lux.SHADER_TYPE_TRANSLUCENT_MEDIUM:  'roughness',
    lux.SHADER_TYPE_DIELECTRIC:          'roughness',
    lux.SHADER_TYPE_GLASS_SOLID:         'roughness',
    lux.SHADER_TYPE_GEM:                 'roughness',
    lux.SHADER_TYPE_GENERIC:             'roughness',
}

# EXTRA_MAP: shader_type -> { 'fixed': {}, 'colors': {}, 'floats': {} }
#
# 'colors' entries OVERRIDE a base_color mapping that shares the same source
# parameter (see _build_param_map). 'floats' entries ADD alongside whatever
# COLOR/SPECULAR/ROUGHNESS_MAP already produced for that source parameter.

EXTRA_MAP = {
    lux.SHADER_TYPE_DIFFUSE: {
        'fixed':  {'specular_weight': 0.0},
        'floats': {'base_diffuse_roughness': 'roughness'},
    },
    lux.SHADER_TYPE_PLASTIC_TRANSPARENT: {
        'fixed':  {'transmission_weight': 1.0},
        'colors': {'transmission_color': 'specular_transmission'},
    },
    # v0.5.6: Plastic Cloudy was missing its transmission setup entirely —
    # 'transmission' fell through to base_color and the result was opaque.
    # Mirrors the Solid Glass pattern. 'transparency distance' genuinely
    # contains a space.
    # NOTE: cloudiness is intentionally NOT mapped — the request was to match
    # the clear materials, which don't scatter. To preserve the cloudy look,
    # add to 'colors': 'transmission_scatter': 'cloudiness color', and to
    # 'floats': 'transmission_scatter_ani': 'scattering directionality'.
    # (Neither target name has been confirmed against a node dump.)
    lux.SHADER_TYPE_PLASTIC_CLOUDY: {
        'fixed':  {'transmission_weight': 1.0, 'geometry_thin_walled': False},
        'colors': {'transmission_color': 'transmission'},
        'floats': {
            'specular_ior':       'ior',
            'transmission_depth': 'transparency distance',
        },
    },
    lux.SHADER_TYPE_METAL: {
        'fixed': {'base_metalness': 1.0},
    },
    # CAL 2/3/4. lux_paint = diffuse base + glossy coat. Its ior and roughness
    # ARE the coat; there is no base specular lobe (specular_weight 0 — any
    # nonzero value produces a sharp secondary glint Paint never shows).
    # coat_darkening 0.3 compensates for multi-bounce darkening legacy Paint
    # does not model. Measured GI-OFF on a light beige; see CAL 4 for why it
    # is a default rather than an exact match.
    lux.SHADER_TYPE_PAINT: {
        'fixed': {
            'coat_weight':     1.0,
            'coat_darkening':  0.3,
            'specular_weight': 0.0,
        },
        'floats': {
            'coat_roughness': 'roughness',
            'coat_ior':       'ior',
        },
    },
    # FIX 2 consequence: 'metal_roughness' now feeds BOTH specular_roughness
    # (via ROUGHNESS_MAP) and base_diffuse_roughness (here). Previously the
    # dict collision meant specular_roughness received nothing at all.
    lux.SHADER_TYPE_METALLIC_PAINT: {
        'fixed':  {'base_metalness': 1.0, 'coat_weight': 1.0, 'coat_darkening': 0.0},
        'colors': {'coat_color': 'clearcoat'},
        'floats': {
            'base_diffuse_roughness': 'metal_roughness',
            'coat_roughness':         'roughness',
            'coat_ior':               'ior',
        },
    },
    # CAL 6 / 6b. Conductor treatment with fixed specular response.
    # roughness_x / roughness_y are intentionally ignored; see header.
    # base_diffuse_roughness is intentionally unset — inert at metalness 1.0.
    lux.SHADER_TYPE_ANISOTROPIC: {
        'fixed': {
            'base_metalness':                1.0,
            'specular_color':                (0.75, 0.75, 0.75),
            'specular_roughness':            0.25,
            'specular_roughness_anisotropy': 0.5,
            'specular_ior':                  1.5,
        },
    },
    lux.SHADER_TYPE_TRANSLUCENT: {
        'colors': {'subsurface_color': 'transmission'},
        'floats': {'subsurface_weight': 'translucency'},
    },
    lux.SHADER_TYPE_TRANSLUCENT_MEDIUM: {
        'colors': {'subsurface_color': 'transmission'},
        'floats': {'subsurface_weight': 'translucency'},
    },
    # Emission only — base/specular weights zeroed so emission is the sole
    # contribution. v0.5.5: 'emission_weight' removed (no such lux_openpbr
    # parameter; confirmed by node dump).
    lux.SHADER_TYPE_EMISSIVE: {
        'fixed':  {'base_weight': 0.0, 'specular_weight': 0.0},
        'colors': {'emission_color': 'color'},
        'floats': {'emission_luminance': 'intensity'},
    },
    lux.SHADER_TYPE_THIN_FILM: {
        'fixed':  {'thin_film_weight': 1.0, 'transmission_weight': 1.0},
        'floats': {'thin_film_ior': 'ior', 'thin_film_thickness': 'thickness'},
    },
    # FIX 5: abbe alone does nothing; Phase 5d supplies the dispersion scale.
    lux.SHADER_TYPE_DIELECTRIC: {
        'fixed':  {'transmission_weight': 1.0, 'geometry_thin_walled': False},
        'colors': {'transmission_color': 'transmission'},
        'floats': {
            'specular_ior':                  'ior',
            'transmission_depth':            'thickness',
            'transmission_disp_abbe_number': 'abbe_number',
        },
    },
    lux.SHADER_TYPE_GLASS_SOLID: {
        'fixed':  {'transmission_weight': 1.0, 'geometry_thin_walled': False},
        'colors': {'transmission_color': 'color'},
        'floats': {
            'specular_ior':       'ior',
            'transmission_depth': 'transparency',
        },
    },
    lux.SHADER_TYPE_GLASS: {
        'fixed':  {'transmission_weight': 1.0, 'geometry_thin_walled': True},
        'colors': {'transmission_color': 'transmission'},
        'floats': {
            'specular_ior': 'ior',
        },
    },
    # FIX 2 consequence: 'roughness' now correctly feeds BOTH
    # base_diffuse_roughness and fuzz_roughness, as documented. Previously
    # only one survived the dict collision.
    lux.SHADER_TYPE_VELVET: {
        'fixed':  {'base_weight': 1.0, 'specular_weight': 0.0, 'fuzz_weight': 1.0},
        'colors': {'fuzz_color': 'sheen'},
        'floats': {
            'base_diffuse_roughness': 'roughness',
            'fuzz_roughness':         'roughness',
        },
    },
    lux.SHADER_TYPE_FLAT: {
        'fixed': {'specular_weight': 0.0},
    },
    lux.SHADER_TYPE_GEM: {
        'fixed':  {'transmission_weight': 1.0},
        'colors': {'transmission_color': 'color'},  # v0.5.7: was hitting base_color (inert under transmission)
        'floats': {
            'specular_ior':                  'ior',
            'transmission_depth':            'transparency',
            'transmission_disp_abbe_number': 'abbe_number',
        },
    },
    lux.SHADER_TYPE_LIQUID: {
        'fixed':  {'transmission_weight': 1.0, 'geometry_thin_walled': False},
        'colors': {'transmission_color': 'color'},  # v0.5.7: was hitting base_color (inert under transmission)
        'floats': {
            'specular_ior':       'ior',
            'transmission_depth': 'transparency',
        },
    },
    lux.SHADER_TYPE_GENERIC: {
        'floats': {'base_metalness': 'metallic'},
    },
    # v0.5.7: Multi-Layer Optics — dielectric base. color -> transmission_color,
    # color_density -> transmission_depth, transmission on, solid (not thin).
    # Substrate IOR / Abbe and any film layer are filled in by _apply_mlo_spec
    # (Phase 5c) from the parsed 'specification'.
    MLO_TYPE: {
        'fixed':  {'transmission_weight': 1.0, 'geometry_thin_walled': False},
        'colors': {'transmission_color': 'color'},
        'floats': {'transmission_depth': 'color_density'},
    },
}

# COMMON_EDGE_MAP: parameter names shared across most material types that
# typically carry texture/utility node connections (not scalar values).
# Checked for edges on every source shader regardless of type.
#
# FIX 4: 'bumpmap' and 'displacement' both target geometry_normal. Phase 6
# dedupes by target socket, first-wins, so 'bumpmap' takes precedence. Note
# that routing displacement into a normal slot is a LOSSY fallback that
# preserves the texture connection at the cost of silhouette — real
# displacement must be re-established in the geometry pipeline.
COMMON_EDGE_MAP = {
    'bumpmap':      'geometry_normal',
    'opacitymap':   'geometry_opacity',
    'displacement': 'geometry_normal',
}

# SUPPORTED_TYPES includes COLOR_MAP keys + Glass Window
# (Glass Window removed from COLOR_MAP but still a supported conversion)
SUPPORTED_TYPES = set(COLOR_MAP.keys()) | {lux.SHADER_TYPE_GLASS}


# ===========================================================================
# Helpers
# ===========================================================================

def _strip_alpha(value):
    """Strip alpha channel from RGBA tuple to RGB float3."""
    if isinstance(value, (tuple, list)) and len(value) == 4:
        return value[:3]
    return value


def _get_node_type_name(node):
    """Return a node's shader-type name string (e.g. 'lux_advanced'), or '' on failure.

    getType() returns a dict like {'display_name': 'Advanced', 'name': 'lux_advanced'}.
    """
    if node is None:
        return ""
    try:
        ntype = node.getType()
    except Exception:
        return ""
    if isinstance(ntype, dict):
        return ntype.get("name", "")
    if ntype is not None:
        return str(ntype)
    return ""


def _find_surface_shader(root):
    """Find the SURFACE shader on a given root node by walking its 'surface' edge.

    Takes a ROOT node (so it works per sub-material root from
    getMaterialNodes()), not the whole graph. Walking 'surface' returns exactly
    the shader feeding that root's surface output — labels and other sub-roots
    can never be mistaken for it.

    Returns (surface_node, type_name_string) or (None, None).
    """
    if root is None:
        return None, None
    try:
        surface_edge = root.getInputEdge('surface')
    except Exception:
        surface_edge = None
    if surface_edge is None:
        return None, None

    surface_node = surface_edge.getSourceNode()
    if surface_node is None:
        return None, None

    type_name = _get_node_type_name(surface_node)
    if type_name in SUPPORTED_TYPES:
        return surface_node, type_name

    # Surface shader exists but is unsupported (lux_ground, a light, already
    # lux_openpbr, ...). Report unsupported — never fall back to a type scan.
    return None, None


def _non_label_socket_names(root):
    """FIX 6: return the names of every root socket that is NOT a label socket.

    Labels live on sockets of type lux.PARAMETER_TYPE_SHADERLABEL. Walking the
    root's parameters and collecting everything else gives a complete exclusion
    set, instead of assuming 'surface' and 'geometry' are the only non-label
    sockets. Falls back to the old hardcoded pair if the walk fails.
    """
    names = set()
    label_type = getattr(lux, 'PARAMETER_TYPE_SHADERLABEL', None)

    try:
        params = root.getParameters() or []
    except Exception:
        params = []

    for p in params:
        try:
            if label_type is not None and p.getType() == label_type:
                continue
            pname = p.getName()
        except Exception:
            continue
        if pname:
            names.add(pname)

    if not names:
        names = {'surface', 'geometry'}
    else:
        # Belt and braces: these are never labels regardless of reported type.
        names.update(('surface', 'geometry'))

    return names


def _find_label_shaders(root):
    """Return [(label_shader_node, type_name, output_edge), ...] for a root.

    A label is any shader connected to the root's 'labels' socket. Graph dumps
    show each label is a separate, direct shader->root edge — labels are
    PARALLEL edges, not a chain. ShaderEdge does not expose which target
    parameter it feeds (it offers only getID / getSourceNode / getTargetNode /
    isEnabled), so labels are still identified by elimination — but the
    exclusion set is now derived from the root's actual non-label sockets
    rather than a hardcoded pair. See FIX 6.
    """
    if root is None:
        return []

    try:
        all_edges = root.getInputEdges() or []
    except Exception:
        all_edges = []

    exclude_ids = set()
    for pname in _non_label_socket_names(root):
        try:
            e = root.getInputEdge(pname)
            if e is not None:
                exclude_ids.add(e.getID())
        except Exception:
            pass

    labels = []
    for e in all_edges:
        try:
            if e.getID() in exclude_ids:
                continue
            src = e.getSourceNode()
            if src is None:
                continue
            labels.append((src, _get_node_type_name(src), e))
        except Exception:
            continue
    return labels


def _build_param_map(shader_type):
    """Build old_param -> [(openpbr_param, strip_alpha), ...] mapping.

    FIX 2: the value is now a LIST. The previous dict-of-tuples silently
    dropped every mapping but the last whenever two entries shared a source
    parameter name.

    Precedence rules, preserving documented behavior:
      - COLOR_MAP / SPECULAR_MAP / ROUGHNESS_MAP seed the list.
      - EXTRA_MAP 'colors' OVERRIDE a base_color mapping from the same source
        param (Gem, Liquid, Plastic Cloudy, MLO, Emissive all depend on this:
        under transmission, base_color is inert, so the tint must be rerouted
        rather than duplicated).
      - EXTRA_MAP 'floats' ADD alongside (Velvet drives two roughness lobes
        from one source; Metallic Paint drives specular and diffuse roughness).
      - COMMON_EDGE_MAP only fills sources not already claimed.
    """
    param_map = {}

    def _add(old_param, new_param, strip, override_target=None):
        entries = param_map.setdefault(old_param, [])
        if override_target is not None:
            entries[:] = [e for e in entries if e[0] != override_target]
        if not any(e[0] == new_param for e in entries):
            entries.append((new_param, strip))

    # Base color
    if shader_type in COLOR_MAP:
        old, strip = COLOR_MAP[shader_type]
        _add(old, 'base_color', strip)

    # Specular color
    if shader_type in SPECULAR_MAP:
        _add(SPECULAR_MAP[shader_type], 'specular_color', False)

    # Specular roughness
    if shader_type in ROUGHNESS_MAP:
        _add(ROUGHNESS_MAP[shader_type], 'specular_roughness', False)

    # Extra mappings
    extras = EXTRA_MAP.get(shader_type, {})
    for openpbr_p, src_p in extras.get('colors', {}).items():
        _add(src_p, openpbr_p, True, override_target='base_color')
    for openpbr_p, src_p in extras.get('floats', {}).items():
        _add(src_p, openpbr_p, False)

    # Common edge-only params (bump, opacity, displacement)
    for old_p, new_p in COMMON_EDGE_MAP.items():
        if old_p not in param_map:
            _add(old_p, new_p, False)

    return param_map


def _compute_edge_remap(new_param, literal_value):
    """FIX 13: derive the remap range for an edge-driven parameter.

    An animation curve or texture feeding a parameter is a NORMALISED 0..1
    signal. The parameter's own concrete value is the PEAK that signal drives
    it to, so the converted literal is the output ceiling.

    Measured: emissive 'intensity' literal 15.0 -> ceiling 10000.0
    (15.0 x 666.667), NOT the 666.667 that v0.6.1 hardcoded.

    Returns (input_from, input_to, output_from, output_to), or None if the
    parameter needs no remap.
    """
    if new_param == 'emission_luminance':
        if isinstance(literal_value, (int, float)) and literal_value > 0:
            ceiling = _convert_intensity_ks_to_openpbr(literal_value)
            src = f"literal {literal_value}"
        else:
            ceiling = EMISSIVE_DEFAULT_LUMINANCE
            src = f"no readable literal; default"
        print(f"    [REMAP] emission ceiling from {src} -> {ceiling}")
        return (0.0, 1.0, 0.0, ceiling)

    # Domain remap, not a 0-to-peak scaling: the source is expected to carry
    # nanometres directly. UNTESTED against an edge-driven example.
    if new_param == 'thin_film_thickness':
        return (380.0, 780.0, 0.0, 1.0)

    # Offset, not a scaling. UNTESTED against an edge-driven example; if the
    # remap clamps rather than extrapolates, an incoming IOR above 1.0 will
    # pin to 0.9.
    if new_param == 'thin_film_ior':
        return (0.0, 1.0, -0.1, 0.9)

    return None


def _insert_remap_edge(material_graph, src_node, target_node, target_param, remap):
    """FIX 10: connect src_node -> target_node.target_param THROUGH a remap node.

    Builds:
        src_node --> convert_rgba_to_float --> target_node.target_param

    remap is (input_from, input_to, output_from, output_to). The node maps the
    input range onto the output range, so this is an exact affine transform on
    the incoming value — the conversion that _apply_value_conversions would
    have applied to a literal.

    Returns the new remap node on success, or None on failure (caller should
    fall back to a direct edge so the connection is not lost entirely).
    """
    in_from, in_to, out_from, out_to = remap

    try:
        scaler = material_graph.newNode(SCALER_TYPE)
    except Exception as e:
        print(f"    [FAIL] could not create '{SCALER_TYPE}': {e}")
        return None
    if scaler is None:
        print(f"    [FAIL] newNode('{SCALER_TYPE}') returned None")
        return None

    # Range remap
    for pname, pval in (('input_from', in_from), ('input_to', in_to),
                        ('output_from', out_from), ('output_to', out_to)):
        try:
            p = scaler.getParameter(pname)
            if p is None:
                print(f"    [FAIL] remap node has no '{pname}'")
                material_graph.removeNode(scaler)
                return None
            p.setValue(pval)
        except Exception as e:
            print(f"    [FAIL] remap '{pname}' = {pval}: {e}")
            material_graph.removeNode(scaler)
            return None

    # Channel mode: only touched if explicitly overridden (see SCALER_MODE).
    if SCALER_MODE is not None:
        try:
            scaler.getParameter('mode').setValue(SCALER_MODE)
        except Exception as e:
            print(f"    [WARN] remap 'mode' = {SCALER_MODE}: {e}")

    # source -> scaler.input   (scalar auto-promotes to COLORALPHA)
    try:
        material_graph.newEdge(source=src_node, target=scaler, param='input')
    except Exception as e:
        print(f"    [FAIL] source -> remap.input: {e}")
        material_graph.removeNode(scaler)
        return None

    # scaler -> target.param
    try:
        material_graph.newEdge(source=scaler, target=target_node, param=target_param)
    except Exception as e:
        print(f"    [FAIL] remap -> '{target_param}': {e}")
        material_graph.removeNode(scaler)
        return None

    print(f"    [REMAP] inserted scaler id:{scaler.getID()}  "
          f"[{in_from}, {in_to}] -> [{out_from}, {out_to}]")
    return scaler


def _set_param(node, param_name, value):
    """Set a parameter on an OpenPBR node. Returns True on success."""
    try:
        param = node.getParameter(param_name)
        if param is None:
            print(f"    [FAIL] OpenPBR has no parameter '{param_name}'")
            return False
        param.setValue(value)
        print(f"    [SET]  '{param_name}' = {value}")
        return True
    except Exception as e:
        print(f"    [FAIL] Set '{param_name}' = {value}: {e}")
        return False


def _set_param_any(node, candidate_names, value):
    """FIX 7: set the first parameter in candidate_names that exists on node.

    lux_openpbr abbreviates some OpenPBR spec identifiers and the exact form is
    not documented. Rather than guessing one name and failing silently, try the
    known candidates and report which landed. Returns True on success.
    """
    for name in candidate_names:
        try:
            param = node.getParameter(name)
        except Exception:
            param = None
        if param is None:
            continue
        try:
            param.setValue(value)
            print(f"    [SET]  '{name}' = {value}")
            return True
        except Exception as e:
            print(f"    [FAIL] Set '{name}' = {value}: {e}")
    print(f"    [FAIL] none of {candidate_names} exist on this node")
    return False


# ===========================================================================
# Value Conversion Helpers
# ===========================================================================

def _convert_roughness_ks_to_openpbr(val, shader_type=None):
    """Convert KeyShot roughness to OpenPBR roughness.

    CAL 1: r_openpbr = r_keyshot ** exponent, default exponent 0.5 (sqrt).

    OpenPBR defines alpha = r^2. A legacy roughness that is linear in GGX
    alpha therefore maps as sqrt. Measured against KeyShot Paint:

        0.05  -> 0.224   (sqrt: 0.2236)
        0.075 -> 0.300   (sqrt: 0.2739)  <- the old x4 calibration point
        0.20  -> 0.500   (sqrt: 0.4472)

    Replaces the previous x4 multiplier, which saturated at r_keyshot >= 0.25
    and collapsed the whole upper half of the slider to 1.0.
    """
    if val is None or val <= 0.0:
        return 0.0
    exponent = ROUGHNESS_EXPONENT_BY_TYPE.get(shader_type, ROUGHNESS_EXPONENT_DEFAULT)
    return min(float(val) ** exponent, 1.0)


def _convert_intensity_ks_to_openpbr(val):
    """Convert KeyShot emissive intensity to OpenPBR emission_luminance.

    Controlled match (bloom off, equal area): intensity 9 -> luminance 6000.
    Forward: intensity * 666.667, capped at the lux_openpbr 10000 cd/m2 ceiling.

    The clamp is not cosmetic. Without it, intensity >= ~15 overflows the
    parameter's [0, 10000] range, setValue throws, and emission_luminance
    silently reverts to default -> a BLACK emissive.
    NOTE: any intensity >= 15 flattens to 10000 — distinct hot values above
    that ceiling become indistinguishable in luminance alone.
    """
    return min(val * 666.667, EMISSIVE_LUMINANCE_MAX)


def _convert_thinfilm_thickness_ks_to_openpbr(nm):
    """Convert KeyShot thin film thickness (nm) to the OpenPBR 0.0-1.0 range.

    380nm = 0.0, 780nm = 1.0, range = 400nm.
    Check: (580 - 380) / 400 = 0.5

    UNRESOLVED (see module docstring): the OpenPBR spec defines
    thin_film_thickness in MICROMETERS with a soft range of [0, 1], which would
    make slider 0 mean zero thickness rather than 380 nm. This mapping was
    tuned by eye and is left unchanged pending an in-app check.
    """
    result = (nm - 380.0) / 400.0
    return max(0.0, min(result, 1.0))


def _convert_thinfilm_ior_ks_to_openpbr(ks_ior):
    """Convert KeyShot thin film IOR to OpenPBR thin_film_ior.

    OpenPBR at 1.5 produces no color because the film index matches the
    substrate default — interference needs an IOR discontinuity.
    KeyShot 1.5 IOR -> OpenPBR 1.4. Offset: -0.1
    """
    return ks_ior - 0.1


def _apply_value_conversions(param_name, value, shader_type=None):
    """Apply any needed value conversions based on OpenPBR parameter name.

    shader_type allows per-shader roughness exponents (CAL 1).
    Returns (converted_value, was_converted).
    """
    if param_name in ROUGHNESS_PARAMS:
        if isinstance(value, (int, float)):
            converted = _convert_roughness_ks_to_openpbr(value, shader_type)
            print(f"    [CONV] Roughness '{param_name}': {value} -> {converted:.4f}")
            return converted, True

    if param_name == 'emission_luminance':
        if isinstance(value, (int, float)):
            converted = _convert_intensity_ks_to_openpbr(value)
            print(f"    [CONV] Intensity '{param_name}': {value} -> {converted}")
            return converted, True

    if param_name == 'thin_film_thickness':
        if isinstance(value, (int, float)):
            converted = _convert_thinfilm_thickness_ks_to_openpbr(value)
            print(f"    [CONV] Thin film thickness: {value}nm -> {converted}")
            return converted, True

    if param_name == 'thin_film_ior':
        if isinstance(value, (int, float)):
            converted = _convert_thinfilm_ior_ks_to_openpbr(value)
            print(f"    [CONV] Thin film IOR: {value} -> {converted}")
            return converted, True

    return value, False


# ===========================================================================
# Orphan Node Cleanup
# ===========================================================================

def _get_node_edge_counts(node):
    """Return (input_count, output_count) for a ShaderNode."""
    try:
        in_edges = node.getInputEdges() or []
    except Exception:
        in_edges = []

    try:
        out_edges = node.getOutputEdges() or []
    except Exception:
        out_edges = []

    return len(in_edges), len(out_edges)


def _is_const_color_node(node):
    """Return True if this shader node is a lux_const_color node."""
    return _get_node_type_name(node) == "lux_const_color"


# FIX 1 — CRITICAL. Animation node protection.
#
# Color Fade / Curve Fade carry their keyframe data in a value parameter
# (gradient PARAMETER_TYPE_COLORGRADIENT / PARAMETER_TYPE_ANIMATIONCURVE), not
# an edge. After the downstream shader is removed they read as zero-edge and
# would otherwise be swept up as orphans. These must never be deleted.
#
# v0.5.8.2 and earlier listed 'lux_color_fade' / 'lux_curve_fade'. Those
# strings DO NOT EXIST. The real type names, per the KeyShot 2026.1 lux
# module, are 'animation_color' and 'animation_curve'. The primary check
# therefore never matched and only the signature fallback below prevented
# deletion. Bound to the lux constants now so it cannot drift again.
_ANIMATION_NODE_TYPES = set()
for _const_name in ('SHADER_TYPE_COLOR_FADE', 'SHADER_TYPE_CURVE_FADE'):
    _val = getattr(lux, _const_name, None)
    if _val:
        _ANIMATION_NODE_TYPES.add(_val)
# Literal fallback in case the constants are absent on an older build.
_ANIMATION_NODE_TYPES.update(('animation_color', 'animation_curve'))

# Fallback signature: params shared by both fade nodes. Used when getType()
# returns a string that differs from the expected animation_* names.
_ANIMATION_SIGNATURE_PARAMS = ('duration', 'start_time', 'ease_mode')


def _is_animation_node(node):
    """Return True if this node is a material animation node (Color Fade / Curve Fade).

    Primary check: node type string against the known animation types.
    Fallback: presence of ALL animation signature parameters
    (duration + start_time + ease_mode), which both fade nodes share.
    """
    type_name = _get_node_type_name(node)
    if type_name in _ANIMATION_NODE_TYPES:
        return True

    # Fallback: signature-parameter match
    try:
        for pname in _ANIMATION_SIGNATURE_PARAMS:
            if node.getParameter(pname) is None:
                return False
        return True
    except Exception:
        return False


def _get_root_node_ids(material_graph):
    """Collect IDs of root / sub-material root nodes so we never delete them."""
    root_ids = set()

    try:
        root = material_graph.getRoot()
    except Exception:
        root = None

    if root is not None:
        try:
            root_ids.add(root.getID())
        except Exception:
            pass

    try:
        mat_roots = material_graph.getMaterialNodes() or []
    except Exception:
        mat_roots = []

    for rn in mat_roots:
        try:
            root_ids.add(rn.getID())
        except Exception:
            pass

    return root_ids


def _cleanup_material_graph(material_graph, max_passes=10):
    """Multi-pass delete of unused non-const-color nodes for a single material graph.

    Returns: total_deleted (int)
    """
    total_deleted = 0
    pass_index = 0

    while pass_index < max_passes:
        pass_index += 1

        zero_edge_nodes = []
        root_ids = _get_root_node_ids(material_graph)

        try:
            nodes = material_graph.getNodes()
        except Exception:
            break

        for node in nodes:
            try:
                node_id = node.getID()
            except Exception:
                continue

            if node_id in root_ids:
                continue

            if _is_const_color_node(node):
                continue

            if _is_animation_node(node):
                continue

            in_count, out_count = _get_node_edge_counts(node)
            if in_count == 0 and out_count == 0:
                zero_edge_nodes.append(node)

        if not zero_edge_nodes:
            break

        for node in zero_edge_nodes:
            try:
                material_graph.removeNode(node)
                total_deleted += 1
            except Exception:
                pass

    return total_deleted


# ===========================================================================
# Multi-Layer Optics (lux_multilayer_thinfilm)
# ===========================================================================

def _read_mlo_spec(source):
    """Read an MLO shader's 'specification' + 'dispersion' flag in Phase 1,
    while the source node is still valid. Returns (spec_dict_or_None, dispersion_bool).

    'specification' (PARAMETER_TYPE_STRING) shape:
      {"<MatName>": {"abbe": <float>, "n": <float>}, ...,
       "layers": [{"material": "<MatName>"},                    # [0] = substrate
                  {"material": "<MatName>", "thickness": <nm>}]} # film(s) above
    """
    dispersion_on = False
    try:
        dp = source.getParameter('dispersion')
        if dp is not None and not dp.isPure():
            dispersion_on = bool(dp.getValue())
    except Exception:
        dispersion_on = False

    spec = None
    try:
        sp = source.getParameter('specification')
        raw = sp.getValue() if sp is not None else None
        if isinstance(raw, dict):
            spec = raw
        elif isinstance(raw, str) and raw.strip():
            spec = json.loads(raw)
    except Exception as e:
        print(f"    [MLO] specification read/parse failed: {e}")
        spec = None

    return spec, dispersion_on


def _apply_mlo_spec(openpbr, spec, dispersion_on):
    """Set OpenPBR substrate IOR / dispersion and (if defined) a thin-film layer
    from a parsed MLO specification.

    Best-effort: the dielectric base (transmission_*) is already set by
    EXTRA_MAP, so even a total parse failure still leaves MLO as clear glass
    with IOR 1.5.
    """
    substrate_ior = 1.5
    substrate_abbe = None

    if isinstance(spec, dict):
        layers = spec.get('layers', []) or []

        # Substrate = the material referenced by the first layer
        if layers and isinstance(layers[0], dict):
            base_name = layers[0].get('material')
            base_def = spec.get(base_name, {}) if base_name else {}
            if isinstance(base_def, dict):
                n = base_def.get('n', None)
                if isinstance(n, (int, float)):
                    substrate_ior = n
                substrate_abbe = base_def.get('abbe', None)

        # First coating layer above the substrate -> OpenPBR thin film
        if len(layers) >= 2 and isinstance(layers[1], dict):
            film = layers[1]
            film_name = film.get('material')
            film_def = spec.get(film_name, {}) if film_name else {}
            film_ior = film_def.get('n', None) if isinstance(film_def, dict) else None
            film_thickness = film.get('thickness', None)

            _set_param(openpbr, 'thin_film_weight', 1.0)
            # MLO coatings carry an explicit IOR distinct from the substrate, so
            # use it raw (no -0.1 offset that standalone Thin Film applies).
            if isinstance(film_ior, (int, float)):
                _set_param(openpbr, 'thin_film_ior', film_ior)
            # Thickness is in nm, same unit as Thin Film -> same 0..1 remap.
            if isinstance(film_thickness, (int, float)):
                _set_param(openpbr, 'thin_film_thickness',
                           _convert_thinfilm_thickness_ks_to_openpbr(film_thickness))

    # Substrate refraction
    _set_param(openpbr, 'specular_ior', substrate_ior)

    # Dispersion only when enabled on the material and a usable Abbe number exists.
    # FIX 5: the Abbe number alone does nothing — the dispersion SCALE defaults
    # to 0, which per the OpenPBR spec means an infinite effective Abbe number
    # and therefore no dispersion at all. Both must be set.
    if dispersion_on and isinstance(substrate_abbe, (int, float)) and substrate_abbe > 0:
        if _set_param_any(openpbr, DISPERSION_ABBE_NAMES, substrate_abbe):
            _set_param_any(openpbr, DISPERSION_SCALE_NAMES, DISPERSION_DEFAULT_SCALE)

    print(f"    [MLO] substrate_ior={substrate_ior}, dispersion={dispersion_on}, "
          f"substrate_abbe={substrate_abbe}")


# ===========================================================================
# Conversion
# ===========================================================================

def _convert_one(material_graph, root, source, shader_type, attach_param,
                 old_out_edge=None):
    """Convert ONE shader (a surface OR a label) on `root` to OpenPBR.

    attach_param : 'surface' or 'labels' — which root socket the new node feeds.
    old_out_edge : for labels, the old label shader -> root edge. Labels are
                   parallel edges, so newEdge('labels') ADDS; removing the old
                   edge first makes the converted label replace it instead of
                   doubling. (Surface is single-slot: newEdge replaces and the
                   old shader is swept by the cleanup pass.)

    FIX 9: the unused convert_mlo argument was removed; the MLO skip is decided
    by the caller before this runs.

    Returns True on success.
    """
    is_label = (attach_param == 'labels')
    role = 'label' if is_label else 'surface'

    try:
        src_name, src_id = source.getName(), source.getID()
    except Exception:
        src_name, src_id = '?', '?'
    print(f"\n  --- Converting {role}: '{src_name}' id:{src_id}  type:{shader_type} ---")

    param_map = _build_param_map(shader_type)
    extras = EXTRA_MAP.get(shader_type, {})

    # ---- PHASE 1: catalog edges + read values BEFORE modifying the graph ----
    # FIX 3: store edge sources by ID, not as node objects. Node references can
    # go stale once removeNode()/newEdge() mutate the graph between Phase 2 and
    # Phase 6; IDs cannot.
    source_values = {}
    edge_reconnections = []  # (source_node_id, openpbr_param, old_param)
    edge_literals = {}       # openpbr_param -> the source param's own literal

    for old_param, targets in param_map.items():
        try:
            edge = source.getInputEdge(old_param)
        except Exception:
            edge = None

        if edge:
            try:
                src_node_id = edge.getSourceNode().getID()
            except Exception:
                print(f"    [WARN] '{old_param}' edge has no readable source; skipped")
                continue

            # FIX 13: read the LITERAL as well as queueing the edge.
            # Previously an edge short-circuited the literal read entirely,
            # which left the inserted remap node with no basis for its
            # output ceiling. A curve/texture is a normalised 0..1 signal and
            # this literal is the peak it drives the parameter to.
            _literal = None
            try:
                _p = source.getParameter(old_param)
                if _p is not None and not _p.isPure():
                    _literal = _p.getValue()
            except Exception:
                _literal = None

            for new_param, _strip in targets:
                edge_reconnections.append((src_node_id, new_param, old_param))
                if _literal is not None:
                    edge_literals[new_param] = _literal
                _lit_note = f"  (literal {_literal})" if _literal is not None else ""
                print(f"    [EDGE] '{old_param}' has connection -> '{new_param}'{_lit_note}")
        else:
            try:
                param = source.getParameter(old_param)
                if param is None:
                    continue
                if param.isPure():
                    continue
                val = param.getValue()
                if val is None:
                    continue
                # FIX 2: one source value can now legitimately feed several
                # OpenPBR parameters (Velvet roughness, Metallic Paint roughness).
                for new_param, strip in targets:
                    out_val = _strip_alpha(val) if strip else val
                    source_values[new_param] = out_val
                    print(f"    [READ] '{old_param}' = {out_val} -> '{new_param}'")
            except Exception as e:
                print(f"    [FAIL] '{old_param}': {e}")

    # emissive animation diagnostic
    if shader_type == lux.SHADER_TYPE_EMISSIVE:
        ga = False
        try:
            for _n in (material_graph.getNodes() or []):
                if _is_animation_node(_n):
                    ga = True
                    break
        except Exception:
            ga = False
        print(f"    [ANIM] animation-driven emissive: {ga}")

    # MLO: read the layered specification before the graph is touched
    mlo_spec, mlo_dispersion = None, False
    if shader_type == MLO_TYPE:
        mlo_spec, mlo_dispersion = _read_mlo_spec(source)
        print(f"    [MLO] dispersion={mlo_dispersion}; spec parsed={mlo_spec is not None}")

    # ---- PHASE 2: create OpenPBR, attach to root, remove old shader ----
    openpbr = material_graph.newNode(OPENPBR_TYPE)
    if openpbr is None:
        print(f"  [ERROR] newNode('{OPENPBR_TYPE}') returned None")
        return False
    print(f"  OpenPBR created id:{openpbr.getID()}")

    # Connect the new node FIRST. newEdge to a root socket attaches the new
    # shader while the old edge still anchors the socket. Removing the old edge
    # first empties the socket and makes newEdge fail with "Could not create
    # requested edge!", losing the label. Connect-then-clean.
    try:
        material_graph.newEdge(source=openpbr, target=root, param=attach_param)
        print(f"  [OK] connected OpenPBR -> root via '{attach_param}'")
    except Exception as e:
        print(f"  [ERROR] newEdge('{attach_param}') failed: {e}")
        return False

    # Labels are a multi-edge socket: newEdge appends, so the old label edge
    # must be removed explicitly now that the new one is attached. Surface is
    # single-slot — newEdge already replaced it and the old shader is orphaned.
    if is_label and old_out_edge is not None:
        try:
            material_graph.removeEdge(old_out_edge)
            print(f"  [OK] removed old label edge")
        except Exception as e:
            print(f"  [WARN] old label edge already gone / not removable: {e}")

    try:
        material_graph.removeNode(source)
        print(f"  [OK] removed old {role} shader")
    except Exception as e:
        print(f"  [WARN] could not remove old {role} shader: {e} (cleanup catches orphan)")

    # ---- PHASE 3: defaults ----
    _set_param(openpbr, 'base_weight', 1.0)
    _set_param(openpbr, 'specular_weight', 1.0)

    # ---- PHASE 4: fixed values ----
    for pn, v in extras.get('fixed', {}).items():
        _set_param(openpbr, pn, v)

    # ---- PHASE 5: read source values (with conversions) ----
    luminance_set_ok = True
    abbe_was_set = False
    for pn, v in source_values.items():
        cv, _ = _apply_value_conversions(pn, v, shader_type)
        ok = _set_param(openpbr, pn, cv)
        if pn == 'emission_luminance':
            luminance_set_ok = ok
        if pn in DISPERSION_ABBE_NAMES and ok:
            abbe_was_set = True

    # ---- PHASE 5b: emissive luminance rescue ----
    # FIX 11: skip the rescue entirely when an edge is inbound on
    # emission_luminance. Previously this wrote a default that Phase 6
    # overwrote moments later — dead code in every animated case.
    edge_driven_targets = set(np for (_sid, np, _op) in edge_reconnections)

    if shader_type == lux.SHADER_TYPE_EMISSIVE:
        if 'emission_luminance' in edge_driven_targets:
            print(f"    [EMIS] emission_luminance is EDGE-DRIVEN "
                  f"(animation or texture); rescue skipped — Phase 6 routes "
                  f"it through a x666.667 remap")
        else:
            _lum = source_values.get('emission_luminance', None)
            if _lum is None or _lum == 0 or not luminance_set_ok:
                _set_param(openpbr, 'emission_luminance', EMISSIVE_DEFAULT_LUMINANCE)
                print(f"    [EMIS] luminance rescued -> {EMISSIVE_DEFAULT_LUMINANCE} "
                      f"(source {_lum}, set_ok={luminance_set_ok})")
            else:
                print(f"    [EMIS] emission_luminance from intensity = {_lum}; left as-is")

    # ---- PHASE 5c: Multi-Layer Optics IOR / dispersion / thin film ----
    if shader_type == MLO_TYPE:
        _apply_mlo_spec(openpbr, mlo_spec, mlo_dispersion)

    # ---- PHASE 5d: dispersion scale ----
    # FIX 5: Dielectric and Gem map an Abbe number but the dispersion SCALE
    # defaults to 0, which means V_d = abbe / 0 = infinite = no dispersion.
    # A converted gem carried the right Abbe value and rendered without fire.
    # (MLO handles its own scale inside _apply_mlo_spec.)
    if abbe_was_set and shader_type != MLO_TYPE:
        print(f"    [DISP] Abbe number set; enabling dispersion scale")
        _set_param_any(openpbr, DISPERSION_SCALE_NAMES, DISPERSION_DEFAULT_SCALE)

    # ---- PHASE 6: reconnect edges (texture / utility nodes) ----
    # FIX 3: re-fetch each source node fresh by ID.
    # FIX 4: dedupe by TARGET parameter — 'bumpmap' and 'displacement' both
    # aim at geometry_normal, and a socket can only take one source. First
    # wins, which is 'bumpmap' given COMMON_EDGE_MAP ordering.
    label_color_src_id = None
    label_has_opacity = False
    connected_targets = set()

    if edge_reconnections:
        for src_node_id, new_param, old_param in edge_reconnections:
            if new_param in connected_targets:
                print(f"    [SKIP] '{old_param}' -> '{new_param}' "
                      f"(socket already driven; first source wins)")
                continue

            src_node = material_graph.getNodeFromID(src_node_id)
            if src_node is None:
                print(f"    [WARN] source node {src_node_id} for '{old_param}' is gone; skipped")
                continue

            # FIX 10/13: an edge-driven parameter needs the SAME value
            # conversion a literal would have received. Affine conversions go
            # through an inline remap node whose range is derived from the
            # parameter's own literal; non-affine ones (sqrt roughness)
            # cannot and are flagged for manual attention.
            remap = None
            if new_param in EDGE_REMAP_PARAMS:
                remap = _compute_edge_remap(new_param, edge_literals.get(new_param))
            wired = False

            if remap is not None:
                print(f"    [EDGE] '{old_param}' -> '{new_param}' needs conversion; "
                      f"inserting remap")
                if _insert_remap_edge(material_graph, src_node, openpbr,
                                      new_param, remap) is not None:
                    connected_targets.add(new_param)
                    wired = True
                else:
                    print(f"    [WARN] remap failed; falling back to a DIRECT edge. "
                          f"'{new_param}' will carry UNCONVERTED KeyShot values.")

            if not wired:
                try:
                    material_graph.newEdge(source=src_node, target=openpbr, param=new_param)
                    connected_targets.add(new_param)
                    wired = True
                    print(f"    [EDGE] '{old_param}' -> '{new_param}' reconnected")
                except Exception as e:
                    # FIX 12: the direct edge can fail on a type mismatch —
                    # 'opacitymap' is COLORALPHA (14) while 'geometry_opacity'
                    # is FLOAT (4), and a colour does not necessarily
                    # auto-demote to a scalar. Retry through an identity
                    # convert_rgba_to_float, whose job here is the type
                    # conversion rather than any scaling.
                    print(f"    [FAIL] direct '{old_param}' -> '{new_param}': {e}")
                    print(f"    [RETRY] routing through a type-converter node")
                    if _insert_remap_edge(material_graph, src_node, openpbr,
                                          new_param, EDGE_TYPE_FALLBACK_REMAP) is not None:
                        connected_targets.add(new_param)
                        wired = True
                        print(f"    [EDGE] '{old_param}' -> '{new_param}' "
                              f"reconnected via type-converter")
                    else:
                        print(f"    [LOST] '{old_param}' -> '{new_param}' could not "
                              f"be connected by any route")
                        continue

                if new_param in EDGE_UNCONVERTIBLE_PARAMS:
                    print(f"    [MANUAL] '{new_param}' is edge-driven and its "
                          f"conversion is NON-LINEAR (sqrt). The texture/node "
                          f"feeding it still carries KeyShot values — this "
                          f"parameter needs adjusting by hand.")

            if new_param == 'base_color':
                label_color_src_id = src_node_id
            if new_param == 'geometry_opacity':
                label_has_opacity = True
    else:
        print(f"    No edges to reconnect.")

    # Label cutout heuristic: a label's transparency usually rides on the color
    # image's alpha (no separate opacity map). If the label color is a texture
    # and nothing drives opacity, route that same texture into geometry_opacity
    # so the cutout survives instead of the label becoming a solid patch.
    if is_label and label_color_src_id is not None and not label_has_opacity:
        src_node = material_graph.getNodeFromID(label_color_src_id)
        if src_node is not None:
            try:
                material_graph.newEdge(source=src_node, target=openpbr,
                                       param='geometry_opacity')
                connected_targets.add('geometry_opacity')
                print(f"    [EDGE] label color ALSO -> 'geometry_opacity' (cutout heuristic)")
            except Exception as e:
                print(f"    [FAIL] label opacity heuristic: {e}")

    print(f"  [DONE] {role} -> OpenPBR")
    return True


# ===========================================================================
# Conversion driver (walks every sub-material root + each root's labels)
# ===========================================================================

def convert_material(material_name, convert_mlo=True, convert_labels=True):
    """Convert a material to OpenPBR.

    Walks every sub-material root (getMaterialNodes) and converts each root's
    surface shader plus, when enabled, each label on that root's 'labels' socket.
    """
    print(f"\n{'='*60}")
    print(f"  Converting: {material_name}")
    print(f"{'='*60}")

    material_graph = lux.getMaterialGraph(name=material_name)
    if not material_graph:
        print(f"  [ERROR] getMaterialGraph(name='{material_name}') failed")
        return False

    # Roots: multi-material -> sub-material roots; regular -> [root]
    try:
        roots = material_graph.getMaterialNodes() or []
    except Exception:
        roots = []
    if not roots:
        r = material_graph.getRoot()
        roots = [r] if r else []
    if not roots:
        print(f"  [ERROR] no material roots found")
        return False

    is_multi = len(roots) > 1
    print(f"  Roots: {len(roots)}  ({'MULTI-material' if is_multi else 'regular'})")

    # --- Build a stable work plan BY ID before touching the graph ---
    #     node/edge references can go stale once edges are rewired; IDs do not.
    plan = []  # (root_id, attach_param, shader_id, shader_type, label_edge_id|None)
    for root in roots:
        try:
            root_id = root.getID()
            root_name = root.getName()
        except Exception:
            continue

        # Surface
        s_node, s_type = _find_surface_shader(root)
        if s_node is not None:
            plan.append((root_id, 'surface', s_node.getID(), s_type, None))
        else:
            try:
                se = root.getInputEdge('surface')
            except Exception:
                se = None
            if se is not None:
                tn = _get_node_type_name(se.getSourceNode())
                if tn == OPENPBR_TYPE:
                    print(f"  [SKIP] root '{root_name}' surface already OpenPBR")
                else:
                    print(f"  [SKIP] root '{root_name}' surface unsupported type: {tn}")
            else:
                print(f"  [SKIP] root '{root_name}' has no surface edge")

        # Labels
        if convert_labels:
            for l_node, l_type, l_edge in _find_label_shaders(root):
                try:
                    plan.append((root_id, 'labels', l_node.getID(), l_type, l_edge.getID()))
                except Exception:
                    pass

    if not plan:
        print(f"  [SKIP] nothing convertible in '{material_name}'")
        return False

    n_labels = sum(1 for p in plan if p[1] == 'labels')
    print(f"  Plan: {len(plan)} shader(s) — {len(plan) - n_labels} surface, {n_labels} label(s)")

    # --- Execute the plan (re-fetch every node/edge fresh by ID) ---
    converted = 0
    for (root_id, attach_param, shader_id, shader_type, label_edge_id) in plan:
        root = material_graph.getNodeFromID(root_id)
        src = material_graph.getNodeFromID(shader_id)
        if root is None or src is None:
            print(f"  [WARN] stale node (root {root_id} / shader {shader_id}); skipping")
            continue

        if shader_type == MLO_TYPE and not convert_mlo:
            print(f"  [SKIP] {attach_param} is Multi-Layer Optics (MLO conversion off)")
            continue
        if shader_type not in SUPPORTED_TYPES:
            print(f"  [SKIP] {attach_param} unsupported type: {shader_type}")
            continue

        old_edge = None
        if label_edge_id is not None:
            try:
                old_edge = material_graph.getEdgeFromID(label_edge_id)
            except Exception:
                old_edge = None

        if _convert_one(material_graph, root, src, shader_type, attach_param, old_edge):
            converted += 1

    print(f"\n  [DONE] {material_name}: converted {converted}/{len(plan)} shader(s)")
    return converted > 0


# ===========================================================================
# Mode Dialog
# ===========================================================================

def display_conversion_mode_dialog():
    """Dialog: conversion mode (all/individual) + MLO and labels opt-out checkboxes.

    Returns (mode_index, convert_mlo_bool, convert_labels_bool) or None if cancelled.
    CONSTRAINT: DIALOG_ITEM is 5-tuple (key, type, label, default, items); returns [index, value].
    CONSTRAINT: DIALOG_CHECK is 4-tuple (key, type, label, default_bool); returns a bool.

    NOTE: this dialog's DIALOG_ITEM is safe to read by INDEX (result["mode"][0]).
    Its item list (mode_options) is STATIC and never reorders between runs, so a
    persisted index always maps to the same option. Contrast with the material
    dialog below, whose item list is dynamic.
    """
    mode_options = [
        "All Materials in Scene",
        "Select Individual Material",
    ]

    values = [
        ("mode", lux.DIALOG_ITEM, "Conversion Mode:", mode_options[0], mode_options),
        ("convert_mlo", lux.DIALOG_CHECK, "Convert Multi-Layer Optics (MLO):", True),
        ("convert_labels", lux.DIALOG_CHECK, "Convert labels too:", True),
    ]

    result = lux.getInputDialog(
        title=f"OpenPBR Converter v{VERSION}",
        desc="Choose how to convert materials to OpenPBR:\n"
             "All Materials: Convert every material in the scene.\n"
             "Individual: Pick one material to convert.\n"
             "Uncheck MLO to leave Multi-Layer Optics materials untouched.\n"
             "Uncheck labels to convert base surfaces only (labels left as-is).",
        values=values,
        id="openpbr_converter_mode.v059"
    )

    if not result:
        return None

    mode_index = result["mode"][0]
    convert_mlo = bool(result.get("convert_mlo", True))
    convert_labels = bool(result.get("convert_labels", True))
    return mode_index, convert_mlo, convert_labels


# ===========================================================================
# Dialog — Single Material Selection
# ===========================================================================

def display_material_selection():
    """Dropdown dialog to select one material.

    CONSTRAINT: DIALOG_ITEM is 5-tuple (key, type, label, default_value, items_list).
    CONSTRAINT: DIALOG_ITEM returns [index, value], where value is a STRING even
    when the source list held other types (per the official lux documentation
    example, which returns {"item": [1, "2"]}).

    v0.5.8.2: resolve the pick by its RETURNED VALUE (the name string), not by
    re-indexing scene_materials with the returned index. The dialog carries a
    persistent id, so KeyShot remembers the last-used index as the next default;
    when the material list changed between runs (different scene, or materials
    added / removed / renamed), that remembered index no longer lined up with the
    current scene_materials order and scene_materials[index] returned the WRONG
    material (or threw IndexError on a shorter list). The value string is always
    the item actually chosen, so this is stable regardless of persistence.

    NOTE: duplicate material names remain inherently ambiguous under a name-keyed
    API; getMaterialGraph(name=...) resolves to the first match.
    """
    scene_materials = lux.getSceneMaterials()
    if not scene_materials:
        print("[ERROR] No materials found in scene.")
        return None

    values = [
        ("material", lux.DIALOG_ITEM, "Material to convert:", scene_materials[0], scene_materials),
    ]

    result = lux.getInputDialog(
        title=f"OpenPBR Converter v{VERSION}",
        desc="Select one material to convert to OpenPBR (lux_openpbr).\n"
             "Texture and utility node connections will be preserved.",
        values=values,
        id="openpbr_converter.v050"
    )

    if not result:
        return None

    selection = result["material"]
    if isinstance(selection, (list, tuple)) and len(selection) == 2:
        return selection[1]                       # the material NAME string
    # Defensive fallbacks for any unexpected return shape:
    if isinstance(selection, int) and 0 <= selection < len(scene_materials):
        return scene_materials[selection]         # bare index
    if isinstance(selection, str) and selection in scene_materials:
        return selection                          # bare value
    print(f"[ERROR] Unexpected dialog return for material selection: {selection!r}")
    return None


# ===========================================================================
# Main (mode dialog + batch + cleanup)
# ===========================================================================

def main():
    print(f"\n*** OpenPBR Material Converter v{VERSION} ***\n")

    if not lux.hasContents():
        print("[ERROR] No scene content loaded.")
        return

    # --- Mode selection ---
    mode_result = display_conversion_mode_dialog()
    if mode_result is None:
        print("[CANCELLED] No mode selected.")
        return
    mode, convert_mlo, convert_labels = mode_result
    if not convert_mlo:
        print("[MODE] Multi-Layer Optics conversion: OFF (MLO materials will be skipped)")
    if not convert_labels:
        print("[MODE] Label conversion: OFF (base surfaces only; labels left as-is)")

    materials_to_convert = []

    if mode == 0:
        # All materials in scene
        all_materials = lux.getSceneMaterials()
        if not all_materials:
            print("[ERROR] No materials found in scene.")
            return
        materials_to_convert = all_materials
        print(f"\n[MODE] Converting ALL {len(materials_to_convert)} materials in scene\n")

    elif mode == 1:
        # Individual material selection
        material_name = display_material_selection()
        if not material_name:
            print("[CANCELLED] No material selected.")
            return
        materials_to_convert = [material_name]
        print(f"\n[MODE] Converting individual material: {material_name}\n")

    # --- Convert all selected materials ---
    success = 0
    fail = 0

    for material_name in materials_to_convert:
        if convert_material(material_name, convert_mlo=convert_mlo,
                            convert_labels=convert_labels):
            success += 1
        else:
            fail += 1

    lux.sync()

    # =================================================================
    # CLEANUP PHASE — Remove orphaned nodes
    # =================================================================
    print(f"\n{'='*60}")
    print(f"  CLEANUP PHASE: Removing orphaned nodes")
    print(f"{'='*60}")

    cleanup_total = 0
    for material_name in materials_to_convert:
        try:
            material_graph = lux.getMaterialGraph(name=material_name)
            if material_graph:
                deleted = _cleanup_material_graph(material_graph)
                if deleted > 0:
                    print(f"  '{material_name}': Removed {deleted} orphaned node(s)")
                cleanup_total += deleted
        except Exception as e:
            print(f"  [WARN] Could not cleanup '{material_name}': {e}")

    if cleanup_total > 0:
        print(f"\n  Total orphaned nodes removed: {cleanup_total}")
    else:
        print(f"\n  No orphaned nodes found.")

    lux.sync()

    # --- Summary ---
    print(f"\n{'='*60}")
    print(f"  CONVERSION SUMMARY")
    print(f"{'='*60}")
    print(f"  Successful conversions: {success}")
    print(f"  Failed/skipped: {fail}")
    print(f"  Total materials: {success + fail}")
    print(f"  Orphaned nodes cleaned: {cleanup_total}")
    print(f"  Version {VERSION}")
    print(f"{'='*60}\n")

    if fail == 0:
        print(f"[SUCCESS] All {success} material(s) converted successfully!")
    else:
        print(f"[PARTIAL] {success} converted, {fail} failed/skipped.")


main()
