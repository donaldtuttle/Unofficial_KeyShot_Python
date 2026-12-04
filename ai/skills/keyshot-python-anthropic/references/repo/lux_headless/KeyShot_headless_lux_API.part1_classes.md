<!-- KeyShot_headless_lux_API.md part 1 of 3: capture header, NAME and CLASSES, source lines 1-1169. Index: KeyShot_headless_lux_API.md -->
<!-- Verbatim below this header. Dropping the first 3 lines of parts 1-3 and joining them in order rebuilds the capture byte for byte (sha256 1b86be9b373fe51a4fde0cabba1b8b7fdb340d4cf5645e60ca75ee0f78494eeb). -->

# KeyShot Studio 2026.3 Headless lux API

Captured from the Windows Headless runtime with help(lux). Internal build 15.2.0.140, embedded Python 3.13.12.

```text
built-in module lux

NAME
    lux - The module contains various classes and functions to use for manipulating the scene and rendering images.

CLASSES
    builtins.object
        ColorParameter
        Colorway
        Env
        ImageStyle
        MaterialGraph
        MaterialMetadata
        MultiMaterial
        RenderOptions
        SceneNode
        ShaderEdge
        ShaderNode
        ShaderParameter
        Studio
        ThumbnailRenderOptions

    class ColorParameter(builtins.object)
     |  ColorParameter encapsulates color settings in a clear and consise way.
     |
     |  Methods defined here:
     |
     |  __hash__(self, /)
     |      Return hash(self).
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getActiveSubColor(self, /)
     |      Gets the currently active sub color. Can only be called on multi colors!
     |
     |  getColor(self, /)
     |      Get RGBA color value.
     |
     |  getName(self, /)
     |      Get name of color.
     |
     |  getSubColors(self, /)
     |      Gets the list of sub colors. Can only be called on multi colors!.
     |
     |  isMultiColor(self, /)
     |      Is it a multi color.
     |
     |  setActiveSubColor(...)
     |      Sets the currently active sub color. Must be part of the sub colors!
     |      sub = The sub color to activate. *
     |
     |  setCMYK(...)
     |      Set value of color.
     |      color = 4 numbers in range [0,100]. *
     |
     |  setHSV(...)
     |      Set value of color.
     |      color = 3 numbers in range [0,360[, [0,100], [0,100]. *
     |
     |  setHex(...)
     |      Set value of color.
     |      color = Hexadecimal string representing the RGB color. *
     |
     |  setKelvin(...)
     |      Set value of color.
     |      color = Kelvin temperature in range [2500,9500]. *
     |
     |  setLab(...)
     |      Set value of color.
     |      color = 3 numbers in range [0,100], [-128,128], [-128,128]. *
     |
     |  setName(...)
     |      Set color name. Names must be unique!
     |      name = The requested name. *
     |
     |  setRGBA(...)
     |      Set RGB(A) value of color.
     |      color = 3 or 4 numbers in range [0,255]. *
     |
     |  setRGBAf(...)
     |      Set RGB(A) value of color.
     |      color =  3 or 4 numbers in range [0,1]. *
     |
     |  setSubColors(...)
     |      Sets the list of sub colors. The order matters. Can only be called on multi colors!
     |      colors = The list of sub colors. *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class Colorway(builtins.object)
     |  Colorway encapsulates colorway settings in a clear and consise way.
     |
     |  Methods defined here:
     |
     |  __hash__(self, /)
     |      Return hash(self).
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  appendColor(...)
     |      Append a multi/sub color to colorway.
     |      multi = The multi color to append.
     |      sub = The sub color to append. Must be part of the multi color!*
     |
     |  getColors(self, /)
     |      Get colors of colorway.
     |
     |  getName(self, /)
     |      Get name of colorway.
     |
     |  removeColor(...)
     |      Remove a multi color from colorway.
     |      color = The multi color to remove. *
     |
     |  setName(...)
     |      Set colorway name. Names must be unique!
     |      name = The requested name. *
     |
     |  updateColor(...)
     |      Update a multi color from colorway.
     |      multi = The multi color to update.
     |      sub = The sub color to activate. Must be part of the multi color!*
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class Env(builtins.object)
     |  Env encapsulates environment settings in a clear and consise way. Get an instance of the active environment using ||lux.getActiveEnvironment()||.
     |
     |  Methods defined here:
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getBackgroundColor(self, /)
     |      Get background color as an RGB tuple.
     |
     |  getBackplateImage(self, /)
     |      Get backplate image, if set.
     |
     |  getBrightness(self, /)
     |      Get environment brightness in the form of a float value.
     |
     |  getFlattenGround(self, /)
     |      Returns whether flattening of the ground is enabled or disabled.
     |
     |  getGroundReflections(self, /)
     |      Returns whether ground reflections are enabled or disabled.
     |
     |  getGroundShadows(self, /)
     |      Returns whether ground shadows are enabled or disabled.
     |
     |  getGroundShadowsColor(self, /)
     |      Get ground shadows color as an RGB tuple.
     |
     |  getGroundSize(self, /)
     |      Get environment ground size.
     |
     |  getHeight(self, /)
     |      Get environment height.
     |
     |  getLightingEnvironment(self, /)
     |      Get the environment image.
     |
     |  getName(self, /)
     |      Get environment name.
     |
     |  getOcclusionGroundShadows(self, /)
     |      Returns whether occlusion ground shadows are enabled or disabled.
     |
     |  getRotation(self, /)
     |      Get environment rotation.
     |
     |  getSize(self, /)
     |      Get environment size.
     |
     |  setBackgroundColor(...)
     |      Apply RGB color as the background color.
     |      color = RGB color tuple. *
     |
     |  setBackplateImage(...)
     |      Applies backplate image to the scene.
     |      path = Path to or base name of the backplate image. *
     |
     |  setBrightness(...)
     |      Set environment brightness.
     |      value = Brightness value to set in the form of a float. *
     |
     |  setFlattenGround(...)
     |      Enable or disable flattening of the ground.
     |      enable = Boolean value for enabling or disabling flattening of the ground. *
     |
     |  setGroundReflections(...)
     |      Enable or disable ground reflections.
     |      enable = Boolean value for enabling or disabling ground reflections. *
     |
     |  setGroundShadows(...)
     |      Enable or disable ground shadows.
     |      enable = Boolean value for enabling or disabling ground shadows. *
     |
     |  setGroundShadowsColor(...)
     |      Apply RGB color as the ground shadows color.
     |      color = RGB color tuple. *
     |
     |  setGroundSize(...)
     |      Set environment ground size.
     |      size = Environment ground size in the form of a number larger than zero (in meters). *
     |
     |  setHeight(...)
     |      Set environment height.
     |      height = Environment height in the form of a float value in [-0.5, 0.5]. *
     |
     |  setLightingEnvironment(...)
     |      Applies an image as the scene's lighting environment. When no path is specified then current lighting environment is used, which is useful when switching from backplate or color background to lighitng environment.
     |      path = Path to or base name of the environment image to apply. *
     |
     |  setOcclusionGroundShadows(...)
     |      Enable or disable occlusion ground shadows. It is only possible when ground shadows are enabled.
     |      enable = Boolean value for enabling or disabling occlusion ground shadows. *
     |
     |  setRotation(...)
     |      Set environment rotation.
     |      rotation = Environment rotation in the form of a float value in [0, 360[. *
     |
     |  setSize(...)
     |      Set environment size.
     |      size = Environment size in the form of a number value in meters. *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class ImageStyle(builtins.object)
     |  ImageStyle encapsulates image style settings in a clear and consise way. Get an instance of the active image style using ||lux.getActiveImageStyle()||.
     |
     |  Methods defined here:
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getBloom(self, /)
     |      Returns whether bloom is enabled or disabled for the image style.
     |
     |  getChromaticAberration(self, /)
     |      Returns whether chromatic aberration is enabled or disabled for the image style.
     |
     |  getColor(self, /)
     |      Returns whether color is enabled or disabled for the photographic image style.
     |
     |  getCurve(self, /)
     |      Returns whether curve is enabled or disabled for the photographic image style.
     |
     |  getDenoise(self, /)
     |      Returns whether denoise is enabled or disabled for the image style.
     |
     |  getKind(self, /)
     |      Get image style kind. Returns ||lux.IMAGE_STYLE_BASIC|| or ||lux.IMAGE_STYLE_PHOTOGRAPHIC||
     |
     |  getName(self, /)
     |      Get image style name.
     |
     |  getVignette(self, /)
     |      Returns whether vignette is enabled or disabled for the image style.
     |
     |  setBloom(...)
     |      Enable or disable bloom.
     |      enable = Boolean value for enabling or disabling bloom. *
     |
     |  setChromaticAberration(...)
     |      Enable or disable chromatic aberration.
     |      enable = Boolean value for enabling or disabling chromatic aberration. *
     |
     |  setColor(...)
     |      Enable or disable color for the photographic image style.
     |      enable = Boolean value for enabling or disabling color. *
     |
     |  setCurve(...)
     |      Enable or disable curve for the photographic image style.
     |      enable = Boolean value for enabling or disabling curve. *
     |
     |  setDenoise(...)
     |      Enable or disable denoise.
     |      enable = Boolean value for enabling or disabling denoise. *
     |
     |  setKind(...)
     |      Set image style kind.
     |      kind = Kind of image style: ||lux.IMAGE_STYLE_BASIC|| or ||lux.IMAGE_STYLE_PHOTOGRAPHIC||. *
     |
     |  setVignette(...)
     |      Enable or disable vignette.
     |      enable = Boolean value for enabling or disabling vignette. *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class MaterialGraph(builtins.object)
     |  MaterialGraph encapsulates a graph of material nodes that constitutes a material in the scene, and enables manipulation of material parameters, adding/removing material nodes, and associating them with input and output edges. Get a material graph by using ||lux.getMaterialGraph(name)||.
     |
     |  Methods defined here:
     |
     |  __eq__(self, value, /)
     |      Return self==value.
     |
     |  __ge__(self, value, /)
     |      Return self>=value.
     |
     |  __gt__(self, value, /)
     |      Return self>value.
     |
     |  __hash__(self, /)
     |      Return hash(self).
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __le__(self, value, /)
     |      Return self<=value.
     |
     |  __lt__(self, value, /)
     |      Return self<value.
     |
     |  __ne__(self, value, /)
     |      Return self!=value.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  executeGeometryNodes(self, /)
     |      Executes any pending geometry nodes related to the material of the graph.
     |
     |  getEdgeFromID(...)
     |      Get edge of material graph specified by edge ID.
     |      id = Edge ID. *
     |
     |  getMaterialName(self, /)
     |      Get graph's material name.
     |
     |  getMaterialNodes(self, /)
     |      Get list of material root nodes. For a multi-material, this is the individual sub-material roots. For a regular material, this is a list with a single item that is the same as getRoot().
     |
     |  getNodeFromID(...)
     |      Get node of material graph specified by node ID.
     |      id = Node ID. *
     |
     |  getNodes(self, /)
     |      Get list of all material nodes of the graph. The edges are considered irrelevant in this function.
     |
     |  getNodesFromType(...)
     |      Get nodes of material graph specified by node type.
     |      type = Node type. See `lux.SHADER_TYPE_..` for possibilities. *
     |
     |  getRoot(self, /)
     |      Get root node of material graph.
     |
     |  newEdge(...)
     |      Create new edge between two nodes for a specific parameter in the material graph.
     |      source = Node ID or lux.ShaderNode instance. *
     |      target = Node ID or lux.ShaderNode instance. *
     |      param = Parameter of target to attach source node to. *
     |
     |  newNode(...)
     |      Create new node in the material graph.
     |      type = Shader node type to create. See `lux.SHADER_TYPE_..` for possibilities. *
     |
     |  removeEdge(...)
     |      Remove edge from material graph.
     |      edge = Edge ID or lux.ShaderEdge instance to remove. *
     |
     |  removeNode(...)
     |      Remove node from material graph.
     |      node = Node ID or lux.ShaderNode instance to remove. *
     |
     |  setCurrentSubMaterial(...)
     |      Set sub-material to specified node.
     |      node = Node ID or lux.ShaderNode instance to set. *
     |
     |  setMultiMaterial(...)
     |      Controls multi-material features of material graph. If disabling a multi-material, the current active sub-material will become root of the material and other sub-materials will be removed.
     |      enable = Enable or disable. *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class MaterialMetadata(builtins.object)
     |  The MaterialMetadata exposes the functionality needed to edit CMF meta data for a material.
     |  Changes made to the metadata are only applied to library.
     |  Metadata fields of type ||lux.CMF_KIND_TEXT|| or ||lux.CMF_KIND_IMAGE|| can be edited through this class.
     |  A metadata field of the image type may be created or updated with a value containing a path-string to an image.
     |  Alternatively an instance of lux.ThumbnailRenderOptions can be passed as a value when creating/updating an image field.
     |  This will render a thumbnail for the field.
     |  Get a MaterialMetadata instance for a specific material by calling:
     |  ||lux.findMaterialMetadata(<material_name>)||.
     |  Save changes by passing an instance of this class to:
     |  ||lux.saveMaterialMetadata(<metadata_instance>)||
     |
     |  Methods defined here:
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  createField(...)
     |      Create a new metadata field for the material.
     |      name = A string key for the field to be created.
     |      value = New value for field.
     |      type = Specifies datatype of the field. Defaults to ||lux.CMF_KIND_TEXT||. Supports ||lux.CMF_KIND_IMAGE||.
     |
     |  deleteField(...)
     |      Delete metadata field.
     |      name = String key for the field.
     |
     |  getFieldNames(self, /)
     |      List all keys for the metedata Fields of this material.
     |
     |  readField(...)
     |      Get value of metadata field.
     |      Does not allow reading fields of type ||lux.CMF_KIND_IMAGE||name = name of field
     |
     |  updateField(...)
     |      Update value of metadata field.
     |      name = name of field.
     |      value = new value for field.
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class MultiMaterial(builtins.object)
     |  MultiMaterial encapsulates access and modification in a clear and consise way. Create a new multi-material using ||lux.createMultiMaterial()|| by giving a name of an existing material to base it off of. Or retrieve a multi-material instance via ||lux.getMultiMaterial()||. A multi-material can be applied to scene nodes by using its name, just like normal materials.
     |
     |  Methods defined here:
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getActiveMaterial(self, /)
     |      Gets the active sub material of the multi-material.
     |
     |  getName(self, /)
     |      Gets the name of the multi-material.
     |
     |  getSubMaterials(self, /)
     |      Gets the list of sub materials of the multi-material. The order matters.
     |
     |  setActiveMaterial(...)
     |      Set active sub material of multi-material.
     |      name = Name of sub material to activate. Must be one of the associated sub materia names! *
     |
     |  setName(...)
     |      Set multi-material name.
     |      name = Name of multi-material. *
     |
     |  setSubMaterials(...)
     |      Sets the list of sub materials of the multi-material. The order matters.
     |      mats = The list of materials. *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class RenderOptions(builtins.object)
     |  RenderOptions encapsulates render options in a clear and concise way. The options can be persisted as a dictionary using getDict() and fed to RenderOptions(dict=your_dict) when employing it.
     |
     |  The rendering mode can be found by the "render_mode" key of the dictionary. It can have three values: lux.RENDER_MODE_ADVANCED, lux.RENDER_MODE_TIME, or lux.RENDER_MODE_SAMPLES.
     |
     |  Get an instance of the current render options using ||lux.getRenderOptions()||.
     |
     |  Methods defined here:
     |
     |  __eq__(self, value, /)
     |      Return self==value.
     |
     |  __ge__(self, value, /)
     |      Return self>=value.
     |
     |  __gt__(self, value, /)
     |      Return self>value.
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __le__(self, value, /)
     |      Return self<=value.
     |
     |  __lt__(self, value, /)
     |      Return self<value.
     |
     |  __ne__(self, value, /)
     |      Return self!=value.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getDict(self, /)
     |      Get specified options as a dictionary. This can be useful to persist options and then supply to a lux.RenderOptions() constructor when needed to render something. Be wary of the version specified in the dictionary, key values will be converted to the latest version automatically.
     |
     |  setAddToQueue(...)
     |      Instead of rendering immediately then it will be added to the internal KeyShot queue, waiting for processing. Note that a copy of the scene will be saved to disk each time. Call ||lux.processQueue()|| to process the queue and render what has been added to it.
     |      add = Whether to add to queue or not. *
     |
     |  setAdvancedRendering(...)
     |      Render in advanced mode with specified samples.
     |      samples = The number of samples. *
     |
     |  setAntiAliasing(...)
     |      Set anti aliasing level.
     |      level = Value from 1 to 8. *
     |
     |  setBackgroundRendering(...)
     |      Render in external background process. Note that a background window will open and the call-site will return immediately!
     |      ext = Whether to render in background or not. *
     |
     |  setCausticsQuality(...)
     |      Set caustics quality.
     |      quality = Value from 0 to 10 (0 will disable it). *
     |
     |  setDofQuality(...)
     |      Set depth-of-field quality.
     |      quality = Value from 1 to 10. *
     |
     |  setGlobalIllumination(...)
     |      Set global illumination quality.
     |      quality = Quality from 0 to 5 (0 will disable it). *
     |
     |  setGlobalIlluminationCache(...)
     |      Set whether or not to use global illumination cache.
     |      enable = Use cache. *
     |
     |  setIndirectBounces(...)
     |      Set the number of indirect bounces.
     |      bounces = The number of indirect bounces. *
     |
     |  setMaxSamplesRendering(...)
     |      Render until max samples is reached.
     |      samples = Maximum samples. *
     |
     |  setMaxTimeRendering(...)
     |      Render the amount of time specified.
     |      time = Time in seconds (floating-point number). *
     |
     |  setOutputAlphaChannel(...)
     |      Set whether to have alpha channel in output image.
     |      enable = Use alpha channel or not. *
     |
     |  setOutputAmbientOcclusionPass(...)
     |      Output ambient occlusion pass separate to the result.
     |      enable = Output ambient occlusion pass. *
     |
     |  setOutputCausticsPass(...)
     |      Output caustics pass separate to the result.
     |      enable = Output caustics pass. *
     |
     |  setOutputClownPass(...)
     |      Output clown pass separate to the result.
     |      enable = Output clown pass. *
     |
     |  setOutputDepthPass(...)
     |      Output depth pass separate to the result.
     |      enable = Output depth pass. *
     |
     |  setOutputDiffusePass(...)
     |      Output diffuse pass separate to the result.
     |      enable = Output diffuse pass. *
     |
     |  setOutputDirectLightingPass(...)
     |      Output direct lighting pass separate to the result.
     |      enable = Output direct lighting pass. *
     |
     |  setOutputIndirectLightingPass(...)
     |      Output indirect lighting, or global illumination, pass separate to the result.
     |      enable = Output indirect lighting pass. *
     |
     |  setOutputLabelsPass(...)
     |      Output labels pass separate to the result.
     |      enable = Output labels pass. *
     |
     |  setOutputNormalsPass(...)
     |      Output normals pass separate to the result.
     |      enable = Output normals pass. *
     |
     |  setOutputRawPass(...)
     |      Output RAW pass separate to the result.
     |      enable = Output RAW pass. *
     |
     |  setOutputReflectionPass(...)
     |      Output reflection pass separate to the result.
     |      enable = Output reflection pass. *
     |
     |  setOutputRefractionPass(...)
     |      Output refraction pass separate to the result.
     |      enable = Output refraction pass. *
     |
     |  setOutputRenderLayers(...)
     |      Output render layers separate to the result
     |      enable = Output render layers. *
     |
     |  setOutputShadowPass(...)
     |      Output shadow pass separate to the result.
     |      enable = Output shadow pass. *
     |
     |  setPixelBlur(...)
     |      Set pixel blur.
     |      blur = Value from 1 to 3. *
     |
     |  setRayBounces(...)
     |      Set the number of ray bounces.
     |      bounces = The number of ray bounces. *
     |
     |  setRegion(...)
     |      Set render region to get subset of image.
     |      region = Tuple/list of (start x-axis, start y-axis, end x-axis, end y-axis). Use None to unset a region. *
     |
     |  setSendToNetwork(...)
     |      Instead of rendering locally it can be done using KeyShot Network Rendering.
     |      send = Whether to send to network or not. *
     |
     |  setShadowQuality(...)
     |      Set shadow quality.
     |      quality = Value from 1 to 10. *
     |
     |  setSharpShadows(...)
     |      Set whether to have sharp shadows or not.
     |      enable = Output sharp shadows. *
     |
     |  setSharperTextureFiltering(...)
     |      Set whether or not to preserve detail in textures when viewed at grazing angles.
     |      enable = Output sharper texture filtering. *
     |
     |  setThreads(...)
     |      Set the number of rendering threads. Zero threads means one thread per core.
     |      threads = The number of threads. *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.
     |
     |  ----------------------------------------------------------------------
     |  Data and other attributes defined here:
     |
     |  __hash__ = None

    class SceneNode(builtins.object)
     |  SceneNode encapsulates a node in the scene tree and enables for manipulation, such as hiding/showing, locking/unlocking, setting materials etc., and traversal of the tree. It provides a means for searching and accessing groups, objects and animations for global and local operations. Get an instance of the root of the scene tree using ||lux.getSceneTree()||.
     |
     |  Methods defined here:
     |
     |  __eq__(self, value, /)
     |      Return self==value.
     |
     |  __ge__(self, value, /)
     |      Return self>=value.
     |
     |  __gt__(self, value, /)
     |      Return self>value.
     |
     |  __hash__(self, /)
     |      Return hash(self).
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __le__(self, value, /)
     |      Return self<=value.
     |
     |  __lt__(self, value, /)
     |      Return self<value.
     |
     |  __ne__(self, value, /)
     |      Return self!=value.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  applyTransform(...)
     |      Apply a transformation (luxmath.Matrix) to the node and its children.
     |      For example, to scale the node to 1/10 of the size:
     |        T = luxmath.Matrix().makeIdentity().scale(0.1)
     |        node.applyTransform(T)
     |      Where 'node' is your lux.SceneNode.
     |      Or move an object to absolute position (1, 2, 3):
     |        T = luxmath.Matrix().makeIdentity().translate(luxmath.Vector((1, 2, 3)))
     |        node.applyTransform(T, absolute = True)
     |
     |      trans = The transformation (luxmath.Matrix) to apply. *
     |      absolute = Whether to make an absolute transformation instead of a relative one. Must be an object node for absolute transform. (default = False)
     |
     |  centerAndFit(self, /)
     |      Centers and fits the node.
     |
     |  delete(self, /)
     |      Delete node.
     |
     |  deselect(self, /)
     |      Visually deselects node in the scene.
     |
     |  dump(self, /)
     |      Returns a string representation of the node and its children.
     |
     |  duplicate(...)
     |      Duplicate current node and subtree.
     |      amount = The amount of duplicates to create (default = 1).
     |      linkMats = Whether to link materials or not (default = false).
     |
     |  find(...)
     |      Find nodes in the subtree of this node by searching part names and material names. If no names or materials are given then it will find everything.
     |      name = Part name to search for (string/tuple/list).
     |      mat = Material name to search for (string/tuple/list).
     |      all = Match all part names or all material names (default = false).
     |      types = Filter results to match types (int/tuple/list) which can be the following the values: lux.NODE_TYPE_GROUP, lux.NODE_TYPE_OBJECT, lux.NODE_TYPE_ANIMATION, lux.NODE_TYPE_MODEL_SET, lux.NODE_TYPE_MODEL and lux.NODE_TYPE_CAMERA default = all types).
     |      depth = The amount of levels to go down the tree. A value of 1 means to only match the direct children of this node etc. (default = -1 = all)
     |      deleted = Whether or not to include deleted nodes. (default = False)
     |
     |  getBoundingBox(...)
     |      Get bounding box of node as a tuple of two vectors: min and max.
     |      world = Whether to be in world space or not (default = false).
     |
     |  getCenter(...)
     |      Get the center of this node.
     |      world = Whether to be in world space or not (default = false).
     |
     |  getChildren(self, /)
     |      Get children of group.
     |
     |  getDeleted(self, /)
     |      Get deleted nodes of a group (recursive).
     |
     |  getHidden(self, /)
     |      Get hidden nodes of a group (recursive).
     |
     |  getID(self, /)
     |      Get node ID.
     |
     |  getKind(self, /)
     |      Get node kind. Can be one of the following values: lux.NODE_TYPE_GROUP, lux.NODE_TYPE_OBJECT, lux.NODE_TYPE_ANIMATION, lux.NODE_TYPE_MODEL_SET, lux.NODE_TYPE_MODEL or lux.NODE_TYPE_CAMERA.
     |
     |  getLocked(self, /)
     |      Get locked nodes of a group (recursive).
     |
     |  getMaterial(self, /)
     |      Get material of a node.
     |
     |  getMetadata(self, /)
     |      Get metadata for this node as a dictionary.
     |
     |  getName(self, /)
     |      Get node name.
     |
     |  getParent(self, /)
     |      Get parent node of this node.
     |
     |  getPath(...)
     |      Get path from root to this node as a tuple of lux.SceneNode objects.
     |      text = Whether to return the names instead of lux.SceneNode objects (default = false).
     |
     |  getRenderLayer(self, /)
     |      Get render layer for associated node, if any.
     |
     |  getSelected(self, /)
     |      Get selected nodes of a group (recursive).
     |
     |  getTransform(...)
     |      Get the transformation matrix of this node.
     |      world = Whether to be in world space or not (default = false).
     |
     |  hide(self, /)
     |      Hide node.
     |
     |  isAnimation(self, /)
     |      Check if node is an animation.
     |
     |  isCamera(self, /)
     |      Check if node is a camera.
     |
     |  isDeleted(self, /)
     |      Check if node is deleted.
     |
     |  isDescendantOf(...)
     |      Checks if this node is a descendant of the input group node.
     |      group = Group node to check sub-tree of. *
     |
     |  isGroup(self, /)
     |      Check if node is a group.
     |
     |  isHidden(self, /)
     |      Check if node is hidden.
     |
     |  isLocked(self, /)
     |      Check if node is locked.
     |
     |  isModel(self, /)
     |      Check if node is a model (direct child of a model set).
     |
     |  isModelSet(self, /)
     |      Check if node is a model set.
     |
     |  isObject(self, /)
     |      Check if node is an object.
     |
     |  isSelected(self, /)
     |      Check if node is selected in the scene.
     |
     |  lock(self, /)
     |      Lock node.
     |
     |  moveToGroup(...)
     |      Move this node to another group node. Note: This changes the scene tree.
     |      group = Group node to move this node to. *
     |
     |  select(self, /)
     |      Visually selects node in the scene.
     |
     |  setMaterial(...)
     |      Set material of a node. If applying to a group then it will apply to all sub nodes.
     |      mat = The name of the material or multi-material to apply. It can also be an instance of ||lux.MultiMaterial||. *
     |      link = Whether to link to the material or create a duplicate. (default = False)
     |
     |  setName(...)
     |      Set name of node.
     |      name = New name of node. *
     |
     |  setRenderLayer(...)
     |      Associate node with render layer, creating it if name is non-existent. Current render layer will be unset if name is unspecified or empty.
     |      name = Render layer name. (See available ones with lux.getRenderLayers())
     |
     |  show(self, /)
     |      Show node if hidden.
     |
     |  snapToGround(self, /)
     |      Snaps node to ground plane.
     |
     |  undelete(self, /)
     |      Undelete node.
     |
     |  unlock(self, /)
     |      Unlock node.
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class ShaderEdge(builtins.object)
     |  ShaderEdge encapsulates a shader edge from a source shader node to a target shader node as part of a material graph. Get a shader edge via a shader node from a material graph instance.
     |
     |  Methods defined here:
     |
     |  __eq__(self, value, /)
     |      Return self==value.
     |
     |  __ge__(self, value, /)
     |      Return self>=value.
     |
     |  __gt__(self, value, /)
     |      Return self>value.
     |
     |  __hash__(self, /)
     |      Return hash(self).
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __le__(self, value, /)
     |      Return self<=value.
     |
     |  __lt__(self, value, /)
     |      Return self<value.
     |
     |  __ne__(self, value, /)
     |      Return self!=value.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getID(self, /)
     |      Get shader edge's ID.
     |
     |  getSourceNode(self, /)
     |      Get source node of shader edge.
     |
     |  getTargetNode(self, /)
     |      Get target node of shader edge.
     |
     |  isEnabled(self, /)
     |      Checks if shader edge is enabled.
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class ShaderNode(builtins.object)
     |  ShaderNode encapsulates a shader node as part of a material graph, and enables manipulation of material parameters. Get a shader node via a material graph instance.
     |
     |  Methods defined here:
     |
     |  __eq__(self, value, /)
     |      Return self==value.
     |
     |  __ge__(self, value, /)
     |      Return self>=value.
     |
     |  __gt__(self, value, /)
     |      Return self>value.
     |
     |  __hash__(self, /)
     |      Return hash(self).
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __le__(self, value, /)
     |      Return self<=value.
     |
     |  __lt__(self, value, /)
     |      Return self<value.
     |
     |  __ne__(self, value, /)
     |      Return self!=value.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getID(self, /)
     |      Get shader node's ID.
     |
     |  getInputEdge(...)
     |      Get input edge with specified parameter name.
     |      parameter = Name of parameter. *
     |
     |  getInputEdges(self, /)
     |      Get all input edges to this shader node.
     |
     |  getName(self, /)
     |      Get shader node's name.
     |
     |  getOutputEdges(self, /)
     |      Get all output edges from this shader node.
     |
     |  getParameter(...)
     |      Get parameter with specific name of this shader node.
     |      name = Name of parameter. *
     |
     |  getParameters(self, /)
     |      Get all parameters of this shader node.
     |
     |  getType(self, /)
     |      Get shader node's type consisting of a shader type name and human-friendly name.
     |
     |  setName(...)
     |      Set shader node's name.
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class ShaderParameter(builtins.object)
     |  ShaderParameter encapsulates a parameter of a shader node as part of a material graph. Get a shader parameter via a shader node instance.
     |
     |  Methods defined here:
     |
     |  __hash__(self, /)
     |      Return hash(self).
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  getColor(self, /)
     |      Get concrete value of shader parameter. Cannot be called on pure parameters.
     |
     |  getDisplayName(self, /)
     |      Get display name of shader parameter.
     |
     |  getName(self, /)
     |      Get name of shader parameter.
     |
     |  getType(self, /)
     |      Get type of shader parameter. All supported types are found as `lux.PARAMETER_TYPE_...`.
     |
     |  getValue(self, /)
     |      Get concrete value of shader parameter. Cannot be called on pure parameters.
     |
     |  isPure(self, /)
     |      Checks if shader parameter is pure, i.e. has no concrete value. Pure parameters cannot get/set concrete values on them!
     |
     |  setValue(...)
     |      Set concrete value of shader parameter. Cannot be called on pure parameters.
     |      value = The supported input types depend on the shader parameter type. *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class Studio(builtins.object)
     |  Studio encapsulates studio settings in a clear and consise way.
     |
     |  Methods defined here:
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  __repr__(self, /)
     |      Return repr(self).
     |
     |  __str__(self, /)
     |      Return str(self).
     |
     |  enableMultiMaterials(...)
     |      Enable or disable multi materials on the studio.
     |      enable = Boolean value for enabling or disabling multi materials. (default = True)
     |
     |  getCamera(self, /)
     |      Get studio camera (name)
     |
     |  getEnvironment(self, /)
     |      Set studio environment in the form of its name.
     |
     |  getImageStyle(self, /)
     |      Set studio image style in the form of its name.
     |
     |  getModelSets(self, /)
     |      Get studio model sets. It returns a list of model set names.
     |
     |  getMultiMaterials(self, /)
     |      Get studio multi materials. Returns a list of (MaterialName, ActiveSubMaterialName) tuples for each multi material in the studio.
     |
     |  getName(self, /)
     |      Get studio name.
     |
     |  isMultiMaterialsEnabled(self, /)
     |      Returns whether multi materials are enabled for the studio.
     |
     |  setCamera(...)
     |      Set studio camera.
     |      name = The camera in the form of its name or `None` to disable. *
     |
     |  setEnvironment(...)
     |      Set studio environment.
     |      name = The environment in form of its name or `None` to disable. *
     |
     |  setImageStyle(...)
     |      Set studio Image Style.
     |      name = The image style in form of its name or `None` to disable. *
     |
     |  setModelSets(...)
     |      Set studio modelsets.
     |      names = A List of model sets (specified by a list of model set names) or `None` to disable. *
     |
     |  updateMultiMaterial(...)
     |      Make the submaterial active for the given multimaterial in the studio.
     |      multimaterial = The name of a multimaterial in the studio *
     |      submaterial = The name of the submaterial to activate *
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

    class ThumbnailRenderOptions(builtins.object)
     |  Encapsulates settings for rendering material thumbnails.
     |  Can be passed as value parameter for ||.update()|| or ||.create()|| on a metadata instance retrieved with ||lux.findMaterialMetadata()||
     |  Constructor expects a model-ID as a parameter. A model id dictates which model is used for the render.
     |  Accepted model-IDs are:
     |  lux.MODEL_ID_MATERIAL_DISC_25_MM
     |  lux.MODEL_ID_MATERIAL_DISC_100_MM
     |  lux.MODEL_ID_MATERIAL_DISC_1_M
     |  lux.MODEL_ID_MATERIAL_DISC_TOON_100_MM
     |  lux.MODEL_ID_CLOTH_DRAPE
     |  lux.MODEL_ID_LIQUID_GLASS
     |  lux.MODEL_ID_CRYSTAL
     |  lux.MODEL_ID_SPHERE_CUTAWAY_100_MM
     |  lux.MODEL_ID_LUXION_SPHERE
     |  If no model ID is passed as a constructor parameter, a defualt model will be used for the thumbnail render.
     |
     |  Methods defined here:
     |
     |  __init__(self, /, *args, **kwargs)
     |      Initialize self.  See help(type(self)) for accurate signature.
     |
     |  ----------------------------------------------------------------------
     |  Static methods defined here:
     |
     |  __new__(*args, **kwargs)
     |      Create and return a new object.  See help(type) for accurate signature.

