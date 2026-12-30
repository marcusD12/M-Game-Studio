import bpy as B,random,math,sys,os
from math import *
from mathutils import Vector as V
from pathlib import Path
if not B.app.background or '--' not in sys.argv:raise RuntimeError('Run in a fresh background process with a new output directory')
out=Path(sys.argv[sys.argv.index('--')+1]).resolve();out.mkdir(parents=True,exist_ok=False)
B.ops.wm.read_factory_settings(use_empty=True)
S=B.context.scene; R=S.render;random.seed(31);U=random.uniform
S.render.engine='CYCLES';C=S.cycles;C.samples=24;C.use_denoising=False;C.max_bounces=3;C.diffuse_bounces=1;C.glossy_bounces=2;C.sample_clamp_indirect=7;C.use_adaptive_sampling=False
R.resolution_x=480;R.resolution_y=600;R.resolution_percentage=100;R.fps=15;R.use_persistent_data=True
S.world=B.data.worlds.new('Midnight');S.world.color=(.055,.083,.21);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
def mat(n,c,r=.38,m=0,e=0):
 a=B.data.materials.new(n);a.use_nodes=True;p=a.node_tree.nodes.get('Principled BSDF').inputs
 for k,v in [('Base Color',(*c,1)),('Roughness',r),('Metallic',m),('Emission Color',(*c,1)),('Emission Strength',e)]:p[k].default_value=v
 return a
paint=mat('Tangerine enamel',(.99,.206,.014),.21,.56);p=paint.node_tree.nodes.get('Principled BSDF').inputs;p['Coat Weight'].default_value=1;p['Coat Roughness'].default_value=.08
black=mat('Carbon',(.009,.011,.018),.25,.44);glass=mat('Polarized',(.011,.026,.046),.085,.76);rub=mat('Tread',(.013,.014,.017),.58);steel=mat('Alloy',(.37,.39,.45),.23,.85);red=mat('Stop',(1,.008,.001),.2,0,4);strip=mat('Diode',(1,.06,.008),.2,0,9)
pink=mat('Fuchsia',(1,.009,.38),.25,0,8);cyan=mat('Ice',(.034,.49,1),.2,0,4);gold=mat('Amber',(1,.47,.13),.2,0,2);iv=mat('Ivory',(1,.82,.62),.2,0,4);wall=mat('Stucco',(.52,.46,.54));dark=mat('Slate',(.052,.057,.118));leaf=mat('Leaf',(.018,.09,.047),.43);wood=mat('Bark',(.085,.038,.023))
road=mat('Rain',(.024,.027,.039),.12,.18)
tree=road.node_tree;nd=tree.nodes;link=tree.links.new;tex=nd.new('ShaderNodeTexCoord');bs=nd.get('Principled BSDF')
def noise(scale):
 a=nd.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=scale;a.inputs['Detail'].default_value=5;link(tex.outputs['Object'],a.inputs[0]);return a.outputs[0]
r=nd.new('ShaderNodeValToRGB');a,b=r.color_ramp.elements;a.position=.535;b.position=.66;a.color=(.043,)*3+(1,);b.color=(.43,)*3+(1,);link(noise(.7),r.inputs[0]);link(r.outputs[0],bs.inputs['Roughness'])
bump=nd.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.0007;bump.inputs['Strength'].default_value=.32;link(noise(69),bump.inputs['Height']);link(r.outputs[0],bump.inputs['Strength']);link(bump.outputs[0],bs.inputs['Normal'])
def mesh(m,v,f,be=0,smooth=False):
 d=B.data.meshes.new(m.name);d.from_pydata(v,[],f);d.materials.append(m);o=B.data.objects.new(m.name,d);S.collection.objects.link(o)
 if smooth:d.polygons.foreach_set('use_smooth',[True]*len(f))
 if be:
  mod=o.modifiers.new('Edges','BEVEL');mod.width=be;mod.segments=3;mod.harden_normals=True
 return o
compact='--compact' in sys.argv[sys.argv.index('--')+2:]
templates={}
def box(m,p,size,be=0,rot=(0,0,0)):
 key=(m,tuple(size),be)
 if compact and key in templates:
  o=templates[key].copy();S.collection.objects.link(o);o.location=p;o.rotation_euler=rot;return o
 x,y,z=[h/2 for h in size];o=mesh(m,[(i*x,j*y,k*z) for k in (-1,1) for j in (-1,1) for i in (-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)],be);templates[key]=o;o.location=p;o.rotation_euler=rot;return o
