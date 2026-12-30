"""Run only with blender -b --factory-startup in an isolated test process."""
import bpy as b,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from scene_check import inspect
s=b.context.scene;s.frame_start=1;s.frame_end=61
cam=s.camera;cam.rotation_euler=(0,0,0);cam.location=(0,0,5)
s.frame_set(9,subframe=.25)
base=inspect(s,'Cube');assert not base['review'],base
for i,z in [(1,5),(16,0),(31,5),(61,5)]:
 cam.location=(0,0,z);cam.keyframe_insert('location',frame=i)
b.ops.mesh.primitive_cube_add(location=(0,0,3));wall=b.context.object;wall.scale=(10,10,.12);wall.data.materials.append(b.data.materials.new('opaque'))
s.frame_set(9,subframe=.25);v=inspect(s,'Cube');print(v['review'])
assert s.frame_current==9 and s.frame_subframe==.25
assert v['camera_path']['frames']==61 and [16,'outside','Cube'] in v['camera_path']['events']
assert any(k=='crossing' for f,k,n in v['camera_path']['events'])
assert any(k=='sightline' for f,k,n in v['camera_path']['events'])
from scene_check import material_report
m=b.data.materials.new('Sample');m.use_nodes=True
p=m.node_tree.nodes.get('Principled BSDF')
assert len(material_report([m])[0]['review'])==3
for key in ['Base Color','Roughness','Normal']:
    tex=m.node_tree.nodes.new('ShaderNodeTexImage')
    im=b.data.images.new(key,8,8);tex.image=im
    if key!='Base Color':im.colorspace_settings.name='Non-Color'
    out=tex.outputs[0]
    if key=='Normal':
        normal=m.node_tree.nodes.new('ShaderNodeNormalMap')
        m.node_tree.links.new(out,normal.inputs['Color']);out=normal.outputs[0]
    m.node_tree.links.new(out,p.inputs[key])
assert not material_report([m])[0]['review']
im.colorspace_settings.name='sRGB'
assert material_report([m])[0]['review']
print('Camera and material controls passed')
