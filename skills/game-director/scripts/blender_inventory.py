"""Read-only inventory of currently open Blender scene. Launch with --disable-autoexec and use a trusted copy."""
import bpy, json, sys
from pathlib import Path
out=Path(sys.argv[sys.argv.index('--')+1])
items=[]
for obj in bpy.context.scene.objects:
    if obj.type!='MESH':continue
    mesh=obj.data
    items.append(dict(name=obj.name,vertices=len(mesh.vertices),triangles=sum(len(p.vertices)-2 for p in mesh.polygons),uv_sets=len(mesh.uv_layers),scale=list(obj.scale),materials=len(obj.material_slots),empty_slots=sum(s.material is None for s in obj.material_slots)))
missing=[image.name for image in bpy.data.images if image.source=='FILE' and not image.packed_file and not Path(bpy.path.abspath(image.filepath,library=image.library)).is_file()]
with out.open('x',encoding='utf8') as fp:
    json.dump(dict(engine=bpy.app.version_string,scope='source meshes before modifiers',meshes=items,missing_images=missing),fp,indent=2)