def tube(m,pts,w):
 d=B.data.curves.new('Line','CURVE');d.dimensions='3D';d.bevel_depth=w;d.bevel_resolution=1;d.use_fill_caps=True;l=d.splines.new('POLY');l.points.add(len(pts)-1)
 for a,p in zip(l.points,pts):a.co=(*p,1)
 o=B.data.objects.new(m.name,d);S.collection.objects.link(o);d.materials.append(m);return o
def light(p,t,c,power,size):
 d=B.data.lights.new('Softbox','AREA');d.energy=power;d.color=c;d.shape='DISK';d.size=size;o=B.data.objects.new('Light',d);S.collection.objects.link(o);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
def skin(m,sections,be=.014):
 n=len(sections[0]);q=len(sections);return mesh(m,sum(sections,[]),[list(range(n)),list(reversed(range((q-1)*n,q*n)))]+[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(q-1) for i in range(n)],be)
# sculpted fastback
rows=[(-2.23,.94,.85),(-2.02,1.04,.91),(-1.51,1.087,.954),(-1.15,1.07,.919),(-.72,1.012,.867),(.28,.99,.819),(.95,1.035,.854),(1.39,1.047,.894),(1.78,1.02,.802),(2.19,.912,.601),(2.29,.772,.508)]
skin(paint,[[(x*w,y,z) for x,z in [(-.86,.19),(.86,.19),(.987,.4),(1,h-.08),(.87,h),(.55,h-.038),(0,h-.049),(-.55,h-.038),(-.87,h),(-1,h-.08),(-.987,.4)]] for y,w,h in rows],.032)
def roof(m,rr):
 skin(m,[[(x*w,y,z) for x,z in [(-1,.78),(1,.78),(.98,.86),(.82,h-.045),(.65,h),(-.65,h),(-.82,h-.045),(-.98,.86)]] for y,w,h in rr],.025)
roof(glass,[(-1.84,.77,.94),(-.71,.85,1.277),(-.28,.88,1.323),(.29,.879,1.29),(1.22,.84,.859)])
box(paint,(-.0,-.243,1.305),(1.29,.91,.057),.027,(0,0,0))
for s in [-1,1]:
 tube(paint,[(s*x,y,z) for x,y,z in [(.87,-1.96,.89),(.72,-.68,1.263),(.68,-.46,1.30),(.682,.24,1.275),(.83,1.19,.85)]],.039)
 tube(black,[(s*.86,-.57,.84),(s*.712,-.51,1.25)],.042)
 tube(black,[(s*.89,.84,.83),(s*1.078,.71,.925)],.032);box(paint,(s*1.12,.68,.956),(.236,.176,.107),.05)
 box(black,(s*.97,0,.185),(.115,3.8,.079),.032)
 tube(black,[(s*x,y,z) for x,y,z in [(1.02,-.72,.84),(1.048,-.94,.39),(1,.6,.35),(1.028,.88,.815)]],.008)
 mesh(black,[(s*1.07,-1,.76),(s*1.055,-.88,.34),(s*1.016,-.24,.72)],[(0,1,2)])
 for y in [-1.427,1.405]:
  def disk(m,x,r,w):
   B.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=w,location=(s*x,y,.405),rotation=(0,pi/2,0));o=B.context.object;o.data.materials.append(m);mod=o.modifiers.new('lip','BEVEL');mod.width=.012;mod.segments=3
  disk(black,1.03,.453,.115);disk(rub,1.072,.406,.089);disk(steel,1.12,.323,.012);disk(black,1.128,.311,.01);disk(steel,1.138,.19,.012);disk(black,1.155,.076,.035)
  for j in range(10):
   t=j*pi/5;box(steel,(s*1.15,y+.18*cos(t),.405+.18*sin(t)),(.027,.266,.027),.01,(t+.18,0,0))
  tube(paint,[(s*1.078,y+.456*cos(j*pi/30),.405+.456*sin(j*pi/30)) for j in range(31)],.016)
for j in range(7):box(black,(0,-1.81+j*.134,.959+j*.041),(1.31-j*.032,.118,.033),.009,(.22,0,0))
box(black,(0,-2.239,.65),(1.87,.079,.239),.038)
box(black,(0,-2.252,.307),(1.749,.103,.228),.052)
for i in range(-19,20):box(steel,(i*.046,-2.282,.63),(.006,.01,.095),0,(0,.44,0))
for s in [-1,1]:
 for j in range(3):tube(red,[(s*.15,-2.286,.723-j*.019),(s*.843,-2.286,.723-j*.019),(s*.91,-2.286,.677-j*.019)],.008)
 tube(strip,[(0,-2.286,.747),(s*.877,-2.286,.747),(s*.945,-2.269,.694),(s*1.027,-2.01,.71)],.009)
 box(steel,(s*.683,-2.32,.332),(.29,.112,.085),.031);box(black,(s*.683,-2.382,.332),(.253,.015,.061),.007)
 for j in range(3):box(black,(s*(.23+j*.113),-2.27,.21),(.018,.24,.135))
