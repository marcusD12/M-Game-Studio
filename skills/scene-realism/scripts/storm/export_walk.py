"""Read-only export of animated geometry and evaluated pose samples for the lightweight renderer."""
import bpy as b, sys, os, json, struct, numpy as np, math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from surfaces import palette
from mathutils import Vector
D=b.data;s=b.context.scene
out=Path(sys.argv[sys.argv.index('--')+1]);out.mkdir(exist_ok=True,parents=True)
os.chdir(out)
if Path('walk.bin').exists():raise FileExistsError('Use a new folder for the shot')
data=open('walk.bin','wb')
def write(a):np.asarray(a,'<f4').tofile(data)
def integer(*a):np.asarray(a,'<i4').tofile(data)
def read(items,key,n,T='f'):
    a=np.empty(n*len(items),T);items.foreach_get(key,a);return a.reshape(-1,n)
keys=list(palette)+['Rain']
integer(len(keys))
for name in keys:
    color,rough,size,_=palette.get(name,((.6,.69,.8),.4,1,None))
    write([*color,rough,D.materials[name].get('tile_m',size)])
    for channel in ['base','rough','normal']:
        if name=='Rain':integer(0);continue
        im=D.images[name+' • '+channel]
        assert im.packed_file
        n=im.size[0]
        pixels=np.empty(n*n*4,'f');im.pixels.foreach_get(pixels)
        step=max(1,n//512)
        integer(n//step)
        np.rint(pixels.reshape(n,n,4)[::step,::step,:3].clip(0,1)*255).astype('uint8').tofile(data)
exr=next(i for i in D.images if i.name.endswith('.exr'))
assert exr.packed_file
pixels=np.empty(exr.size[0]*exr.size[1]*4,'f');exr.pixels.foreach_get(pixels)
integer(*exr.size);write(pixels.reshape(-1,4)[:,:3].clip(0,3))
objs=[];meshes=[];moving=[]
for o in s.objects:
    if o.type!='MESH' or o.hide_render:continue
    if o.location.length>48 or o.location.y<-7:continue
    me=o.data
    if me not in meshes:meshes.append(me)
    if o.animation_data:moving.append(o)
    else:objs.append(o)
integer(len(meshes))
for me in meshes:
    me.calc_loop_triangles()
    xyz=read(me.vertices,'co',3);norm=read(me.vertices,'normal',3)
    tri=read(me.loop_triangles,'vertices',3,'i')
    ids=np.array([keys.index(m.name) for m in me.materials],np.int32)
    mats=ids[read(me.loop_triangles,'material_index',1,'i')]
    uv=np.zeros((len(me.vertices),2),'f')
    uv[read(me.loops,'vertex_index',1,'i').ravel()]=read(me.uv_layers.active.data,'uv',2)
    integer(len(xyz),len(tri));write(np.hstack((xyz,norm,uv)));integer(*[np.hstack((tri,mats))])
def output(o):
    k=0 if o in moving or o.name in ('Trail','floor') else 1
    if o.name in ('Ruts','Rain cell') or 'landing' in o:k=4
    integer(meshes.index(o.data),k);write(o.matrix_world)
integer(len(objs),len(moving))
for o in objs:output(o)
frames=[];snap=[];face_min=10
cam=s.camera;last=None
for frame in range(1,241):
    s.frame_set(frame)
    write(cam.matrix_world.inverted())
    for o in moving:output(o)
    pose=[];feet={};events=[]
    for o in moving:
        if 'landing' in o:
            if frame==o['landing'] and o.scale.x>0:events.append('R' if o['boot']==1 else 'L')
            continue
        if o.name!='Rain cell':
            pose.extend(x for row in o.matrix_world for x in row)
    root=D.objects['01 | Ochre shell'].location
    for side,sgn in [('L',-1),('R',1)]:
        boot=D.objects['Boot '+str(sgn)];tip=boot.matrix_world@Vector((0,0,-.095))
        planted=((frame-1+(15 if sgn==-1 else 0))%30)<=18
        feet[side]=dict(point=list(tip),down=planted,wet=True)
        knee=D.objects['Calf '+str(sgn)].location
        hip=D.objects['Thigh '+str(sgn)].location
        face_min=min(face_min,knee.y-(hip.y+boot.location.y)*.5)
    signature=np.array(pose,dtype='<f4').tobytes().hex()
    frames.append(dict(frame=frame,pose=signature,camera=[x for row in cam.matrix_world for x in row],vfov=math.degrees(cam.data.angle_y),root=list(root),feet=feet,splashes=events))
    if frame%30==0:print('Extracted',frame,flush=True)
data.close()
json.dump(frames,open('frames.json','w'))
print('Mesh sets, static, animated, minimum forward knee offset m:',len(meshes),len(objs),len(moving),face_min)
