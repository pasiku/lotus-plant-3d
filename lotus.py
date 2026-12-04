import bpy
import math
import os

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def material(name, color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.roughness = 0.4
    return mat

green = material("Lotus Green", (0.08, 0.55, 0.25))
pink = material("Lotus Pink", (1.0, 0.45, 0.65))
yellow = material("Lotus Yellow", (1.0, 0.75, 0.05))

def uv_sphere(name, location, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32,
        ring_count=16,
        location=location
    )
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    return obj

# Stem
bpy.ops.mesh.primitive_cylinder_add(
    vertices=32,
    radius=0.08,
    depth=3,
    location=(0, 0, 1.5)
)
stem = bpy.context.object
stem.name = "Stem"
stem.data.materials.append(green)

# Leaf
uv_sphere("Leaf", (0, 0, 3.05), (1.5, 1.5, 0.08), green)

# Flower petals
for ring in range(3):
    count = 8 + ring * 4
    radius = 0.55 - ring * 0.12
    z = 3.55 + ring * 0.18

    for i in range(count):
        angle = math.radians(i * 360 / count)
        x = math.cos(angle) * radius
        y = math.sin(angle) * radius
        petal = uv_sphere(
            f"Petal_{ring}_{i}",
            (x, y, z),
            (0.18, 0.42, 0.7),
            pink
        )
        petal.rotation_euler[2] = angle
        petal.rotation_euler[1] = math.radians(25 + ring * 12)

# Flower center
uv_sphere("Flower Center", (0, 0, 4.35), (0.28, 0.28, 0.15), yellow)

# Camera
bpy.ops.object.camera_add(location=(6, -6, 7))
camera = bpy.context.object
camera.rotation_euler = (math.radians(62), 0, math.radians(45))
bpy.context.scene.camera = camera

# Lighting
bpy.ops.object.light_add(type="AREA", location=(4, -4, 8))
light = bpy.context.object
light.data.energy = 1000
light.data.size = 5

bpy.context.scene.render.engine = "BLENDER_EEVEE"
bpy.context.scene.render.resolution_x = 800
bpy.context.scene.render.resolution_y = 800
bpy.context.scene.render.filepath = os.path.abspath("lotus.png")
bpy.ops.render.render(write_still=True)
