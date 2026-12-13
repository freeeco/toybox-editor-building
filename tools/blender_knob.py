"""Renders a rotary-knob filmstrip with Blender's Python module (bpy), for embedding in a preset.

The example knob: black fluted skirt, bright metal ring, satin black cap, white line pointer.
Change the materials, shapes and lighting below to make your own design. The lighting stays
fixed while the knob turns, so shadows and highlights are right in every frame.

Setup:  python3.13 -m pip install bpy pillow      (Blender as a module; no GPU needed)
Usage:  python3.13 blender_knob.py [frames] [size_px] [samples] [out_dir]
        e.g. NO_SHADOW=1 python3.13 blender_knob.py 128 160 32 out
NO_SHADOW=1 leaves the shadow out (recommended): a baked shadow only looks right on the panel
colour it was made for and makes the file several times larger.
Writes out_dir/frames/fNNN.png and the vertical strip out_dir/knob_<frames>x<size>.png.
Sweep: 300 degrees, frame 0 at 7 o'clock, last frame at 5 o'clock (clockwise).
Then finish the frames with finish_strip.py (clean alpha, 256 colours) and embed the strip
with embed_resource.py.
"""
import math
import os
import sys
import time

import bpy
import bmesh
from PIL import Image

FRAMES = int(sys.argv[1]) if len(sys.argv) > 1 else 128
SIZE = int(sys.argv[2]) if len(sys.argv) > 2 else 128
SAMPLES = int(sys.argv[3]) if len(sys.argv) > 3 else 64
OUT = sys.argv[4] if len(sys.argv) > 4 else "out"
ANGLE_RANGE = math.radians(300.0)  # total sweep, centred on 12 o'clock

os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def material(name, colour, metallic=0.0, roughness=0.5, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*colour, 1.0)
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Roughness"].default_value = roughness
    p.inputs["Coat Weight"].default_value = coat
    return m


def bevel(obj, width, segments=3):
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    obj.modifiers.new("Normals", "WEIGHTED_NORMAL")
    for poly in obj.data.polygons:
        poly.use_smooth = True


def knurled_cylinder(name, radius, depth, z, ridges, ridge_depth):
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=ridges * 2,
                          radius1=radius, radius2=radius, depth=depth)
    for v in bm.verts:
        a = math.atan2(v.co.y, v.co.x)
        idx = round(a / (math.pi / ridges))
        if idx % 2 and abs(math.hypot(v.co.x, v.co.y) - radius) < 1e-4:
            v.co.x *= 1.0 - ridge_depth
            v.co.y *= 1.0 - ridge_depth
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location.z = z
    scene.collection.objects.link(obj)
    return obj


# --- knob -------------------------------------------------------------------
knob = bpy.data.objects.new("Knob", None)
scene.collection.objects.link(knob)

body_mat = material("Body", (0.018, 0.018, 0.02), roughness=0.38, coat=0.5)
cap_mat = material("Cap", (0.01, 0.01, 0.011), roughness=0.42, coat=0.35)
ring_mat = material("Ring", (0.85, 0.85, 0.86), metallic=1.0, roughness=0.22)
pointer_mat = material("Pointer", (0.92, 0.9, 0.85), roughness=0.4)

skirt = knurled_cylinder("Skirt", 1.0, 0.42, 0.21, 24, 0.06)
bevel(skirt, 0.03, 3)
skirt.data.materials.append(body_mat)

bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.76, depth=0.06, location=(0, 0, 0.46))
ring = bpy.context.object
bevel(ring, 0.025, 3)
ring.data.materials.append(ring_mat)

bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.72, depth=0.14, location=(0, 0, 0.53))
cap = bpy.context.object
bevel(cap, 0.05, 4)
cap.data.materials.append(cap_mat)

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.42, 0.605))
pointer = bpy.context.object
pointer.scale = (0.045, 0.52, 0.012)
bpy.ops.object.transform_apply(scale=True)
bevel(pointer, 0.008, 2)
pointer.data.materials.append(pointer_mat)

for o in (skirt, ring, cap, pointer):
    o.parent = knob

# --- shadow catcher ---------------------------------------------------------
# NO_SHADOW=1 renders a clean cut-out (no baked shadow), which suits any panel colour and
# compresses far smaller; the GUI adds its own shadow with the Slider's shadow / glow settings.
if os.environ.get("NO_SHADOW") != "1":
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0))
    bpy.context.object.is_shadow_catcher = True

# --- fixed lighting ---------------------------------------------------------
def area(name, loc, energy, size, rot):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.size = size
    obj = bpy.data.objects.new(name, data)
    obj.location = loc
    obj.rotation_euler = rot
    scene.collection.objects.link(obj)

area("Key", (-2.5, 2.5, 4.0), 250, 2.5, (math.radians(-35), math.radians(-35), 0))
area("Fill", (3.0, -1.0, 3.0), 60, 4.0, (math.radians(15), math.radians(40), 0))
area("Rim", (0.0, -3.5, 1.5), 80, 2.0, (math.radians(70), 0, 0))

world = bpy.data.worlds.new("World")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.05, 0.05, 0.06, 1)
scene.world = world

# --- camera -----------------------------------------------------------------
cam_data = bpy.data.cameras.new("Cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 2.35
cam = bpy.data.objects.new("Cam", cam_data)
cam.location = (0, 0, 10)
scene.collection.objects.link(cam)
scene.camera = cam

# --- render settings --------------------------------------------------------
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = SAMPLES
scene.cycles.use_denoising = True
scene.render.film_transparent = True
scene.render.resolution_x = SIZE
scene.render.resolution_y = SIZE
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.view_settings.view_transform = "AgX"

t0 = time.time()
paths = []
for i in range(FRAMES):
    t = i / (FRAMES - 1)
    knob.rotation_euler.z = ANGLE_RANGE * 0.5 - t * ANGLE_RANGE  # clockwise
    p = os.path.join(OUT, "frames", f"f{i:03d}.png")
    scene.render.filepath = p
    bpy.ops.render.render(write_still=True)
    paths.append(p)
elapsed = time.time() - t0

strip = Image.new("RGBA", (SIZE, SIZE * FRAMES))
for i, p in enumerate(paths):
    strip.paste(Image.open(p), (0, i * SIZE))
strip.save(os.path.join(OUT, f"knob_{FRAMES}x{SIZE}.png"))
print(f"RENDERED {FRAMES} frames at {SIZE}px, {SAMPLES} spp in {elapsed:.1f}s")
