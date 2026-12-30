import bpy
import os
import glob
import math
from mathutils import Vector, Quaternion

ROOT = os.getcwd()
PACK_DIRS = [
    "Vehicles/Kenney_Car_Kit/Models/GLB format",
    "Environments/City/Kenney_City_Kit_Roads/Models/GLB format",
    "Environments/City/Kenney_City_Kit_Commercial/Models/GLB format",
]
REPORT = []
SUCCESS = 0
FAILED = 0

def reset_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.cameras, bpy.data.materials, bpy.data.lights):
        for block in list(datablocks):
            if block.users == 0:
                datablocks.remove(block)

def get_mesh_bounds(mesh_objects):
    points = []
    for obj in mesh_objects:
        for corner in obj.bound_box:
            points.append(obj.matrix_world @ Vector(corner))
    if not points:
        return None
    mins = Vector((min(p.x for p in points), min(p.y for p in points), min(p.z for p in points)))
    maxs = Vector((max(p.x for p in points), max(p.y for p in points), max(p.z for p in points)))
    return mins, maxs

def add_camera(scene, center, radius):
    direction = Vector((5.5, -7.5, 5.0)).normalized()
    camera_data = bpy.data.cameras.new("PreviewCamera")
    camera = bpy.data.objects.new("PreviewCamera", camera_data)
    scene.collection.objects.link(camera)
    camera.location = center + direction * (radius * 4.0)
    track = (center - camera.location).to_track_quat("-Z", "Y")
    camera.rotation_euler = track.to_euler()
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = radius * 2.35
    camera_data.lens = 50
    scene.camera = camera

def render_model(model_path):
    reset_scene()
    bpy.ops.import_scene.gltf(filepath=model_path)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if not meshes:
        raise RuntimeError("Imported file contains no mesh objects")

    bounds = get_mesh_bounds(meshes)
    if not bounds:
        raise RuntimeError("Could not calculate model bounds")
    mins, maxs = bounds
    center = (mins + maxs) * 0.5
    dimensions = maxs - mins
    radius = max(dimensions.x, dimensions.y, dimensions.z, 0.25) * 0.5

    # Center the model around the origin so its framing is consistent.
    for obj in meshes:
        obj.location -= center
    center = Vector((0, 0, 0))

    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = False
    scene.display.shading.light = "STUDIO"
    scene.display.shading.studio_light = "paint.sl"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_shadows = True
    scene.display.shading.show_cavity = True
    scene.display.shading.cavity_type = "BOTH"
    scene.display.shading.curvature_ridge_factor = 1.25
    scene.display.shading.curvature_valley_factor = 1.0
    scene.display.shading.background_type = "WORLD"
    scene.display.shading.show_specular_highlight = True
    scene.world.color = (0.055, 0.065, 0.085)

    add_camera(scene, center, radius)
    scene.render.filepath = os.path.splitext(model_path)[0] + "-preview.png"
    bpy.ops.render.render(write_still=True)
    return scene.render.filepath

for folder in PACK_DIRS:
    full_folder = os.path.join(ROOT, folder)
    models = sorted(glob.glob(os.path.join(full_folder, "*.glb")))
    for model in models:
        base = os.path.splitext(os.path.basename(model))[0]
        info_path = os.path.join(full_folder, base + "_ASSET_INFO.md")
        preview_path = os.path.splitext(model)[0] + "-preview.png"
        try:
            if not os.path.exists(preview_path):
                render_model(model)
            if os.path.exists(info_path):
                with open(info_path, "r", encoding="utf-8") as f:
                    content = f.read()
                marker = "![Rendered preview of the actual 3D model](" + base + "-preview.png)"
                if marker not in content:
                    content = content.rstrip() + "\n\n## Actual 3D Model Preview\n\n" + marker + "\n"
                    with open(info_path, "w", encoding="utf-8") as f:
                        f.write(content)
            SUCCESS += 1
            REPORT.append((folder, base, "Rendered / verified"))
            print("PREVIEW_OK", model)
        except Exception as exc:
            FAILED += 1
            REPORT.append((folder, base, "FAILED: " + str(exc)))
            print("PREVIEW_FAILED", model, repr(exc))

lines = [
    "# Kenney Individual 3D Model Preview Report",
    "",
    "Each preview is rendered from the corresponding downloaded GLB model file using Blender. These are not AI-generated images or pack-level screenshots.",
    "",
    "| Pack folder | Model | Result |",
    "|---|---|---|",
]
for folder, name, status in REPORT:
    lines.append("| " + folder.replace("|", "\\|") + " | " + name.replace("|", "\\|") + " | " + status.replace("|", "\\|") + " |")
lines += ["", "Successful previews: " + str(SUCCESS), "Failed previews: " + str(FAILED), ""]
with open(os.path.join(ROOT, "KENNEY_MODEL_PREVIEW_REPORT.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("KENNEY_PREVIEW_SUMMARY", SUCCESS, "success,", FAILED, "failed")
if FAILED:
    raise SystemExit(1)
