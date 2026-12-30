"""Generate an original snow study in a fresh Blender process. Units are meters."""
import bpy, math, sys, json
from pathlib import Path
from mathutils import Vector
from math import sin,cos,exp
args=sys.argv[sys.argv.index('--')+1:]
out=Path(args[0]).resolve();out.mkdir(parents=True,exist_ok=False)
steps=json.loads(Path(args[1]).read_text()) if len(args)>1 else [[.21*i+.13*(-1)**i,.55*i,-.37+.14*(-1)**i] for i in range(-5,6)]
assert all(len(p)==3 and all(math.isfinite(v) for v in p) for p in steps)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.resolution_x=850;s.render.resolution_y=650;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Cold skylight');s.world.color=(.21,.34,.58)
def stamp(x,y):
 h=0
 for a,b,t in steps:
  if abs(x-a)>.23 or abs(y-b)>.23:continue
  u=(x-a)*cos(t)+(y-b)*sin(t);v=-(x-a)*sin(t)+(y-b)*cos(t)
  r=((u/(.054+.007*sin(20*v)-.013*exp(-((v+.04)/.031)**2)))**4+(v/.153)**4)**.25
  tread=.016 if (v+.43*abs(u))%.044<.018 else 0
  z=(-.061+tread+.036*exp(-((v+.04)/.025)**2))*min(1,max(0,(1.08-r)*5))+.009*exp(-((r-1.11)/.122)**2)
  h=min(h,z) if min(h,z)<0 else max(h,z)
 return h
N=540
verts=[];faces=[];delta=[]
for j in range(N+1):
 y=(j/N-.5)*5
 for i in range(N+1):
  x=(i/N-.5)*5
  z=.018*sin(6*x+2*y)+.011*sin(9*y-4*x)+.004*sin(24*x+sin(18*y))+.002*sin(94*y+11*x)
  verts.append((x,y,z));delta.append(stamp(x,y))
  if i and j:
   k=len(verts)-1;faces.append((k-N-2,k-N-1,k,k-1))
m=bpy.data.meshes.new('Snow grid');m.from_pydata(verts,[],faces);m.update()
o=bpy.data.objects.new('Snow | depth control',m);s.collection.objects.link(o)
m.polygons.foreach_set('use_smooth',[True]*len(faces))
o.shape_key_add(name='Undisturbed');key=o.shape_key_add(name='Foot pressure')
for p,d in zip(key.data,delta):p.co.z+=d
mat=bpy.data.materials.new('Snow crystals');mat.use_nodes=True;m.materials.append(mat)
n=mat.node_tree.nodes;link=mat.node_tree.links.new;b=n.get('Principled BSDF');b.inputs['Base Color'].default_value=(.81,.89,1,1);b.inputs['Roughness'].default_value=.68
noise=n.new('ShaderNodeTexNoise');noise.location=(-700,0);noise.inputs['Scale'].default_value=480
bump=n.new('ShaderNodeBump');bump.location=(-410,0);bump.inputs['Distance'].default_value=.0018;bump.inputs['Strength'].default_value=.45
link(noise.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],b.inputs['Normal'])
bpy.ops.object.light_add(type='SUN');sun=bpy.context.object;sun.rotation_euler=Vector((1,-.28,-.38)).to_track_quat('-Z','Y').to_euler();sun.data.energy=6;sun.data.color=(1,.76,.53);sun.data.angle=.15
bpy.ops.object.camera_add(location=(.35,-2.5,2.4));s.camera=bpy.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=2.22;s.camera.rotation_euler=(-s.camera.location).to_track_quat('-Z','Y').to_euler()
for k,name in enumerate(['Before','After']):
 key.value=k;s.render.filepath=str(out/(name+'.png'));bpy.ops.render.render(write_still=True)
s.render.filepath='//Preview.png';bpy.ops.wm.save_as_mainfile(filepath=str(out/'Snow.blend'),compress=True)
