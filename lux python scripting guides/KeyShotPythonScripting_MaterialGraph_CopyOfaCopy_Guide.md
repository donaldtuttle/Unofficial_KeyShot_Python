# Material Colorways: Export to CSV and Replicate a Material

This guide demonstrates a two-script workflow for creating a color variation of an existing scene material in KeyShot. The first script exports a summary of scene materials to `colorways.csv`. The second uses a color from that CSV to create a named material copy and attempts to add it to the selected material's Multi-Material.

The two original scripts are reproduced in full below, with their author, version, comments, and implementation retained. This workflow is not a manual node-and-edge copy or a material-graph import. The CSV supplies the color and name suffix; the existing scene material supplies the material to copy.

> [!IMPORTANT]
> **OpenPBR materials are not supported by this workflow.** The exporter may report a `base_color` value, but the replicator requires a writable `diffuse` parameter of type `lux.PARAMETER_TYPE_COLORALPHA` and does not set OpenPBR's `base_color`.
>
> The replication script attempts **one color variation per run**, using the first data row of the CSV. It is not a batch colorway importer. It modifies the original material by enabling Multi-Material before creating the copy. Work in a saved copy of your scene and check the result before saving.

## Contents

- [Quick start](#quick-start)
- [Script 1 — Export scene materials to colorways.csv (v1.3.26)](#script-1--export-scene-materials-to-colorwayscsv-v1326)
- [Script 2 — Replicate a material from CSV (v1.0.0)](#script-2--replicate-a-material-from-csv-v100)
- [Limitations and troubleshooting](#limitations-and-troubleshooting)
- [Original scripts](#original-scripts)
  - [Exporter v1.3.26](#exporter-v1326)
  - [Replicator v1.0.0](#replicator-v100)

## Quick start

1. Open a scene in KeyShot's scripting environment. Make sure the exporter has permission to write to the existing folder `C:/Users/Public/Documents/KeyShot Studio/Scripts/CSV/`.
2. Run the [exporter](#exporter-v1326). It writes `colorways.csv` to that folder, replacing any file with the same name. Check the printed summary and the CSV before continuing.
3. In a separate working copy of the CSV, place the desired color in the first data row, below the headers. Keep valid numeric `Color RGB` values in all remaining rows, or retain only the desired row. The replicator attempts to parse every row before it uses the first one.
4. In KeyShot, open the scene containing the material you want to replicate. Run the [replicator](#replicator-v100), select an existing scene material, and browse to the prepared CSV file.
5. Check the scripting console for the color assignment and sub-material addition messages. Inspect the selected material's Multi-Material and the new material's diffuse color in KeyShot. The script does not save the scene automatically.

## Script 1 — Export scene materials to colorways.csv (v1.3.26)

**Purpose:** Collect material attributes from the current scene into one CSV file, so that colors and other recorded attributes can be inspected outside the scene.

The script obtains the scene material names with `lux.getSceneMaterials()`. For each name, it retrieves the material graph and walks its nodes and parameters. Materials without a retrieved graph are skipped. The script then removes duplicate material names (keeping the first entry), writes the CSV, and prints a summary report to the scripting console.

Unlike a per-material export, this script writes a single file at the following fixed path:

```text
C:/Users/Public/Documents/KeyShot Studio/Scripts/CSV/colorways.csv
```

It does not open a file dialog, create the destination directory, or append to an existing file. It opens the output in write mode.

### CSV columns

The exporter writes the following headers in this exact order:

| Column | What the exporter records |
| --- | --- |
| `Color Name` | Scene material name. |
| `Material Type` | Recognized shader type from the material graph; defaults to `Unknown`. |
| `Color RGB` | Value from a parameter named `base_color`, `diffuse`, `color`, or `transmission`; either an RGB string, `Texture`, or `None`. |
| `Specular Color RGB` | Value from `specular` or `specular_color`, represented the same way. |
| `Specular Texture` | Texture reference detected for a specular color parameter. |
| `Ambient Color` | Value from `ambient`, represented as RGB, `Texture`, or `None`. |
| `Ambient Texture` | Texture reference detected for an ambient parameter. |
| `Roughness` | Value of `roughness` when the material type identified at that point is not `Glass`. |
| `Texture Name` | Shared texture field populated from certain color, `texture`, or `opacitymap` parameters. |
| `Bump` | Value from `bump_height` or a non-pure `bumpmap`/`bump` parameter; forced to `None` for Flat materials. It is not necessarily a numeric bump height. |

The exporter converts RGB/RGBA tuples or lists to colon-separated RGB integers by multiplying the first three components by 255 and applying `int()`. Each component is formatted with at least three digits, such as `128:064:032`. Alpha is not exported, and no range clamping or color-space conversion is performed.

The material-type mapping in the script recognizes Material (`__root`), Generic, Advanced, Metal, Glass Solid, Glass, Paint, Plastic, Plastic Cloudy, Diffuse, and Flat. A parameter for which `isPure()` is true is represented by a missing value rather than read with `getValue()`. The texture helper treats strings as possible texture references and also checks for a `getTextureFileName()` method. When a color parameter produces a non-`None` texture reference, it records `Texture` in the corresponding color column instead of RGB numbers.

Because the script walks all nodes, later matching parameters can overwrite earlier recorded values. In particular, the shared `Texture Name` field is not a complete list of texture references. The special handling of `texture` skips nodes with shader identifiers `lux_diffuse` and `lux_constant`; the `opacitymap` branch can still set the shared field. This is a summary of selected graph attributes, not a lossless serialization of the graph, every node, every connection, or the texture files themselves.

## Script 2 — Replicate a material from CSV (v1.0.0)

<a name="manual-copy-of-material-graphs-using-keyshot-api"></a>

**Purpose:** Use a CSV color to create a recolored copy of a material selected from the current scene, using KeyShot's Multi-Material operations.

### CSV input and row selection

The replicator uses only the exact column names `Color Name` and `Color RGB`; the other eight exporter columns are not used. The selected scene material does not have to have the same name as the CSV entry. `Color Name` is used as a naming suffix, not to look up the source material.

For example, a minimal input for one color variation is:

```csv
Color Name,Color RGB
Blue,025:100:200
```

With a selected scene material named `Housing`, the script requests a new material named `Housing_Blue` and normalizes the three color values by dividing each by `255.0`.

The CSV reader iterates over all rows containing the required column names and parses their RGB strings with `int()` and a colon delimiter. Only after parsing is complete does the main flow read `color_data[0]`, the first parsed data row. It does not search for the first usable color or make a variant for each row. Use three integer components in the range 0–255; the parser itself does not check the number of components or their range.

### Material operations

The script performs the following operations in order:

1. **Select a source material.** `lux.getSceneMaterials()` populates the material selection dialog. A second dialog selects an existing CSV file. Canceling either dialog stops the workflow.
2. **Enable Multi-Material on the source.** It retrieves the source with `lux.getMaterialGraph(name=selected_material_name)` and calls `setMultiMaterial(enable=True)` on that graph. This changes the original material, not just the copy.
3. **Create a named copy.** It calls `lux.createMultiMaterial(name=copied_material_name, mat=selected_material_name)`, where the requested name is the selected material name followed by `_` and the CSV `Color Name`. The script relies on that KeyShot operation; it does not explicitly create or reconnect graph nodes.
4. **Apply the color to the copy.** It retrieves the copied material's graph and searches its nodes and their parameters. A parameter must be named exactly `diffuse` **and** have type `lux.PARAMETER_TYPE_COLORALPHA`. It attempts `parameter.setValue(normalized_rgb)` and stops after the first successful assignment. With a three-channel CSV color, the value passed is a three-component normalized tuple; the script does not supply a separate alpha component.
5. **Add the copy to the original Multi-Material.** It retrieves the original Multi-Material with `lux.getMultiMaterial(original_material_name)`, reads `getSubMaterials()`, appends the requested copy name to that list, and passes the new list to `setSubMaterials()`.

The operation therefore uses the selected material as the source of the copy, and the first CSV row as the source of the diffuse color and suffix. The exporter may report many material types and color parameters, but the replicator edits only a compatible `diffuse` parameter. It does not fall back to `base_color`, `color`, `transmission`, or any other parameter.

## Limitations and troubleshooting

| Symptom or limitation | What to check |
| --- | --- |
| Export cannot write `colorways.csv`. | The fixed parent directory must exist and be writable. The exporter does not create it. |
| No variation is created even though the first row looks correct. | Check the entire CSV for invalid RGB values such as `Texture`, `None`, blanks, or other malformed strings. An exception in any row makes the parser return an empty list, including when the first row was valid. Also check the exact required headers. |
| A copy cannot be recolored. | The copied graph must expose a writable parameter named `diffuse` of type `lux.PARAMETER_TYPE_COLORALPHA`. Check the console for a missing graph or color assignment failure. The exporter recognizing a material's color does not guarantee compatibility with the replicator. |
| A copy is created but is missing from the original Multi-Material. | Check the console for errors retrieving the Multi-Material, retrieving its sub-materials, or setting the amended list. The helper reports failures without propagating them; the caller can return the copied name even when addition fails. |
| A name already exists or a color is repeated. | There is no collision check, suffix sanitization, or duplicate-sub-material check. Prepare a suitable color name and inspect the result before repeating a run. |

**Scope of the demonstration:**

- Only one variation is attempted per run. The CSV does not restore roughness, bump, specular, ambient, textures, material types, graph nodes, or connections.
- The script does not automatically select an active sub-material, assign the result to an object, save a material to a library, or save the scene. The original v1.0.0 header mentions assigning to the first scene-tree child, but the implementation does not perform any scene-tree assignment. The node-type constants in that header section are not used by the workflow.
- Multi-Material is enabled before cloning, and cloning occurs before color assignment. A later failure may leave the source converted to a Multi-Material or a newly created material in the scene. There is no rollback. Do not assume that a failed run left the scene unchanged.
- The reproduction below preserves the original code rather than introducing a different copy mechanism or promising how KeyShot internally handles node IDs and connections. Inspect the resulting graph and its sub-materials in the target scene; this guide does not assert runtime or cross-version behavior beyond the supplied implementations.

## Original scripts

These are the two original scripts for this workflow. Run them separately, in the order described above; they are not one combined script.

### Exporter v1.3.26

```python
# AUTHOR LUX DT ChatGPT

# VERSION 1.3.26

# Get scene material parameters and save them to a CSV file, C:/Users/Public/Documents/KeyShot Studio/Scripts/CSV/colorways.csv.



import lux

import csv



def get_color_string(color):

    """Helper function to convert color tuple to string format 'R:G:B'"""

    if color is None or not isinstance(color, (tuple, list)) or len(color) not in [3, 4]:

        return "None"

    try:

        # Ensure we handle both RGB and RGBA formats

        color = list(color)

        if len(color) == 3:

            color.append(1.0)  # Add full opacity if alpha is missing

        return ":".join(f"{int(c*255):03}" for c in color[:3])  # Only take RGB components

    except Exception as e:

        print(f"Error converting color {color}: {e}")

        return "None"



def get_texture_info(param_value):

    """Helper function to get the texture info from a parameter value"""

    if isinstance(param_value, str):

        print(f"Texture detected: {param_value}")

        return param_value  # This might be a texture file path.

    elif hasattr(param_value, 'getTextureFileName'):

        texture_file = param_value.getTextureFileName()

        print(f"Texture detected: {texture_file}")

        return texture_file

    print("No texture detected")

    return None  # No texture connected.



def get_parameter_value(param):

    """Helper function to get the value of a parameter safely"""

    try:

        if param.isPure():

            return None  # Returning None for pure parameters

        return param.getValue()

    except Exception as e:

        print(f"Error getting parameter value: {e}")

        return None



def save_material_graph_info_to_csv(file_path):

    all_materials = lux.getSceneMaterials()  # Get all materials from the scene

    material_info = []

    summary_report = []



    material_shaders = {

        '__root': 'Material',

        'lux_generic': 'Generic',

        'lux_advanced': 'Advanced',

        'lux_metal': 'Metal',

        'lux_glass_simple': 'Glass Solid',

        'lux_window_glass': 'Glass',

        'lux_paint': 'Paint',

        'lux_plastic_simple': 'Plastic',

        'lux_cloudy_plastic': 'Plastic Cloudy',

        'lux_diffuse': 'Diffuse',

        'lux_constant': 'Flat'

    }



    for material_name in all_materials:

        material_graph = lux.getMaterialGraph(material_name)

        if material_graph is not None:

            color_rgb = "None"

            specular_color_rgb = "None"

            ambient_color = "None"

            roughness = "None"

            bump_height = "None"  # None if no bump_height is specified

            texture_name = "None"

            specular_texture = "None"

            ambient_texture = "None"

            material_type = "Unknown"



            nodes = material_graph.getNodes()

            for node in nodes:

                node_type_info = node.getType() if hasattr(node, 'getType') and node.getType() else "Unknown"

                node_shader_name = node_type_info['name'] if isinstance(node_type_info, dict) and 'name' in node_type_info else node_type_info



                if node_shader_name in material_shaders:

                    material_type = material_shaders[node_shader_name]



                parameters = node.getParameters()

                for param in parameters:

                    param_name = param.getName()

                    param_value = get_parameter_value(param)

                    texture_info = get_texture_info(param_value)

                    if param_name in ["base_color", "diffuse", "color", "transmission"]:

                        if texture_info is not None:

                            print(f"Setting color_rgb to Texture for material {material_name}, param {param_name}")

                            color_rgb = "Texture"

                            texture_name = texture_info

                        else:

                            color_rgb = get_color_string(param_value)

                    elif param_name in ["specular", "specular_color"]:

                        if texture_info is not None:

                            specular_color_rgb = "Texture"

                            specular_texture = texture_info

                        else:

                            specular_color_rgb = get_color_string(param_value)

                    elif param_name == "ambient":

                        if texture_info is not None:

                            ambient_color = "Texture"

                            ambient_texture = texture_info

                        else:

                            ambient_color = get_color_string(param_value)

                    elif param_name == "roughness" and material_type != "Glass":

                        roughness = param_value if param_value is not None else "None"

                        print(f"Material: {material_name}, Node: {node.getName()}, Roughness Value: {roughness}")

                    elif param_name == "bump_height":

                        bump_height = param_value if param_value is not None else "None"

                        print(f"Material: {material_name}, Node: {node.getName()}, Bump Height Value: {bump_height}")

                    elif param_name in ["bumpmap", "bump"]:

                        if param_value is not None and not param.isPure():

                            bump_height = param_value

                            print(f"Material: {material_name}, Node: {node.getName()}, Bump Value: {bump_height}")

                    elif param_name == "texture":

                        if node_shader_name != 'lux_diffuse' and node_shader_name != 'lux_constant':  # Ensure texture_name only for bump map, not for diffuse or flat materials

                            texture_name = texture_info

                    elif param_name == "opacitymap":

                        texture_name = texture_info



            # Correct handling of Flat materials

            if material_type == "Flat":

                bump_height = "None"



            material_info.append([

                material_name, material_type, color_rgb, specular_color_rgb, specular_texture, ambient_color, ambient_texture, roughness, texture_name, bump_height

            ])

            summary_report.append(f"Material: {material_name}, Type: {material_type}, Color RGB: {color_rgb}, Specular Color RGB: {specular_color_rgb}, Specular Texture: {specular_texture}, Ambient Color: {ambient_color}, Ambient Texture: {ambient_texture}, Roughness: {roughness}, Texture Name: {texture_name}, Bump Height: {bump_height}")



    # Remove duplicate entries

    unique_material_info = []

    seen_materials = set()

    for entry in material_info:

        if entry[0] not in seen_materials:

            unique_material_info.append(entry)

            seen_materials.add(entry[0])



    with open(file_path, mode='w', newline='') as file:

        writer = csv.writer(file)

        writer.writerow(["Color Name", "Material Type", "Color RGB", "Specular Color RGB", "Specular Texture", "Ambient Color", "Ambient Texture", "Roughness", "Texture Name", "Bump"])

        writer.writerows(unique_material_info)



    print(f"Material graph info saved to {file_path}")



    # Print summary report

    print("\nSummary Report:")

    for report in summary_report:

        print(report)



# Specify the file path where you want to save the output

output_file_path = "C:/Users/Public/Documents/KeyShot Studio/Scripts/CSV/colorways.csv"

save_material_graph_info_to_csv(output_file_path)
```

### Replicator v1.0.0

```python
# AUTHOR LUX DT ChatGPT

# VERSION 1.0.0

# GUI example, select a scene material from a list, get its name, duplicate, and assign to the first child in the scene tree.



import lux

import os

import csv



# Node type constants

NODE_TYPE_GROUP = 1

NODE_TYPE_MODEL = 5

NODE_TYPE_MODEL_SET = 4

NODE_TYPE_OBJECT = 2



def get_material_selection():

    """

    Creates a dialog for the user to select a material from the scene.

    Returns the name of the selected material or None if canceled.

    """

    try:

        scene_materials = lux.getSceneMaterials()  # Assuming this returns a list of material names (strings)

    except Exception as e:

        print(f"Error retrieving scene materials: {e}")

        return None



    if not scene_materials:

        print("No materials found in the scene.")

        return None



    dialog_fields = [("material", lux.DIALOG_ITEM, "Select a material:", 0, scene_materials)]



    user_input = lux.getInputDialog(

        title="Material Selection",

        desc="Please select a material to duplicate:",

        values=dialog_fields

    )



    if user_input:

        selected_material_index = user_input["material"][0]

        selected_material_name = scene_materials[selected_material_index]

        print(f"Material selected: {selected_material_name}")

        return selected_material_name

    else:

        print("Material selection canceled.")

        return None





def browse_csv_file():

    """

    Opens a file dialog to allow the user to browse for a CSV file.

    Returns the selected CSV file path or None if no file is selected.

    """

    dialog_fields = [("file", lux.DIALOG_FILE, "Select a CSV file", "", "*.csv")]



    user_input = lux.getInputDialog(

        title="CSV File Selection",

        desc="Please select a CSV file:",

        values=dialog_fields

    )



    if user_input:

        csv_file_path = user_input["file"]

        if os.path.exists(csv_file_path):

            print(f"CSV file selected: {csv_file_path}")

            return csv_file_path

        else:

            print("CSV file not found.")

            return None

    else:

        print("CSV selection canceled.")

        return None





def parse_csv_for_colors(csv_file_path):

    """

    Reads the CSV file and parses the 'Color RGB' column.

    Returns a list of RGB tuples [(color_name, (R, G, B)), ...].

    """

    color_data = []



    try:

        with open(csv_file_path, newline='') as csvfile:

            reader = csv.DictReader(csvfile)

            for row in reader:

                if 'Color RGB' in row and 'Color Name' in row:

                    rgb_string = row['Color RGB']

                    color_name = row['Color Name']

                    rgb_tuple = parse_rgb_string(rgb_string)

                    color_data.append((color_name, rgb_tuple))

                    print(f"Parsed {color_name} with RGB {rgb_tuple}")

        return color_data

    except Exception as e:

        print(f"Error reading CSV file: {e}")

        return []





def duplicate_selected_material_with_color(selected_material_name, rgb_values, material_name_suffix):

    """

    Duplicates the selected material by creating a multi-material copy,

    applies the RGB values directly, and names the material with the suffix.

    """

    try:

        # Ensure the original material is converted to a multi-material first

        original_material_graph = lux.getMaterialGraph(name=selected_material_name)

        if original_material_graph:

            try:

                original_material_graph.setMultiMaterial(enable=True)

                print(f"Multi-material enabled for '{selected_material_name}'.")

            except Exception as e:

                print(f"Failed to enable multi-material for '{selected_material_name}': {e}")

                return None

        else:

            print(f"Failed to retrieve material graph for '{selected_material_name}'.")

            return None



        copied_material_name = f"{selected_material_name}_{material_name_suffix}"



        # Create a multi-material copy of the selected material

        try:

            cloned_material = lux.createMultiMaterial(

                name=copied_material_name,

                mat=selected_material_name

            )

        except Exception as e:

            print(f"Error duplicating material '{selected_material_name}': {e}")

            return None



        if cloned_material:

            print(f"Successfully duplicated material: {copied_material_name}")



            # Normalize the RGB values before applying

            normalized_rgb = normalize_rgb(rgb_values)



            # Apply the normalized RGB values using change_diffuse_color

            if not change_diffuse_color(copied_material_name, normalized_rgb):

                print(f"Failed to apply color {rgb_values} to '{copied_material_name}'")

                return None



            # Add the copied material as a sub-material

            handle_multi_material(selected_material_name, copied_material_name)



            return copied_material_name

        else:

            print("Material duplication failed.")

            return None



    except Exception as e:

        print(f"Error duplicating material: {e}")

        return None





def handle_multi_material(original_material_name, copied_material_name):

    """

    Handles the addition of the copied material as a sub-material

    to the original multi-material.

    """

    try:

        # Retrieve the multi-material object

        multi_material = lux.getMultiMaterial(original_material_name)

        if multi_material is None:

            raise ValueError(f"Multi-material '{original_material_name}' not found.")



        # Retrieve current sub-materials and add the new sub-material

        current_sub_materials = multi_material.getSubMaterials()

        current_sub_material_names = current_sub_materials  # Assume they are strings

        print(f"Current sub-materials in '{original_material_name}': {current_sub_material_names}")



        # Add the duplicated material as a sub-material

        new_sub_materials = current_sub_material_names + [copied_material_name]

        try:

            multi_material.setSubMaterials(new_sub_materials)

            print(f"Added '{copied_material_name}' as a sub-material to '{original_material_name}'.")

        except Exception as e:

            print(f"Failed to set sub-materials for '{original_material_name}': {e}")



    except Exception as e:

        print(f"Error handling multi-material: {e}")





def change_diffuse_color(material_name, normalized_rgb):

    """

    Change the diffuse color of a material's shader node.

    Accepts normalized RGB values.

    Returns True if the color was successfully changed, False otherwise.

    """

    material_graph = lux.getMaterialGraph(name=material_name)

    if not material_graph:

        print(f"Material graph not found for material: {material_name}")

        return False



    success = False

    # Iterate over all shader nodes

    for shader_node in material_graph.getNodes():

        # Iterate over all parameters in the node

        for parameter in shader_node.getParameters():

            if parameter.getName() == 'diffuse' and parameter.getType() == lux.PARAMETER_TYPE_COLORALPHA:

                try:

                    parameter.setValue(normalized_rgb)

                    print(f"Diffuse color of '{material_name}' changed to {normalized_rgb}.")

                    success = True

                    break  # Exit after successfully setting the color

                except Exception as e:

                    print(f"Failed to assign color '{normalized_rgb}' to material '{material_name}': {e}")

        if success:

            break



    if not success:

        print(f"Failed to find a 'diffuse' parameter for material '{material_name}' or apply color.")

        return False



    return True





def parse_rgb_string(rgb_string):

    """

    Converts an RGB string in the format 'xxx:xxx:xxx' to a tuple (R, G, B).

    """

    return tuple(map(int, rgb_string.split(':')))



def normalize_rgb(rgb_tuple):

    """

    Normalizes an RGB tuple from the range 0-255 to 0.0-1.0 for KeyShot.

    """

    return tuple(val / 255.0 for val in rgb_tuple)





# Main flow of the script

selected_material = get_material_selection()

if selected_material:

    csv_file = browse_csv_file()

    if csv_file:

        # Parse the CSV and get the color data

        color_data = parse_csv_for_colors(csv_file)

        if color_data:

            # Use the first color from the CSV for demonstration purposes

            color_name, rgb_tuple = color_data[0]



            # Duplicate the material and apply the RGB values directly

            duplicate_selected_material_with_color(selected_material, rgb_tuple, color_name)
```