box(steel,(0,-2.319,.404),(.379,.03,.139),.009)
box(black,(0,-2.212,.832),(1.928,.15,.043),.02)
box(black,(0,0,.159),(1.86,4.35,.098),.04)
box(road,(0,0,-.06),(65,91,.12))
for x in [-2.4,-2.61]:box(mat('Traffic',(.75,.49,.055),.21),(x,0,.002),(.077,60,.004))
for j in range(-4,7):box(wall,(2.25,5*j,.001),(.098,2.4,.003))
for x in [-8.5,8.5]:box(dark,(x,0,.084),(5.5,82,.17))
for j in range(-5,17):box(wall,(-5.84,j*1.5,.128),(.2,1.485,.252),.018)
for k in range(-1,4):
 y=3+9*k;h=[11,8,14,9,13][k];box(wall,(-13,y,h/2),(7,8.94,h),.16)
 for i in range(3):
  box(glass,(-9.43,y-2.9+i*2.9,1.745),(.16,2.73,3))
  for j in range(3):box(random.choice([cyan,gold,pink]),(-9.29,y-4+i*2.9+j*.96,1.7),(.035,.023,2.7))
 for z in range(5,h,2):
  for j in range(5):
   yy=y-3.5+1.75*j;box(random.choice([dark,dark,glass,gold]),(-9.475,yy,z),(.16,1.11,1.425))
   for dz in [-.79,.15]:box(wall,(-9.33,yy,z+dz),(.2,1.27,.086))
 for z in [3.3,3.55,h-.44,h-.22]:
  box(wall,(-9.21,y,z),(.9,9,.164));box(pink if k%2==0 else cyan,(-8.749,y,z),(.049,8.92,.082))
 light((-7.6,y,3.8),(-9,y,5),(.99,.025,.281) if k%2==0 else (.074,.3,1),305,4)
 for j in range(3):
  yy=y+U(-4,4);x=U(-8.7,-6.8);h1=U(1.51,1.86)
  tube(black,[(x,yy,.17),(x,yy,h1)],.108);box(random.choice([dark,wall,black]),(x,yy,1.13),(.295,.37,.64),.1)
  for s in [-1,1]:tube(black,[(x,yy,.85),(x+.12*s,yy+.15*s,.168)],.076)
# Preserve the original street population and palm seed across skyline revisions.
legacy=random.Random();legacy.setstate(random.getstate())
for _ in range(11):
 legacy.uniform(8,29)
 for _ in range(23):
  legacy.choice([0,1,2]);legacy.uniform(-1.6,1.6);legacy.uniform(1,9)
legacy_state=legacy.getstate()
# Assemble real solids by material per block, retaining windows at distance.
rng=random.Random(920)
frame=mat('Anodized silver',(.29,.335,.45),.35,.4,.14)
masonry=mat('Limestone',(.44,.41,.53),.67,0,.19)
bronze=mat('Champagne',(.55,.32,.16),.34,.5,.18)
slab=mat('Concrete',(.125,.138,.235),.59,0,.21)
panes=[mat('Suite %02d'%i,c,.26,.17,e) for i,(c,e) in enumerate([
 ((.044,.085,.20),.46),((.075,.14,.24),.4),((1,.52,.24),1.85),((1,.73,.46),.8),((.27,.55,1),1.18),((.75,.39,.45),.72)])]
edge=mat('Ice trim',(.17,.55,1),.3,0,2.4)
rosy=mat('Rose trim',(1,.09,.39),.3,0,2.1)
def block(m,p,sz):
 v,f=batches.setdefault(m,([],[]));n=len(v)
 v.extend([(p[0]+a*sz[0]/2,p[1]+b*sz[1]/2,p[2]+c*sz[2]/2) for c in (-1,1) for b in (-1,1) for a in (-1,1)])
 f.extend(tuple(n+i for i in q) for q in [(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)])
def flush(tag):
 for m,(v,f) in batches.items():
  ob=mesh(m,v,f);ob.name=tag+' | '+m.name
 batches.clear()
