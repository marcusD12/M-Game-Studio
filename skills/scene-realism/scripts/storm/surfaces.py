"""Generate tileable PBR maps for the 10.3 scene inside Blender. No network or add-ons."""
import bpy as b, numpy as np, math
from math import pi
D=b.data
# linear dry reflectance, roughness, tile width in metres, relief family
palette={
'bark':((.128,.074,.044),.86,1.3,'bark'),
'needles':((.035,.090,.042),.7,.45,'blade'),
'crowns':((.077,.158,.044),.69,.45,'blade'),
'grasses':((.112,.205,.048),.74,.44,'blade'),
'moss':((.087,.078,.031),.9,2.5,'floor'),
'mud':((.116,.079,.053),.76,2.5,'soil'),
'water':((.045,.049,.051),.03,1.3,'water'),
'river stones':((.144,.153,.143),.82,.74,'stone'),
'denim':((.039,.056,.065),.83,.27,'weave'),
'pack':((.084,.078,.056),.79,.24,'weave'),
'oilskin':((.93,.334,.016),.55,.29,'weave'),
'binding':((.245,.105,.029),.67,.2,'leather'),
'rubber':((.019,.025,.024),.66,.25,'leather'),
'bracken':((.28,.116,.022),.75,.41,'blade'),
'trim':((.64,.606,.466),.5,.18,'weave'),
'buckle':((.09,.106,.114),.36,.18,'metal'),
'lichen':((.128,.183,.053),.86,.52,'floor')}
def image(label,pixels,base=False):
    n=pixels.shape[0]
    im=D.images.new(label,n,n,alpha=False)
    im.colorspace_settings.name='sRGB' if base else 'Non-Color'
    arr=np.ones((n,n,4),np.float32)
    arr[:,:,:3]=np.clip(pixels,0,1)
    im.pixels.foreach_set(arr.ravel());im.update()
    im.file_format='PNG';im.pack()
    return im

def tiles(key,seed):
    color,rough,size,kind=palette[key]
    n=1024 if key in ['bark','mud','moss'] else 512 if kind in ('water','stone','floor','weave') else 256
    rng=np.random.default_rng(seed)
    y,x=np.mgrid[:n,:n].astype(np.float32)/n
    def noise(f,g=None):
        g=g or f
        grid=rng.standard_normal((g,f),dtype=np.float32)
        a=x*f;c=y*g;i=a.astype(int);j=c.astype(int);a-=i;c-=j
        a*=a*(3-2*a);c*=c*(3-2*c)
        return (grid[j,i]*(1-a)+grid[j,(i+1)%f]*a)*(1-c)+(grid[(j+1)%g,i]*(1-a)+grid[(j+1)%g,(i+1)%f]*a)*c
    lo=noise(5);mid=noise(25);hi=noise(99);grain=rng.standard_normal(x.shape,dtype=np.float32)
    h=.36*lo+.25*mid+.18*hi+.08*grain
    v=1+.38*h;power=.34;tint=np.zeros(x.shape+(3,),np.float32)
    if kind=='bark':
        w=x+.018*lo+.004*mid
        grooves=abs(np.sin(2*pi*(w*14+.06*noise(38,6))))**.32
        h=grooves+.36*noise(61,7)+.23*noise(127,26)+.24*h
        v=.36+.74*h+.10*hi
        tint[:,:,1]=np.maximum(0,noise(12,7)-1.12)*.28
        power=.86
    if kind in ('floor','stone','soil'):
        h+=.24*noise(54)+.21*noise(168)+.16*noise(247)
        v=.88+.35*h+.13*mid+.09*grain
        if kind=='floor':
            tint[:,:,1]=lo*.23;tint[:,:,0]=-.22*lo+.17*mid
            h+=.12*grain
        elif kind=='soil':
            v+=.16*noise(74)
        else:v+=.22*np.exp(-abs(hi*.28+lo+.18*mid)*18)
        power=.73 if kind!='soil' else .42
    if kind=='weave':
        ux=2*pi*72*x;uy=2*pi*72*y
        thread=np.cos(ux)*np.cos(uy)+.35*np.sin(ux+uy)
        h=.18*thread+.11*h
        v=1+.07*thread+.035*lo+.028*mid+.021*grain
        power=.31
    if kind=='blade':
        v=.95+.26*mid+.20*lo+.068*np.cos(2*pi*55*x)
        h=.09*hi+.09*np.cos(2*pi*55*x);power=.19
    if kind=='water':
        h=.08*noise(43)+.11*noise(15,35)
        for cx,cy,r in rng.random((26,3)):
            distance=np.hypot((x-cx+.5)%1-.5,(y-cy+.5)%1-.5)
            t=distance-.012-r*.056
            h+=np.cos(370*t)*np.exp(-(t/.014)**2)
        v=1+.01*lo;power=.075
    if kind=='metal':power=.05;v=1+.036*grain
    linear=np.maximum(.00001,(v[:,:,None]+tint)*np.array(color))
    srgb=np.where(linear>.0031308,1.055*linear**(1/2.4)-.055,12.92*linear)
    roughness=rough+(.003 if kind=='water' else .042)*(mid+.5*grain+.3*lo)
    a,c=[(np.roll(h,1,k)-np.roll(h,-1,k))*power for k in (1,0)]
    normal=np.stack([a,c,np.ones_like(a)],axis=2)
    normal/=np.linalg.norm(normal,axis=2)[:,:,None]
    return [image(key+' • base',srgb,True),image(key+' • rough',roughness[:,:,None]),image(key+' • normal',normal*.5+.5)]
