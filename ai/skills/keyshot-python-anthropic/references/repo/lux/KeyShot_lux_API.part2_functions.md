<!-- KeyShot_lux_API.md part 2 of 3: FUNCTIONS (156 module-level functions), source lines 1170-1945. Index: KeyShot_lux_API.md -->
<!-- Verbatim below this header. Dropping the first 3 lines of parts 1-3 and joining them in order rebuilds the capture byte for byte (sha256 35d85e275ec37da647eb8656ccc1180065dec3c8dc6200a78de6bd52d7f4b0e3). -->

FUNCTIONS
    applyMaterialMapping(...)
        Applies a material mapping.
        dict = Dictionary of object IDs to material names. *
        link = Whether to link to the material or create a duplicate. (default = False)

    clearGeometry(...)
        Clears all geometry in the scene.
        ask = Whether to ask to clear or not (default = false, only in GUI mode).

    createAnimation(...)
        Create a new animation and attach it to the given scene node.
        node = The ||lux.SceneNode|| to attach the animation to. *
        type = Animation type string (e.g. ||lux.ANIMATION_TYPE_TURNTABLE||). Use one of the ||lux.ANIMATION_TYPE_*|| constants. *
        name = Optional name for the animation. Auto-generated if omitted.

    createColorway(...)
        Create a new colorway in the scene
        name = Name of color. Must be unique!*

    createMultiMaterial(...)
        Create a multi-material based on an existing material.
        name = Name of new multi-material. *
        mat = Name of existing material to clone from. Can be a string or list of strings (first item of the list will be used to clone from). *

    createSceneColor(...)
        Create a new color in the scene
        name = Name of color. Must be unique!
        multi = Set to create multi color*

    createSceneMaterial(...)
        Creates a new scene material (diffuse).
        name = Name of material to create. *

    deleteColorway(...)
        Delete a colorway in the scene
        colorway = Colorway to delete. Either object or name. *

    deleteMaterial(...)
        Deletes material from KeyShot context. Note: It is required that resource libraries are loaded once per session - the operation blocks while loading.
        name = Name of material to delete. *

    dumpTree(...)
        Dumps the scene tree as a JSON string.

    enablePerformanceMode(...)
        Enable or disable performance rendering mode.
        enable = Whether to enable or not. (default = true)

    encodeVideo(...)
        Encodes a video from frames of a folder.
        folder = Folder to encode video frames from. *
        frameFiles = Name of the frame files. The extension dictates the image format (can be jpg/jpeg, png, exr, or tif/tiff). *
        videoName = Name of the video file, if any. The extension dictates the video format (can be mp4, mov, avi, or flv). *
        fps = Frames per second. Relates to the number of frames available! *
        firstFrame = Frame to start encoding from (defaults to scene settings).
        lastFrame = Frame to end encoding at (defaults to scene settings).
        keepFrames = Whether to keep the frames after encoding (default = true)
        opts = Options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||).

    exportFile(...)
        Export scene to a file of specified format.
        path = Path to export file to. *
        format = Export format can be one of the following values: lux.EXPORT_OBJ, lux.EXPORT_FBX, lux.EXPORT_GLTF (will be saved as GLB if the file extension is '.glb'), lux.EXPORT_STL, lux.EXPORT_3MF, lux.EXPORT_USD. *
        mode = Optional texture mode dictionary to provide additional information. The dictionary has the following form:
          {"mode": mode}
        where mode can be one of the following values: lux.EXPORT_SINGLE_COLOR (STL), lux.EXPORT_VERTEX_COLOR (STL), lux.EXPORT_BAKING (GLTF, THREEMF, USD). Some modes can take additional options:
          {"mode": lux.EXPORT_VERTEX_COLOR,
           "sub_div": sub_div,
           "stop_criteria": stop_criteria,
           "poly_count": poly_count,
           "edge_length": edge_length}
        where sub_div can be either lux.EXPORT_SUB_DIV_NORMAL or lux.EXPORT_SUB_DIV_ADAPTIVE, and stop_criteria can be lux.EXPORT_SUB_DIV_POLYCOUNT or lux.EXPORT_SUB_DIV_EDGE_LENGTH.
          {"mode": lux.EXPORT_BAKING,
           "dpi": dpi,
           "max_resolution": Maximum allowed texture resolution (only GLTF/B and USD),
           "num_samples": number_of_samples,
           "occlusion": include_ambient_occlusion_boolean,
           "draco_compression": Compress using Draco (only GLTF/B),
           "preferred_output": Prefer textures or geometry shaders when parts have both
           "keep_uvs": Use original UVs if possible,
           "include_cameras": Include cameras in export. Default True (only GLTF/B),
           "clay_materials": Skip baking and export all materials with a clay look (only GLTF/B)}
        where preferred_output can be either lux.EXPORT_OUTPUT_TEXTURES or lux.EXPORT_OUTPUT_GEOMETRY_SHADERS. This turns off/on using geometry nodes in GLTF/B exports.
        The dpi field is optional. With dpi specified texture quality in baking is calculated from dpi and is clamped by max_resolution. If dpi is not specified maximum resolution will be
        used on the biggest part and others will get an adaptive resolution based on that and the part size.

    findMaterialMetadata(...)
        Retrieve an object with the ability to access/modify metadata for a specific material in the material library.
        name = Name of material. *

    getActiveConfiguration(...)
        Returns a dict of the current active configuration.

    getActiveEnvironment()
        Get active environment instance for manipulating and retrieving information.

    getActiveImageStyle()
        Get active image style instance for manipulating and retrieving information.

    getActiveStudio(...)
        Get active studio of the scene. Yields name or instance.
        instance = Return ||lux.Studio|| instance instead of name. (default = False)

    getAnimationFrame(...)
        Returns the current animation frame.

    getAnimationInfo(...)
        Returns information about the animation; the duration in seconds, and the amount of frames.

    getAnimationTime(...)
        Returns the current animation time in seconds.

    getAnimations(...)
        Return a list of all ||lux.Animation|| objects in the scene.
        node = Optional ||lux.SceneNode|| to restrict results to direct animation children of that node. Returns all animations in the scene when omitted.

    getBrowserDialog(...)
        Deprecated and unsupported.
        Show browser dialog. Specify either URL or HTML contents.
        url = URL to load inside browser dialog (use 'file:///' to load local files).
        html = HTML contents to load inside browser dialog.
        result = Lambda expression or function to evaluate when "lux.yieldResult(..)" is called in JavaScript on the page inside the browser dialog. It will be invoked with the result dictionary (JS Object) as parameter. Note that the earliest time to use the function in JS is when the page is loaded, i.e. the 'load' event, and up to 500ms later. The functionality is automatically loaded onto the page. (default = None)
        init = Dictionary of data to initialize the "lux.initData" with in JavaScript of the browser dialog. (default = None)

    getCamera(...)
        Retrieves the currently active camera of the scene.

    getCameraDirection(...)
        Gets the direction of the active camera of the scene.

    getCameraDistance(...)
        Get distance from active camera to pivot/look-at point.

    getCameraFieldOfView()
        Gets the field of view of the active camera of the scene.

    getCameraFocalLength()
        Gets the focal length of the active camera of the scene.

    getCameraLens()
        Get lens information of active camera of the scene as a dictionary.
        The "lens" value will be one of lux.CAMERA_TYPE_ORTHOGRAPHIC, lux.CAMERA_TYPE_PERSPECTIVE,
        lux.CAMERA_TYPE_SHIFT, lux.CAMERA_TYPE_PANORAMA, or lux.CAMERA_TYPE_PERSPECTIVE_STEREO.
        The values "fov" and "perspective" are only included for perspective and shift cameras.
        The values "vertical_shift" and "horizontal_shift" are only included for shift cameras.
        The "mode" value is only included for panoramic cameras and will be either
        lux.PANORAMA_TYPE_SPHERICAL or lux.PANORAMA_TYPE_CUBEMAP.

    getCameraLookAt(...)
        Gets the look-at point of the active camera of the scene.

    getCameraPivot(...)
        Gets the pivot point of the active camera of the scene.

    getCameraPosition(...)
        Gets the position of the active camera of the scene.

    getCameraUp(...)
        Gets the up vector of the active camera of the scene.

    getCameras(...)
        Retrieves the cameras of the scene.

    getColorway(...)
        Get lux.Colorway object representing the colorway denoted by the colorway name.
        colorway = Colorway to access. Either object or name. *

    getColorways()
        Gets colorways of the scene.

    getEnvironments()
        Get list of environents of the scene.

    getExternalFiles(...)
        Returns a list of all external files needed by the current scene.

    getImageStyles()
        Get list of image styles of the scene.

    getImportOptions(...)
        Returns import options in a dictionary:
         accurate_tessellation: Use alternative tessellation method when available.
         adjust_camera_look_at: Adjust active camera to look at the imported geometry.
         adjust_environment: Adjust environment sphere to fit the imported geometry.
         camera_import: Import cameras if able.
         center_geometry: Center newly added geometry in the scene.
         snap_to_ground: Snap newly imported geometry to the ground plane.
         compute_normals: Compute normals during import, if the format allows.
         geometry_units: The unit of the imported scene, if not automatically detected. Supply as conversion factor from meters, e.g. cm = 100, feet = 3.2808399, etc.
         include_nurbs: Include NURBS data.
         import_type: How to import to scene. Add to scene = 0, Update active geometry = 1, Clear and  import to new scene = 2.
         merge_groups: Apply some post import merging to identically named groups.
         merge_objects: Apply some post import merging to identically named objects.
         retain_materials: Apply material changes to the active model to the imported model.
         separate_materials: Ensure that materials are not linked across parts.
         separate_parts: Prevent objects from being merged during import. Certain formats only.
         tessellation_quality: Tessellation quality from 0.0 to 1.0. Higher values should yield more triangles.
         up_vector: Up vector of the source program. x = 0, y = 1, z = 2, -x = 3, -y = 4, -z = 5
         frame: Import a specific animation frame, if able.
         import_animation: enables animation for glTF import. Set to False to import the model without animations. Default is True.
         mayaForceVersion: Maya file import depends on a local Maya installation. This option forces the importer to use a specific version. Should be a string representing the year release, e.g. "2013".
         group_by: For importers with multiple grouping options. Group by Layer = 0, Group by Shader = 1, Group by Object = 2.
         model_set_import_to: Which model set to import to. All = 0, Active = 1, Selected = 2, New = 3
        selected_model_set_ids = List of ids of model sets to import to when model_set_import == 2. Get model set id with GetId() on a lux.SceneNode.
        ext = File extension to get specific options.
        getDefaults = Whether to get KeyShot defaults or user settings from a previous import (default = false).
        inclusion_options = A bitwise collection of flags determining which features to import. 0 = Nothing, 1 = Geometry, 2 = Cameras, 4 = Environments, 8 = Image Styles, 16 = Studios. To include geometry and cameras set to 3 (since 1 + 2 = 3). Set to 31 for all features.
        instanceNames = Use instance-level naming for NX and Catia based formats.
        metadata = Import metadata where available.

    getInputDialog(...)
        Show dialog according to the arguments provided and return the results. It returns None if cancelled.

        For example, to show a dialog asking a string, an integer between 10 and 50 that has default value 42, and an item of [1, 2, 3]:
            values = [("string", lux.DIALOG_TEXT, "Input string:", "hello"),
                      ("int", lux.DIALOG_INTEGER, "Input int:", 42, (10, 50)),
                      (lux.DIALOG_LABEL, "Freestanding label text."),
                      ("item", lux.DIALOG_ITEM, "Select item:", 2, [1, 2, 3])]
            opts = lux.getInputDialog(title = "This is the title", values = values)
        The returned options, with default values, would be:
            {"string": "hello", "int": 42, "item": [1, "2"]}

        Another trick is using a lambda when clicking "Apply" so the dialog does not need to close every time, and it gets a more interactive feel.
            values = [("string", lux.DIALOG_TEXT, "Text:", "test")]
            lux.getInputDialog(title = "Testing Apply", values = values,
                               apply = lambda res: print(res))
        In this case it means that whenever "Apply" is clicked the result will be printed to console.

        title = Title of the dialog. *

        desc = Description of dialog. (default = None)

        values = The values of the dialog to build and show. It expects a list of tuples, one tuple for each control. The tuple must contain four or five values depending on the type: key, type, label, and default value, with the additional constraints value in some cases. The key is a string, the label is a string, the type can be one of the following values: lux.DIALOG_TEXT, lux.DIALOG_INTEGER, lux.DIALOG_DOUBLE, lux.DIALOG_ITEM, lux.DIALOG_CHECK, lux.DIALOG_FILE, lux.DIALOG_FOLDER, or lux.DIALOG_LABEL. If the type is lux.DIALOG_INTEGER or lux.DIALOG_DOUBLE then the extra constraints value must be present in the tuple, which is a tuple of minimum and maximum value, and if the type is lux.DIALOG_ITEM then the extra argument must be a list of items to select from. As a special case, if the type is lux.DIALOG_LABEL then the tuple size must be two and the second value must be a string (if the string contains only dashes then it becomes a horizontal divider). *

        id = Special ID to enable persisting values and when reopening. If given then clicking OK will remember the values so that if the ID is used again then the values will be the default values. Make sure that the ID is unique enough so other scripts won't use it by accident. (default = None)

        apply = Lambda expression or function to evaluate when "Apply" is clicked in the dialog. It will be invoked with the result dictionary as parameter. The dialog will not close when "Apply" is clicked. (default = None)

    getInputDouble(...)
        Show dialog to input a double.
        title = Title of the dialog (default = "Enter double").
        label = Label of the dialog (default = "Enter double:").
        value = Initial value (default = 0).
        min = Minimum value (default = -2147483647).
        max = Maximum value (default = 2147483647).
        decimal = Maximum number of decimal places (default = 1).

    getInputFile(...)
        Show dialog to select file(s) from the file system.
        multiple = If multiple files can be selected (default = false).
        title = Title of the dialog (default = "Select file(s)").
        folder = The folder to show initially (default = home folder).
        filter = Filter of files to allow selection from (default = none). An example could be "*.obj *.bip" for all OBJs and BIPs.

    getInputFolder(...)
        Show dialog to select a folder from the file system.
        title = Title of the dialog (default = "Select folder").
        folder = The folder to show initially (default = home folder).

    getInputInt(...)
        Show dialog to input an integer.
        title = Title of the dialog (default = "Enter integer").
        label = Label of the dialog (default = "Enter integer:").
        value = Initial value (default = 0).
        min = Minimum value (default = -2147483647).
        max = Maximum value (default = 2147483647).
        step = Stepping amount (default = 1).

    getInputItem(...)
        Show dialog to select an item from a list/tuple of items.
        items = List/tuple of items to choose from. *
        title = Title of the dialog (default = "Select item").
        label = Label of the dialog (default = "Select item:").
        current = Index of initial item (default = 0).
        editable = If editable or not (default = true).

    getInputText(...)
        Show dialog to input a string.
        title = Title of the dialog (default = "Enter text").
        label = Label of the dialog (default = "Enter text:").
        value = Initial value (default = empty string).

    getKeepAspectRatio()
        Yield whether aspect ratio is being kept.

    getKeyShotDisplayVersion(...)
        Returns the KeyShot display version as a (major, minor) tuple.

    getKeyShotFolder(...)
        Returns the path to the specified KeyShot folder.
        type = Type of folder to retrieve can be lux.FOLDER_ANIMATIONS, lux.FOLDER_BACKPLATES, lux.FOLDER_COLORS, lux.FOLDER_CONFIG_ROOT, lux.FOLDER_DOWNLOADS, lux.FOLDER_ENVIRONMENTS, lux.FOLDER_EXTERNAL_PLUGIN, lux.FOLDER_FAVORITES, lux.FOLDER_MATERIALS, lux.FOLDER_MATERIAL_TEMPLATES, lux.FOLDER_MODELS, lux.FOLDER_RESOURCE_ROOT, lux.FOLDER_SCENES, lux.FOLDER_SCREENSHOTS, lux.FOLDER_SCRIPTS, or lux.FOLDER_TEXTURES. *

    getKeyShotVersion(...)
        Returns the KeyShot version as a (major, minor, patch, build) tuple.

    getLibraryBackplates(...)
        Gets all backplates of the library. Note: It is required that resource libraries are loaded once per session - the operation blocks while loading.
        filter = Filter by relative path in library, e.g. 'Backplates/Outdoor'.

    getLibraryColors(...)
        Gets all colors of the library. Note: It is required that resource libraries are loaded once per session - the operation blocks while loading.
        filter = Filter by relative path or name, e.g. 'RAL Colours'.

    getLibraryEnvironments(...)
        Gets all environments of the library. Note: It is required that resource libraries are loaded once per session - the operation blocks while loading.
        filter = Filter by relative path in library, e.g. 'Environments/Studio/Basic'.

    getLibraryMaterials(...)
        Gets all materials of the library. Note: It is required that resource libraries are loaded once per session - the operation blocks while loading.
        filter = Filter by relative path in library, e.g. 'Materials/Metal/Titanium'.

    getLibraryTextures(...)
        Gets all textures of the library. Note: It is required that resource libraries are loaded once per session - the operation blocks while loading.
        filter = Filter by relative path in library, e.g. 'Textures/Wood'.

    getLightingPreset(...)
        Get currently used lighting preset.

    getLightingPresets(...)
        Get list of lighting presets, both default and custom ones.

    getLockResolution()
        Yield whether resolution is locked.

    getMaterialGraph(...)
        Get lux.MaterialGraph object representing the material graph denoted by the material name.
        name = Material name to access. *

    getMaterialMapping(...)
        Gets material mapping: object ID -> material name.

    getMaterialTemplates()
        Gets material template names.

    getMessageBox(...)
        Show message box.
        msg = Descriptive text of message box. *
        title = Title of message box. Note that it doesn't show on macOS. (default is empty).
        type = Type of message box: lux.MESSAGE_BOX_INFO, lux.MESSAGE_BOX_WARNING, lux.MESSAGE_BOX_CRITICAL (default = lux.MESSAGE_BOX_INFO).

    getMetaData(...)
        Get meta data of scene.
        format = Format of meta data can be lux.META_DATA_SIMPLE (simple format .meta) or lux.META_DATA_XMP (XML). (default = XMP)

    getModelSets(...)
        Returns the list of active model sets.

    getMultiMaterial(...)
        Get multi-material instanced from material name.
        name = Name of multi-material. *

    getNodeAnimations(...)
        Return a list of ||lux.Animation|| objects that are direct children of the given scene node.
        node = The ||lux.SceneNode|| whose animation children to return. *

    getOS(...)
        Returns the OS version string.

    getObjectMaterial(...)
        Gets the material applied to the object(s).
        obj = Object ID or list of IDs. *

    getObjects(...)
        Gets the object IDs of the scene.

    getRenderEngine()
        Get render engine currently in use.

    getRenderLayers(...)
        Returns a list of render layers in the current scene.

    getRenderOptions(...)
        Returns render options as a lux.RenderOptions object. If defaults is set then it will return the internal defaults, otherwise it's the values as they appear in the render dialog.
        defaults = Return defaults or not (default = false).

    getSceneColor(...)
        Get lux.ColorParameter object representing the color denoted by the color name.
        name = Color name to access.
        multi = get color or multicolor*

    getSceneColors()
        Gets currently used colors and multi colors of the scene.

    getSceneInfo(...)
        Returns information about the scene in a dict: name, file name, unit/meter scale and number of triangles, objects, nurbs, curves, scene width/height, and rendering width/height.

    getSceneMaterials()
        Gets currently used materials of the scene.

    getSceneTree(...)
        Get lux.SceneNode object representing the root of the scene tree.

    getSphericalCamera(...)
        Get spherical information in degrees of active camera as a list: azimuth, inclination, and
        twist.

    getStudio(...)
        Returns a studio object that can be used to modified the studio based on a studio name.
        name = Name of studio. *

    getStudios(...)
        Get studios of the scene. Yields names or instances.
        instances = Return ||lux.Studio|| instances instead of names. (default = False)

    getSystemInfo(...)
        Returns information about the system as a dictionary.

    hasContents(...)
        Determine if there is any content in the scene.

    importFile(...)
        Imports a file.
        path = File path to import. *
        showOpts = Show options dialog (default = false, only in GUI mode).
        dontAsk = Whether or not to suppress blocking dialogs while script is running, e.g. save scene (default = true, only in GUI mode).
        opts = Options specified as a dictionary (see ||lux.getImportOptions()||).

    importMaterials(...)
        Imports materials from a MTL or KMP file into material library. Note: It is required that resource libraries are loaded once per session - the operation blocks while loading.
        file = MTL/KMP file path to import materials from. *
        folder = The existing sub material library folder to add the materials to, i.e. 'Glass/Basic' (default = '.', which is the root materials folder).

    isCameraUnsaved(...)
        Checks if current camera has unsaved changes.

    isHeadless()
        Returns whether KeyShot is running in headless or GUI mode.

    isPaused(...)
        Checks if renderer is paused.

    isPerformanceModeEnabled(...)
        Checks if performance rendering mode is enabled.

    isSceneChanged(...)
        Checks if scene has been changed.

    isUndoEnabled(...)
        Check whether undo/redo stack is enabled.

    loadMaterials(...)
        Loads materials from MTL file as in-project materials, i.e. they will not show up in the material library visually.
        file = MTL File path to load materials from. *

    newCamera(...)
        Creates a new camera and makes it active. If not creating unique name and the name exists then it returns false.
        name = The name of the camera to create. *
        unique = Whether to create a unique name using numbers at the end (default = false)

    newEnvironment(...)
        Create a new environment.
        name = The name of the new environment to create. *
        activate = Whether or not to activate the new environment. (default = True)
        clone = Whether or not to clone the current environment. (default = True)

    newImageStyle(...)
        Create a new image style.
        name = The name of the new image style to create. *
        kind = Kind of image style: lux.IMAGE_STYLE_BASIC or lux.IMAGE_STYLE_PHOTOGRAPHIC. (default = lux.IMAGE_STYLE_BASIC)
        activate = Whether or not to activate the new image style. (default = True)

    newModelSet(...)
        Create a new model set.
        name = The name of the new model set to create. *

    newScene(...)
        Clears the scene.
        dontAsk = Whether or not to suppress blocking dialogs while script is running, e.g. save scene (default = true, only in GUI mode).

    newStudio(...)
        Create a new studio.
        name = Name of studio. *

    openFile(...)
        Opens or imports a file. KSP files will be imported into the KeyShot resources folder.
        path = File path to open. *
        dontAsk = Whether or not to suppress blocking dialogs while script is running, e.g. save scene (default = true).

    openPackage(...)
        Opens a package (KSP).
        path = KSP file path to open. *
        resources = Path to extract the resources to. (default = KeyShot resource folder).
        NOTE: folder removal is required if manually specifying resources folder.
        dontAsk = Whether or not to suppress blocking dialogs while script is running, e.g. save scene (default = true).

    pause(...)
        Pauses renderer.

    prettyPrint(...)
        Returns pretty representation of input object.

    processQueue(...)
        Process render queue.

    removeCamera(...)
        Removes a camera.
        name = The name of the camera to remove. *

    removeEnvironment(...)
        Removes an environment.
        name = The name of the environment to remove. *

    removeImageStyle(...)
        Removes an image style.
        name = The name of the image style to remove. *

    removeModelSet(...)
        Remove a model set. If current model set is to be removed then the default model set is chosen.
        name = The name of the new model set to remove. *

    removeStudio(...)
        Removes a studio.
        name = Name of studio. *

    renderAnimation(...)
        Renders frames of the scene to a folder and/or video file.
        folder = Folder to render frames to. *
        frameFiles = Name of the frame files. The extension dictates the image format (can be jpg/jpeg, png, exr, tif/tiff or psd). (default = "frame.%d.jpg")
        keepFrames = Whether to keep the frames after rendering (default = true).
        width = Resolution width in pixels of the frames (default = scene width).
        height = Resolution height in pixels of the frames (default = scene height).
        fps = Frames per second (default = 12).
        videoName = Name of the video file, if any. The extension dictates the video format (can be mp4, mov, avi, or flv). (default = none)
        opts = Options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||).
        format = Image format. Can be one of the following values: lux.RENDER_OUTPUT_JPEG, lux.RENDER_OUTPUT_PNG, lux.RENDER_OUTPUT_EXR, lux.RENDER_OUTPUT_TIFF8, lux.RENDER_OUTPUT_TIFF32, lux.RENDER_OUTPUT_PSD8, lux.RENDER_OUTPUT_PSD16, lux.RENDER_OUTPUT_PSD32 (requires file extension to match).
        renderLastFrame = Whether to render the last frame (default = true).

    renderCMF(...)
        Renders the scene to an image file.
        folder = Folder path to render to.*
        imageName = Filename of the cmf output. The extension dictates the image format(can be jpg/jpeg, png).
        calloutsOnly = Only list materials with active callouts
        pagetemplate = Uses a page template - (default = portrait)
        width = Resolution width in pixels of the output image (default = scene width).
        height = Resolution height in pixels of the output image (default = scene height).
        opts = Options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||).

    renderConfiguration(...)
        Renders a configuration of the scene.
        name = Name of configuration. It must contain an image extension: jpg, jpeg, or png. For images mode the name must also contain '%d'. *
        folder = Folder to render files to. *
        web = Whether or not to render web files (default = False).
        modelVariations = Enable model variations for images mode (default = False).
        materialVariations = Enable material variations for images mode (default = False).
        studioVariations = Enable studio variations for images mode (default = False).
        opts = Options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||).

    renderFrames(...)
        Renders frames of the scene to a folder.
        folder = Folder to render frames to. *
        frameFiles = Name of the frame files. The extension dictates the image format (can be jpg/jpeg, png, exr, tif/tiff or psd). (default = "frame.%d.jpg")
        width = Resolution width in pixels of the frames (default = scene width).
        height = Resolution height in pixels of the frames (default = scene height).
        fps = Frames per second (default = 12).
        opts = Options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||).
        format = Image format. Can be one of the following values: lux.RENDER_OUTPUT_JPEG, lux.RENDER_OUTPUT_PNG, lux.RENDER_OUTPUT_EXR, lux.RENDER_OUTPUT_TIFF8, lux.RENDER_OUTPUT_TIFF32, lux.RENDER_OUTPUT_PSD8, lux.RENDER_OUTPUT_PSD16, lux.RENDER_OUTPUT_PSD32 (requires file extension to match).
        renderLastFrame = Whether to render the last frame (default = true).

    renderImage(...)
        Renders the scene to an image file.
        path = File path to render to. The extension dictates the image format (can be jpg/jpeg, png, exr, tif/tiff or psd). *
        width = Resolution width in pixels of the output image (default = scene width).
        height = Resolution height in pixels of the output image (default = scene height).
        opts = Options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||).
        format = Image format. Can be one of the following values: lux.RENDER_OUTPUT_JPEG, lux.RENDER_OUTPUT_PNG, lux.RENDER_OUTPUT_EXR, lux.RENDER_OUTPUT_TIFF8, lux.RENDER_OUTPUT_TIFF32, lux.RENDER_OUTPUT_PSD8, lux.RENDER_OUTPUT_PSD16, lux.RENDER_OUTPUT_PSD32 (requires file extension to match).

    renderMultiMaterial(...)
        Renders a multi-material in the scene.
        name = The name of the material or multi-material to apply. It can also be an instance of ||lux.MultiMaterial||. *
        folder = Folder to render files to. *
        opts = Options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||).

    renderXR(...)
        Renders a XR from the scene.
        folder = Folder to put results in. *
        name = Name of the XR. *
        type = XR type. (default = lux.XR_TYPE_TURNTABLE)
        center = XR center type. (default = lux.XR_CENTER_OBJECT)
        width = Resolution width in pixels of the frames (default = scene width).
        height = Resolution height in pixels of the frames (default = scene height).
        vwidth = Viewport width in pixels. Will be the size that is displayed in XR. (default = resolution width).
        vheight = Viewport height in pixels. Will be the size that is displayed in XR. (default = resolution height).
        hframes = Horizontal frames. The XR type plays a role here. (default = 0 = use default)
        vframes = Vertical frames. The XR type plays a role here. (default = 0 = use default)
        hbegin = Horizontal angel begin. (only for lux.XR_TYPE_CUSTOM)
        hend = Horizontal angel end. (only for lux.XR_TYPE_CUSTOM)
        vbegin = Vertical angel begin. (only for lux.XR_TYPE_CUSTOM)
        vend = Vertical angel end. (only for lux.XR_TYPE_CUSTOM)
        opts = Explicit render options specified as a lux.RenderOptions object (see ||lux.getRenderOptions()||). NOTE that some values are overwritten by other options provided to this function and internally to suite the XR rendering.

    retessellate_advanced(...)
        Tessellates geometry.
        objectIDs = list of IDs of the sceneNodes to retesselate.
        distanceTolerance = set distance tolerance as a float between 0 and 100.
        angleTolerance = set angle tolerance as a float between 0 and 90.
        maxEdgeLength = set maximum edge length as a float between 0 and 100.

    retessellate_simple(...)
        Tessellates geometry.
        objectIDs = list of IDs of the sceneNodes to retesselate.
        quality = set quality of retesselation as a float between 0 and 1.

    saveCamera(...)
        Saves current camera if there are unsaved changes.

    saveFile(...)
        Saves scene to a file. If no path is given then known path is used or a dialog will ask in GUI mode while an exception is thrown in headless mode.
        path = File to save to.
        excludeFlags = A list of properties that can be filtered out. (default = empty)
        Allowed excludeFlags are lux.SAVE_EXCLUDE_CONFIGURATOR, lux.SAVE_EXCLUDE_STUDIOS, lux.SAVE_EXCLUDE_GEOMETRY, lux.SAVE_EXCLUDE_CAMERAS, lux.SAVE_EXCLUDE_ENVIRONMENTS, lux.SAVE_EXCLUDE_IMAGE_STYLES, lux.SAVE_EXCLUDE_NURBS and lux.SAVE_EXCLUDE_ANIMATIONS.
        Notice you need to exclude Configurator (if there is one) to exclude Studios.
        In order exclude something a studio can control both studios and configurator must be excluded. If that isn't done the exclude will not occur.

    saveMaterial(...)
        Save material to material library.
        name = Name of material to save. *
        folder = Relative folder to save to inside material library.

    saveMaterialMetadata(object, /)
        Persist the changes made to the metadata of a material.
        metadata = The metadata object on which the metadata properties have been updated. *

    saveMaterialPackage(...)
        Saves a material, including textures etc., to a file as a KMP.
        mat = The name of the material to save. *
        path = File to save to. *

    savePackage(...)
        Saves scene to a file as a KSP. If no path is given then known path is used or a dialog will ask in GUI mode while an exception is thrown in headless mode.
        path = File to save to.
        password = password for opening file (default = empty)
        viewerFlags = A list of properties flags when the file is opened in KeyShot viewer. (default = empty)
        Allowed viewerFlags are lux.KSP_VIEWER_SHOW_LOGO and lux.KSP_VIEWER_SHOW_WATERMARK.
        excludeFlags = A list of properties that can be filtered out. (default = empty)
        Allowed excludeFlags are lux.SAVE_EXCLUDE_CONFIGURATOR, lux.SAVE_EXCLUDE_STUDIOS, lux.SAVE_EXCLUDE_GEOMETRY, lux.SAVE_EXCLUDE_CAMERAS, lux.SAVE_EXCLUDE_ENVIRONMENTS, lux.SAVE_EXCLUDE_IMAGE_STYLES, lux.SAVE_EXCLUDE_NURBS and lux.SAVE_EXCLUDE_ANIMATIONS.
        Notice you need to exclude Configurator (if there is one) to exclude Studios.
        In order exclude something a studio can control both studios and configurator must be excluded. If that isn't done the exclude will not occur.

    screenshot(...)
        Take a screenshot of current real-time view state and return the path to it.

    setActiveColorway(...)
        Set active colorway of the scene. Use ||lux.getColorways()|| to get a list of names.
        colorway = colorway object. *

    setActiveEnvironment(...)
        Set active environment of the scene. Use ||lux.getEnvironments()|| to get a list of names.
        name = Name of the environment. *

    setActiveImageStyle(...)
        Set active image style of the scene. Use ||lux.getImageStyles()|| to get a list of names.
        name = Name of the image style. *

    setActiveStudio(...)
        Set active studio name of the scene.
        name = Name of studio. *

    setAnimationFrame(...)
        Set the animation frame.
        frame = The animation frame number. *

    setAnimationTime(...)
        Set the animation time in seconds.
        secs = The animation time in seconds as a floating-point number. *

    setCamera(...)
        Sets the active camera of the scene.
        camera = The name of the camera to use. *

    setCameraDirection(...)
        Sets the direction of the active camera of the scene.
        dir = Direction of the camera (x, y, z). Vector will be normalized. *

    setCameraDistance(...)
        Set distance from active camera to pivot/look-at point.
        dist = The distance. *

    setCameraFieldOfView(...)
        Sets the field of view of the active camera of the scene.
        deg = Field of view in degrees ]0, 180[. *

    setCameraFocalLength(...)
        Sets the focal length of the active camera of the scene.
        length = Focal length in mm [5, 200]. *

    setCameraLookAt(...)
        Set camera to look at an object or a point.
        obj = Object ID.
        pt = Point as tuple (x, y, z).

    setCameraOrthographic()
        Set the active camera of the scene to orthographic mode.

    setCameraPanoramic(...)
        Set the active camera of the scene to panoramic mode.
        type = Type of the panoramic mode. Must be one of the following: lux.PANORAMA_TYPE_SPHERICAL, lux.PANORAMA_TYPE_CUBEMAP. (default = lux.PANORAMA_TYPE_SPHERICAL)

    setCameraPerspective()
        Set the active camera of the scene to perspective mode.

    setCameraPivot(...)
        Set the pivot point of the camera to coincide with an object or a point.
        obj = Object ID.
        pt = Point as tuple (x, y, z).

    setCameraPosition(...)
        Sets the position of the active camera of the scene.
        pos = Position of the camera (x, y, z). *

    setCameraShift(...)
        Set the active camera of the scene to shift lens mode.
        vertical = sets the vertical shift of the lens (default not set).
        horizontal = sets the horizontal shift of the lens (default not set).
        estimate = optimizes parameters incl. vertical from the horizontal setting (default = false).

    setCameraUp(...)
        Sets the up vector of the active camera of the scene. Vector will be normalized.
        up = Up vector of the camera (x, y, z). *

    setKeepAspectRatio(...)
        Set whether aspect ratio is to be kept.
        keep = Keep aspect ratio. (default = True)

    setLightingPreset(...)
        Set lighting preset to be used.
        name = Name of preset. *

    setLockResolution(...)
        Set whether resolution is locked.
        lock = Lock resolution. (default = True)

    setMaterialTemplate(...)
        Applies a material template to part of the scene or all of it if no argument is given.
        name = Name of the material template. *
        showSel = Show part selection dialog. (only in GUI mode)

    setModelSets(...)
        Set active model sets and deativate all others. It returns true if all names of model sets could be activated, and thus false even if only some were activated.
        names = The list of names of model sets to activate. Using 'Default' will set the default model set. An empty list deactivates all model sets. *

    setObjectMaterial(...)
        Applies a material to an object in the scene.
        mat = Material name to apply. *
        obj = Object ID to apply to. *
        link = Whether to link to the material or create a duplicate. (default = False)

    setRenderEngine(...)
        Set render engine to use for the scene.
        engine = Type of render engine to use: lux.RENDER_ENGINE_PRODUCT, lux.RENDER_ENGINE_INTERIOR, lux.RENDER_ENGINE_PRODUCT_GPU, or lux.RENDER_ENGINE_INTERIOR_GPU. *

    setSceneUnit(...)
        Set scene unit and rescale scene if desired.
        unit = The scene unit can be one of the following values: lux.UNIT_MM, lux.UNIT_CM, lux.UNIT_IN, lux.UNIT_FT, lux.UNIT_M. *
        keep = Whether to keep current size or rescale (default = True).

    setSphericalCamera(...)
        Set spherical information of active camera: azimuth, inclination, and twist.
        azimuth = The spherical azimuth in degrees [-180, 180]. *
        incl = The spherical inclination in degrees [-90, 90]. *
        twist = The spherical twist degrees [-180, 180]. *

    setStandardView(...)
        Set standard view of currently active camera.
        view = Standard view to set. Must be one of the following: lux.VIEW_FRONT, lux.VIEW_BACK, lux.VIEW_LEFT, lux.VIEW_RIGHT, lux.VIEW_TOP, lux.VIEW_BOTTOM, lux.VIEW_ISOMETRIC. *

    setUndoEnabled(...)
        Enable or disable the undo/redo stack. When a script context is destroyed then undo is re-enabled if disabled.
        enable = Enable or not (default = true).

    sync(...)
        Synchronize event queue to enforce pending operations.

    unpause(...)
        Unpauses renderer.