batches={}
for k,(x,y,width,floors) in enumerate([(-29,27,6,9),(-22,26,6,6),(-15,30,7,11),(-8,26,6,5),(-1,30,6,8),(6,26,6,6),(13,29,6,8)]):
 step=2.65;h=floors*step;depth=6;trim=[edge,rosy,bronze][k%3]
 block(slab,(x,y+3,h/2),(width,depth,h))
 for side in (-1,0,1):
  span=depth if side else width
  def facade(m,u,a,z,w,b,c):
   if side:block(m,(x+side*(width/2+a),y+depth/2+u,z),(b,w,c))
   else:block(m,(x+u,y-a,z),(w,b,c))
  for j in range(5):facade(masonry if k%2 else frame,(j-2)*span/4,.14,h/2,.112,.29,h)
  for j in range(floors):
   z=(j+.5)*step
   facade(frame,0,.17,z-1.21,span,.37,.16)
   facade(bronze,0,.2,z+1.01,span,.19,.078)
   for i in range(4):
    u=(i-1.5)*span/4;w=span/4-.18
    panel=rng.choice([0,0,0,1,1,1,2,3,4,5])
    facade(black,u,.031,z,w+.06,.054,1.97)
    facade(panes[panel],u,.078,z,w,.049,1.82)
    facade(slab,u+.13,.119,z,.05,.08,1.84)
    if panel>1:facade(slab,u-.36,.114,z,.19,.025,1.83)
    if panel>1:
     facade(bronze,u,.15,z-.54,w,.035,.037)
     for fold in range(3):facade(slab,u+.49-fold*.051,.118,z,.032,.02,1.79)
    if rng.random()<.28:
     for l in range(4):facade(frame,u,.15,z+.82-l*.12,w,.068,.045)
   if k%2 or j%3==0:
    facade(masonry,0,.37,z-1.12,span,.78,.128)
    facade(frame,0,.76,z-.39,span,.052,.061)
    for l in range(9):facade(frame,(l-4)*span/8,.76,z-.75,.032,.04,.72)
  facade(trim,0,.22,h-.21,span,.49,.073)
  facade(masonry,0,.21,h,span,.52,.19)
  facade(trim,-span/2,.305,h/2,.053,.08,h)
 block(frame,(x,y+3,h+.62),(width*.65,3,1.24))
 for j in range(5):block(slab,(x,y+1.48,h+.19*j+.23),(width*.58,.18,.086))
 block(steel,(x+1,y+3,h+1.78),(.065,.065,3.56));block(red,(x+1,y+3,h+3.57),(.14,.14,.14))
 flush('Tower %02d'%k)
for k in range(-1,4):
 y=3+9*k;h=[11,8,14,9,13][k]
 for z in range(5,h,2):
  for i in range(5):
   a=y-3.5+i*1.75
   for dy in (-.58,0,.58):block(frame,(-9.327,a+dy,z),(.095,.052,1.52))
   block(masonry,(-9.04,a,z-.81),(.94,1.62,.105))
   for dz in (-.54,-.27,-.11):block(bronze,(-8.612,a,z+dz),(.043,1.59,.04))
   for u in (-.77,0,.77):block(frame,(-8.61,a+u,z-.46),(.048,.037,.72))
 for i in range(10):block(frame,(-9.19,y-4+i*.88,1.62),(.16,.075,2.94))
 block(masonry,(-9.02,y,3.12),(1.43,8.94,.18))
 for a in [-3.6,-1.2,1.2,3.6]:
  block(bronze,(-8.53,y+a,1.62),(.145,.145,3))
  block(gold,(-8.52,y+a,2.96),(.27,.29,.12))
 for j in range(6):block(frame,(-10.2,y-3+j*1.2,h+.32),(.086,.08,.72))
 block(frame,(-10.2,y,h+.69),(.076,7.8,.083))
 flush('Hotel %02d'%k)
random.setstate(legacy_state)
# Roof terraces, light wells and corner accents
for k,(x,y,width,h) in enumerate([(-15,30,7,29.15),(-8,26,6,13.25),(-1,30,6,21.2)]):
 for i in range(3):
  block(slab,(x-1.6+i*1.6,y+2,h+1.37),(1.28,1.52,.42))
  for j in range(4):block(frame,(x-1.6+i*1.6,y+1.21,h+1.21+j*.09),(1.18,.06,.035))
 for j in range(10):block(frame,(x-2.7+j*.6,y+.135,h+.38),(.035,.035,.76))
 block(bronze,(x,y+.135,h+.74),(5.5,.07,.07))
 if k==1:
  block(dark,(x-1.6,y+.5,h+1.08),(2.6,.38,1.95))
  for j in range(3):
   pts=[(x-1.6+(.64-j*.14)*cos(2*pi*i/40),y+.275,h+1.08+(.64-j*.14)*sin(2*pi*i/40)) for i in range(41)]
   tube(pink if j==0 else rosy,pts,.035)
  for j in range(3):block(rosy,(x+3.1,y-.33-j*.04,8+j*.66),(.06,.046,8))
  for j in range(3):
   if j==0:block(frame,(x+1.87,y+.75,h+1.3),(.06,.07,2.58))
   block(steel,(x+1.87,y+.75,h+1.55+j*.36),(.91,.065,.037))
 flush('Rooftop %02d'%k)