def create_maps():
    for i,k in enumerate(palette):
        tiles(k,i+703)
    print('Generated',len(palette)*3,'packed maps',flush=True)

def unwrap(me):
    """Dominant-axis UVs in local metres for hard surfaces. Use custom UVs when present."""
    if me.uv_layers:return
    count=len(me.loops)
    if not count:return
    uv=me.uv_layers.new(name='Surface_m')
    coords=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',coords)
    idx=np.empty(count,np.int32);me.loops.foreach_get('vertex_index',idx)
    normals=np.empty(len(me.polygons)*3,np.float32);me.polygons.foreach_get('normal',normals)
    n=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('loop_total',n)
    xyz=coords.reshape(-1,3)[idx]
    axis=np.repeat(abs(normals.reshape(-1,3)).argmax(axis=1),n)
    a=np.where(axis==0,1,0);d=np.where(axis==2,1,2)
    uv.data.foreach_set('uv',np.stack([xyz[np.arange(count),a],xyz[np.arange(count),d]],axis=1).astype('f').ravel())
def graph(m):
    key=m.name
    m.use_nodes=True;t=m.node_tree;t.nodes.clear()
    def node(typ,x,y):
        a=t.nodes.new('ShaderNode'+typ);a.location=(x,y);return a
    def connect(q,s):
        if isinstance(q,b.types.NodeSocket):t.links.new(q,s)
        else:s.default_value=q
    def mathop(op,a,c,x,y):
        z=node('Math',x,y);z.operation=op;connect(a,z.inputs[0]);connect(c,z.inputs[1]);return z.outputs[0]
    def blend(a,c,k,x,y,mode='MIX'):
        z=node('MixRGB',x,y);z.blend_type=mode
        for s,q in zip(z.inputs,(k,a,c)):connect(q,s)
        return z.outputs[0]
    tex=node('TexCoord',-2020,360)
    scale=node('VectorMath',-1810,350);scale.operation='SCALE'
    connect(tex.outputs['UV'],scale.inputs[0]);scale.inputs['Scale'].default_value=1/palette[key][2]
    def tileset(name,x,y):
        maps=[]
        for i,k in enumerate(['base','rough','normal']):
            n=node('TexImage',x,y-i*310);n.image=D.images[name+' • '+k]
            connect(scale.outputs[0],n.inputs[0]);maps.append(n.outputs[0])
        return maps
    maps=tileset(key,-1460,860)
    pos=node('NewGeometry',-2300,-320).outputs[0]
    if key=='mud':
        # Trail attribute is the lateral distance from the center, in meters.
        width=node('Attribute',-1530,-1170);width.attribute_name='trail_offset'
        edge=node('TexNoise',-1540,-860);edge.inputs['Scale'].default_value=3.1;connect(pos,edge.inputs[0])
        ragged=mathop('MULTIPLY',edge.outputs[0],.85,-1250,-930)
        ragged=mathop('ADD',ragged,width.outputs['Fac'],-1010,-960)
        z=node('MapRange',-800,-930);connect(ragged,z.inputs[0])
        z.inputs[1].default_value=1.69;z.inputs[2].default_value=2.12
        moss=tileset('moss',-1160,810)
        maps=[blend(a,c,z.outputs[0],-650,680-i*230) for i,(a,c) in enumerate(zip(maps,moss))]
    albedo,rough,normal=maps
    p=node('BsdfPrincipled',190,520)
    # Vary individual instances and avoid uniformly varnished foliage.
    obj=node('ObjectInfo',-1090,-145)
    random=mathop('MULTIPLY',obj.outputs['Random'],.41,-866,-173)
    brightness=mathop('ADD',random,.76,-610,-185)
    albedo=blend(albedo,brightness,1,-390,570,'MULTIPLY')
    if key in ['mud','bark','river stones','moss']:
        noise=node('TexNoise',-590,1080);connect(pos,noise.inputs[0]);noise.inputs['Scale'].default_value=1.27
        dark=mathop('MULTIPLY',noise.outputs[0],.74,-370,1040)
        dark=mathop('ADD',dark,.22,-170,990)
        albedo=blend(albedo,dark,1,-100,565,'MULTIPLY')
    connect(albedo,p.inputs['Base Color'])
    wet={'water':1,'mud':.60,'moss':.72,'bark':.74,'river stones':.68,'oilskin':.66,'rubber':.74,'denim':.91,'pack':.86}.get(key,.8)
    connect(mathop('MULTIPLY',rough,wet,-200,245),p.inputs['Roughness'])
    nm=node('NormalMap',-180,-70);connect(normal,nm.inputs['Color'])
    nm.inputs['Strength'].default_value={'water':.51,'mud':.65,'bark':1.32}.get(key,.85)
    connect(nm.outputs[0],p.inputs['Normal'])
    if key=='water':
        p.inputs['IOR'].default_value=1.333
        p.inputs['Specular IOR Level'].default_value=.86
    if key=='buckle':p.inputs['Metallic'].default_value=.82
    if key in ('pack','denim','binding','oilskin'):p.inputs['Sheen Weight'].default_value=.21
    if key=='oilskin':p.inputs['Coat Weight'].default_value=.14;p.inputs['Coat Roughness'].default_value=.4
    if key in ('grasses','bracken','crowns','needles','lichen'):p.inputs['Subsurface Weight'].default_value=0;p.inputs['Emission Strength'].default_value=.093;connect(albedo,p.inputs['Emission Color'])
    if key not in ('water','buckle'):
        p.inputs['Emission Strength'].default_value=.145 if key in ['oilskin','pack','denim','mud'] else .095
        connect(albedo,p.inputs['Emission Color'])
    group=node('Group',260,-140);group.node_tree=D.node_groups['Valley mist']
    connect(p.outputs[0],group.inputs[0]);connect(group.outputs[0],node('OutputMaterial',540,320).inputs[0])
    m['tile_m']=palette[key][2]
