# Set Materials Unique
#
#     Coded by Lofty
#
#     This is a short script to walk through every selected object
#     in a scene and set the materials to single user.
#
import bpy

if bpy.ops.object.mode_set.poll():
    bpy.ops.object.mode_set(mode='OBJECT')

ocount = 0
mcount = 0

for obj in bpy.context.selected_objects:
    if obj.type == 'MESH':
        ocount += 1
        for slot in obj.material_slots:
            if slot.material and slot.material.users > 1:
                slot.material = slot.material.copy()
                mcount += 1

print(f"{mcount} materials made unique for {ocount} objects.")
