"""Export the 10.5 shot for offline Embree. Read evaluated skin and keyed wind in the same frame."""
import sys,os,math,bpy as b,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from surfaces import palette
D=b.data;s=b.context.scene
if s.get('trail_revision')!='10.5':raise ValueError('Load the upgraded 10.5 trail')
dest=Path(sys.argv[sys.argv.index('--')+1]);dest.mkdir(exist_ok=True,parents=True)
file=(dest/'grove.bin').open('xb')
def integer(*x):np.asarray(x,'<i4').tofile(file)
def vec(x):np.asarray(x,'<f4').tofile(file)
def arr(items,key,n,T='f'):
    a=np.empty(n*len(items),T);items.foreach_get(key,a);return a.reshape(-1,n)
def pixels(im):
    x,y=im.size
    tmp=np.empty(x*y*4,'f');im.pixels.foreach_get(tmp)
    return tmp.reshape(y,x,4)[:,:,:3]
keys=list(palette)+['Rain'];integer(105,len(keys))
for name in keys[:-1]:
    mat=D.materials[name]
    vec([*mat.get('study_tint',(1,1,1)),mat.get('tile_m',1)])
    for c in ('base','rough','normal'):
        im=D.images[name+' • '+c];n=im.size[0]
        if n>2048 or (n&(n-1)):raise ValueError('invalid map width')
        p=pixels(im)
        if p.shape[0]!=n:p=p[np.rint(np.linspace(0,p.shape[0]-1,n)).astype(int)]
        integer(n);np.rint(p.clip(0,1)*255).astype('uint8').tofile(file)
env=next(i for i in D.images if i.name.endswith('.hdr'));integer(*env.size);vec(pixels(env))
models={};animated=[];static=[]
for o in s.objects:
    if o.hide_render:continue
    ob=o.instance_collection.objects[0] if o.instance_collection else o
    if ob.type!='MESH':continue
    if o.location.length>62 or o.location.y<-10:continue
    models[ob.data]=ob
    (animated if o.animation_data or ob.get('skin') else static).append((o,ob))
meshes=list(models)
integer(len(meshes));skins=[];canopy=[]
for m,ob in models.items():
    m.calc_loop_triangles()
    xyz=arr(m.vertices,'co',3);norm=arr(m.vertices,'normal',3)
    tri=arr(m.loop_triangles,'vertices',3,'i')
    ids=np.array([keys.index(m.name) for m in m.materials],np.int32)
    mats=ids[arr(m.loop_triangles,'material_index',1,'i')]
    uv=np.zeros((len(m.vertices),2),'f')
    uv[arr(m.loops,'vertex_index',1,'i').ravel()]=arr(m.uv_layers.active.data,'uv',2)
    kind=1 if ob.get('skin') else 2 if m.get('wind_profile') else 0
    integer(len(xyz),len(tri),kind);vec(np.hstack((xyz,norm,uv)));np.hstack((tri,mats)).astype('<i4').tofile(file)
    if kind==1:skins.append(ob)
    if kind==2:
        canopy.append(m)
        for k in m.shape_keys.key_blocks[1:]:vec(arr(k.data,'co',3)-xyz)
integer(len(static),len(animated))
for o,ob in static+animated:
    layer=1 if ob.get('hiker') else 2 if o.name=='Rain cell' else 3 if 'landing' in o else 0
    integer(meshes.index(ob.data),layer);vec(o.matrix_world)
print('prototypes, statics, animated, skin, wind',len(models),len(static),len(animated),len(skins),len(canopy),flush=True)
for f in range(1,241):
    s.frame_set(f);deps=b.context.evaluated_depsgraph_get();vec(s.camera.matrix_world.inverted())
    for o,ob in animated:vec(o.matrix_world)
    for m in canopy:vec([k.value for k in m.shape_keys.key_blocks[1:]])
    for ob in skins:
        me=ob.evaluated_get(deps).data
        if len(me.vertices)!=len(ob.data.vertices):raise ValueError('topology changed')
        vec(np.hstack((arr(me.vertices,'co',3),arr(me.vertices,'normal',3))))
    if f%20==0:print(f,flush=True)
file.close()