def mist():
    g=D.node_groups.new('Valley mist','ShaderNodeTree')
    for io in ['INPUT','OUTPUT']:g.interface.new_socket(name='Surface',in_out=io,socket_type='NodeSocketShader')
    def make(kind,x,y):
        n=g.nodes.new(kind);n.location=(x,y);return n
    def put(s,v):
        if isinstance(v,b.types.NodeSocket):g.links.new(v,s)
        else:s.default_value=v
    def calc(op,a,b,x,y):
        n=make('ShaderNodeMath',x,y);n.operation=op;put(n.inputs[0],a);put(n.inputs[1],b);return n.outputs[0]
    pos=make('ShaderNodeNewGeometry',-1500,440).outputs[0];sep=make('ShaderNodeSeparateXYZ',-1260,410)
    put(sep.inputs[0],pos)
    shift=make('ShaderNodeVectorMath',-1250,30);put(shift.inputs[0],pos)
    for f,dx in [(1,0),(241,1)]:
        shift.inputs[1].default_value[0]=dx;shift.inputs[1].keyframe_insert('default_value',index=0,frame=f)
    noise=make('ShaderNodeTexNoise',-990,-18);put(noise.inputs[0],shift.outputs[0]);noise.inputs['Scale'].default_value=.081
    height=calc('MAXIMUM',calc('ADD',calc('MULTIPLY',sep.outputs[2],-.067,-1040,480),1,-850,510),.29,-662,535)
    dist=make('ShaderNodeCameraData',-1210,734).outputs['View Distance']
    fall=calc('MAXIMUM',calc('SUBTRACT',dist,7,-970,780),0,-765,795)
    fog=calc('MULTIPLY',calc('MULTIPLY',height,fall,-450,615),calc('ADD',noise.outputs[0],.36,-610,90),-230,474)
    transmission=calc('EXPONENT',calc('MULTIPLY',fog,-.048,-35,456),0,146,449)
    lp=make('ShaderNodeLightPath',-120,-240)
    reflected=calc('MULTIPLY',lp.outputs['Is Glossy Ray'],.85,105,19)
    view=calc('MAXIMUM',lp.outputs[0],reflected,336,38)
    amount=calc('MULTIPLY',view,calc('SUBTRACT',1,transmission,345,447),540,337)
    direction=make('ShaderNodeNewGeometry',-920,-540).outputs['Incoming']
    dot=make('ShaderNodeVectorMath',-680,-530);dot.operation='DOT_PRODUCT'
    put(dot.inputs[0],direction);dot.inputs[1].default_value=(.32,-.944,-.074)
    glow=calc('POWER',calc('MAXIMUM',dot.outputs['Value'],0,-480,-450),24,-269,-440)
    rgb=make('ShaderNodeMixRGB',173,-234);put(rgb.inputs[0],glow)
    rgb.inputs[1].default_value=(.265,.385,.46,1);rgb.inputs[2].default_value=(1.28,1.08,.82,1)
    em=make('ShaderNodeEmission',480,-173);put(em.inputs[0],rgb.outputs[0])
    mix=make('ShaderNodeMixShader',789,240);put(mix.inputs[0],amount)
    put(mix.inputs[1],make('NodeGroupInput',515,576).outputs[0]);put(mix.inputs[2],em.outputs[0])
    put(make('NodeGroupOutput',1002,200).inputs[0],mix.outputs[0])