def palm(x,y,h):
 v=V((x+.48,y,h));tube(wood,[(x,y,0),(x-.18,y,h*.42),v],.16)
 a=[];f=[]
 for j in range(20):
  t=j*2.4;d=V((cos(t),sin(t),0));side=V((-sin(t),cos(t),0));up=V((0,0,1));L=U(1.9,3.68);rise=U(.12,1.32)
  def pos(u):return v+L*(d*u+up*(rise*u-.91*u*u))
  tube(leaf,[pos(k/12) for k in range(13)],.024)
  for k in range(32):
   u=k/33;w=sin(pi*u)**.52*U(.33,.56)
   for s in [-1,1]:
    b=pos(u);tip=b+w*(side*s+d*.68-up*U(.55,1.45));n=len(a);a.extend([b,pos(u+.035),tip+d*.029,tip]);f.append((n,n+1,n+2,n+3))
  if not compact:
   mesh(leaf,a,f);a=[];f=[]
 if compact:mesh(leaf,a,f)
for i in range(9):palm(-6.19,-4+3.95*i,U(5.5,8.3))
for i in range(4):palm(6,5+5*i,7)
for y in [4,11,18]:
 tube(black,[(-5.99,y,0),(-5.99,y,4.7),(-5.4,y,5.3),(-4,y,5.3)],.048);box(iv,(-4,y,5.24),(.89,.25,.056));light((-4,y,5),(-4,y,0),(.68,.77,1),395,1.3)
for y in [4,12,19]:
 x=-4;box(dark,(x,y,.598),(1.86,4,.72),.22);box(glass,(x,y,1.02),(1.62,2.42,.78),.29)
 for s in [-1,1]:
  box(iv,(x+s*.63,y-2.055,.67),(.46,.065,.132),.026)
  for q in [-1,1]:tube(rub,[(x+s*.7,y+q*1.25,.331),(x+s*.98,y+q*1.25,.331)],.33)
 for side in (-1,1):
  box(steel,(x+side*.79,y-.62,1.07),(.037,1.31,.044))
  box(black,(x+side*.883,y-.71,1.13),(.23,.13,.099),.035)
  box(black,(x+side*.61,y-2.01,.653),(.57,.072,.225),.033)
 for n0 in range(5):box(steel,(x,y-2.018,.49+.045*n0),(.68,.036,.014))
 box(black,(x,y-2.008,.582),(.79,.027,.29))
 box(steel,(x,y-2.035,.393),(.36,.03,.105))
light((2,-4,5),(0,0,0),(.52,.6,1),380,4)
light((-4,-3,3),(0,0,.6),(1,.36,.15),450,4)
light((4,2,2),(0,0,.5),(.94,.065,.30),195,3)
light((-5,6,6),(-5,6,0),(.62,.07,1),850,5)
light((0,-2.4,.62),(0,-3,0),(1,.014,.003),8,1.6)
for ma in B.data.materials:ma.cycles.emission_sampling_method='NONE'
light((-6,1,3),(-3,0,0),(.68,.015,.42),365,3)
light((.5,-4,1.3),(0,-2,.6),(1,.54,.27),22,1.6)
for obj in S.objects:
 if obj.type=="LIGHT":obj.visible_glossy=False
B.ops.object.camera_add();cam=B.context.object;S.camera=cam;cam.data.lens=39
for i,x in [(1,4.9),(75,3.55)]:
 cam.location=(x,-7.3,1.27+.003*i);cam.rotation_euler=(V((-.35,0,1.39))-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=i);cam.keyframe_insert('rotation_euler',frame=i)
S.frame_end=75;S.frame_set(1)
S.use_nodes=True;n=S.node_tree.nodes;g=n.new('CompositorNodeGlare');g.glare_type='FOG_GLOW';g.quality='HIGH';g.threshold=1.5;g.size=7;S.node_tree.links.new(n.get('Render Layers').outputs[0],g.inputs[0]);S.node_tree.links.new(g.outputs[0],n.get('Composite').inputs[0])

R.filepath='//frames/';B.ops.wm.save_as_mainfile(filepath=str(out/'Boulevard.blend'),compress=True)
