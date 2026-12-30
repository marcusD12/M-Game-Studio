"""Render one stride from the side in a disposable process. Never save the input."""
import bpy as b, sys
from pathlib import Path
from mathutils import Vector
D=b.data;s=b.context.scene;cam=s.camera;cam.animation_data_clear()
cam.data.type='ORTHO';cam.data.ortho_scale=2.12
cam.rotation_quaternion=Vector((-1,0,-.055)).to_track_quat('-Z','Y')
for o in list(s.objects):
    if o.type=='MESH' and (not o.animation_data or 'landing' in o or o.name=='Rain cell'):o.hide_render=True
b.ops.mesh.primitive_plane_add(size=100)
ground=b.context.object;mat=D.materials.new('Studio');mat.use_nodes=True
p=mat.node_tree.nodes.get('Principled BSDF');p.inputs[0].default_value=(.24,.285,.30,1);p.inputs['Roughness'].default_value=.92
ground.data.materials.append(mat)
s.world.use_nodes=False;s.world.color=(.56,.63,.74)
s.cycles.samples=12;s.render.resolution_x=360;s.render.resolution_y=480
s.render.resolution_percentage=100;s.render.use_persistent_data=True
folder=Path(sys.argv[sys.argv.index('--')+1]).resolve();folder.mkdir(exist_ok=False)
for j in range(8):
    k=j*30/8;s.frame_set(1+int(k),subframe=k%1)
    cam.location=(3,D.objects['01 | Ochre shell'].location.y,1.08)
    s.render.filepath=str(folder/f'step-{j+1}.png')
    b.ops.render.render(write_still=True)