def light(s):
    from pathlib import Path
    src=Path(b.utils.system_resource('DATAFILES',path='studiolights/world/forest.exr'))
    if not src.is_file():src=Path('/usr/share/blender/datafiles/studiolights/world/forest.exr')
    if not src.is_file():raise FileNotFoundError('Install the CC0 forest.exr studio light from Blender')
    im=D.images.load(str(src));im.pack()
    w=s.world;w.use_nodes=True;t=w.node_tree;t.nodes.clear()
    def n(typ,x,y):
        node=t.nodes.new('ShaderNode'+typ);node.location=x,y;return node
    link=t.links.new;env=n('TexEnvironment',-395,125);env.image=im
    rot=n('Mapping',-635,50);rot.inputs[2].default_value[2]=1.06
    link(n('TexCoord',-877,0).outputs['Generated'],rot.inputs[0]);link(rot.outputs[0],env.inputs[0])
    tone=n('HueSaturation',-65,89);tone.inputs['Saturation'].default_value=.26;link(env.outputs[0],tone.inputs['Color'])
    tint=n('MixRGB',167,45);tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1
    tint.inputs[2].default_value=(.65,.85,1.,1);link(tone.outputs[0],tint.inputs[1])
    bg=n('Background',473,115);limit=n('VectorMath',370,-514);limit.operation='MINIMUM';limit.inputs[1].default_value=(3,3,3);link(tint.outputs[0],limit.inputs[0]);horizon=n('MixRGB',631,-133);horizon.inputs[2].default_value=(1.34,1.66,1.94,1)
    link(limit.outputs[0],horizon.inputs[1]);camera=n('Math',448,-335);camera.operation='MULTIPLY';camera.inputs[1].default_value=.77
    link(n('LightPath',53,-586).outputs[0],camera.inputs[0]);link(camera.outputs[0],horizon.inputs[0])
    link(horizon.outputs[0],bg.inputs[0]);bg.location=(850,160)
    adjust=n('Math',208,-230);adjust.operation='MULTIPLY_ADD';adjust.inputs[1].default_value=-.57;adjust.inputs[2].default_value=1.08
    link(n('LightPath',-32,-240).outputs[0],adjust.inputs[0]);link(adjust.outputs[0],bg.inputs[1]);link(bg.outputs[0],n('OutputWorld',1060,118).inputs[0])
    sun=D.objects['Sun'];sun.data.energy=3.8;sun.data.color=(1,.76,.49);sun.data.angle=.36
    from mathutils import Vector
    sun.rotation_euler=Vector((.56,-.88,-.71)).to_track_quat('-Z','Y').to_euler()
    # Broad sky fill to preserve coat folds under the canopy.
    a=D.lights.new('Canopy gap','AREA');a.shape='DISK';a.size=6;a.energy=146;a.color=(.73,.86,1)
    o=D.objects.new('Canopy gap',a);s.collection.objects.link(o);o.location=(2,-2.5,6)
    s['lighting_credit']='forest.exr by Greg Zaal, Poly Haven, CC0. Blender Studio Lights. Cool overcast grade.'

def puddle_sky():
    """Blend a camera-only reflection probe into the dark rut shader."""
    m=D.materials['water'];g=m.node_tree;link=g.links.new
    def add(kind,x,y):
        a=g.nodes.new('ShaderNode'+kind);a.location=(x,y);return a
    path=add('LightPath',-1740,-1410)
    inv=add('VectorMath',-1410,-1340);inv.operation='SCALE';inv.inputs['Scale'].default_value=-1
    link(g.nodes.get('Geometry').outputs['Incoming'],inv.inputs[0])
    reflect=add('VectorMath',-1140,-1280);reflect.operation='REFLECT'
    link(inv.outputs[0],reflect.inputs[0]);link(g.nodes.get('Normal Map').outputs[0],reflect.inputs[1])
    rot=add('Mapping',-881,-1280);rot.inputs[2].default_value[2]=1.06
    link(reflect.outputs[0],rot.inputs[0])
    sky=add('TexEnvironment',-622,-1290);sky.image=next(i for i in D.images if i.name.endswith('forest.exr'))
    link(rot.outputs[0],sky.inputs[0])
    lim=add('VectorMath',-260,-1330);lim.operation='MINIMUM';lim.inputs[1].default_value=(1.34,1.88,2.4)
    link(sky.outputs[0],lim.inputs[0])
    tint=add('MixRGB',30,-1310);tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1
    link(lim.outputs[0],tint.inputs[1]);tint.inputs[2].default_value=(.69,.75,.9,1)
    strength=add('Math',-180,-1020);strength.operation='MULTIPLY';strength.inputs[1].default_value=.21
    link(path.outputs[0],strength.inputs[0])
    bs=g.nodes.get('Principled BSDF')
    link(tint.outputs[0],bs.inputs['Emission Color']);link(strength.outputs[0],bs.inputs['Emission Strength'])
