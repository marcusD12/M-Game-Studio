"""Rebind matched PBR inputs and use local reflected geometry in the ruts."""
import bpy as b, math, json, numpy as np
from pathlib import Path
from surfaces import palette,graph
D=b.data
sets={
 'mud':('muddy_tracks','Amal Kumar',2.25,'2k'),
 'moss':('forest_floor','eye-candy.xyz',2.14,'2k'),
 'bark':('bark_brown_02','Rob Tuytel',1.,'2k'),
 'river stones':('mossy_rock','Rob Tuytel',3.,'1k'),
 'pack':('rough_linen','colormass and Rico Cilliers',.271,'1k')}
sky='overcast_soil_puresky'
def sources(path):
    for k,(asset,author,width,res) in sets.items():
        for label,suffix in [('base','diff'),('rough','rough'),('normal','nor_gl')]:
            yield k,label,asset,author,path/(asset+'_'+suffix+'_'+res+'.jpg')
    yield 'sky','environment',sky,'Jarod Guest and Sergej Majboroda',path/(sky+'_2k.hdr')
def install(folder):
    files=list(sources(folder))
    for k,c,asset,author,path in files:
        if not path.is_file():raise FileNotFoundError(path)
    assets={}
    for k,c,asset,author,path in files:
        im=D.images.load(str(path.resolve()),check_existing=False)
        if k!='sky':
            n=int(sets[k][-1][0])*1024
            if tuple(im.size)!=(n,n+2 if k=='pack' else n):raise ValueError((path,im.size))
            im.colorspace_settings.name='sRGB' if c=='base' else 'Non-Color'
        elif not im.is_float or tuple(im.size)!=(2048,1024):raise ValueError(path)
        im.pack()
        if not im.packed_file:raise ValueError(path)
        im['source']='https://polyhaven.com/a/'+asset;im['license']='CC0';im['credit']=author
        assets[k,c]=im
    for (k,c),im in assets.items():
        if k=='sky':continue
        label=k+' • '+c
        old=D.images[label];old.user_remap(im);D.images.remove(old);im.name=label
    for k in sets:
        col,r,_,kind=palette[k]
        palette[k]=(col,r,sets[k][2],kind)
        graph(D.materials[k])
    return assets['sky','environment']
def connect(t,k,x,y):
    n=t.nodes.new('ShaderNode'+k);n.location=(x,y);return n
def paint(name,tint,strength):
    m=D.materials[name];t=m.node_tree;link=t.links.new
    p=t.nodes.get('Principled BSDF')
    base=p.inputs['Base Color'];src=base.links[0].from_socket
    a=connect(t,'MixRGB',20,870);a.blend_type='MULTIPLY';a.inputs[0].default_value=1
    link(src,a.inputs[1]);a.inputs[2].default_value=(*tint,1);link(a.outputs[0],base)
    if p.inputs['Emission Color'].is_linked:link(a.outputs[0],p.inputs['Emission Color'])
    t.nodes.get('Normal Map').inputs['Strength'].default_value=strength
    m['study_tint']=list(tint)
def ground():
    t=D.materials['mud'].node_tree;link=t.links.new
    # Ground sets have distinct real sizes. All three signals use the same path edge.
    xyz=connect(t,'NewGeometry',-2640,514)
    sep=connect(t,'SeparateXYZ',-2450,1280);link(xyz.outputs[0],sep.inputs[0])
    offset=connect(t,'Attribute',-2660,1020);offset.attribute_name='lateral'
    uv=connect(t,'CombineXYZ',-2220,1120)
    link(offset.outputs['Fac'],uv.inputs[0]);link(sep.outputs[1],uv.inputs[1])
    for key in ['mud','moss']:
        size=sets[key][2];a=connect(t,'VectorMath',-1910,1330 if key=='moss' else 950);a.operation='SCALE'
        a.inputs['Scale'].default_value=1/size;link(uv.outputs[0] if key=='mud' else xyz.outputs[0],a.inputs[0])
        for node in t.nodes:
            if node.type=='TEX_IMAGE' and node.image.name.startswith(key+' • '):link(a.outputs[0],node.inputs[0])
    me=D.objects['Trail'].data
    attr=me.attributes.new('lateral','FLOAT','POINT')
    from ranger import path
    attr.data.foreach_set('value',[v.co.x-path(v.co.y) for v in me.vertices])
    # Break the straight puddle edges with two frequencies of relief. Do not disturb gait samples.
    pts=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',pts);pts=pts.reshape(-1,3)
    x,y,z=pts.T;u=x-(2.3*np.sin(.137*y)-.315*y*np.exp(-abs(y)/12))
    mask=np.exp(-((abs(u)-.91)/.31)**2)*np.clip((abs(u)-.48)*8,0,1)
    z+=mask*(.0047*np.sin(x*21+y*16)*np.cos(y*7-x*27)+.0023*np.cos(62*x+18*y)-.001)
    me.vertices.foreach_set('co',pts.ravel());me.update()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
def lighting(s,sky_image):
    w=s.world;w.name='After the squall • Overcast Soil';t=w.node_tree
    t.nodes.clear();link=t.links.new
    def add(k,x,y):return connect(t,k,x,y)
    env=add('TexEnvironment',-640,300);env.image=sky_image
    rot=add('Mapping',-900,310);rot.inputs[2].default_value[2]=-1.71
    link(add('TexCoord',-1110,310).outputs['Generated'],rot.inputs[0]);link(rot.outputs[0],env.inputs[0])
    tint=add('MixRGB',-365,280);tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1
    tint.inputs[2].default_value=(.68,.846,1.,1);link(env.outputs[0],tint.inputs[1])
    lp=add('LightPath',-575,-240);bg=add('Background',130,250)
    mul=add('Math',-215,-67);mul.operation='MULTIPLY_ADD';mul.inputs[1].default_value=-.36;mul.inputs[2].default_value=.94
    link(lp.outputs[0],mul.inputs[0]);link(mul.outputs[0],bg.inputs[1]);link(tint.outputs[0],bg.inputs[0])
    link(bg.outputs[0],add('OutputWorld',375,250).inputs[0])
    s['lighting_credit']='Overcast Soil (Pure Sky) • Jarod Guest and Sergej Majboroda • Poly Haven CC0'
    sun=D.objects['Sun'];sun.data.energy=3.55;sun.data.angle=.31;sun.data.color=(1,.801,.552)
    D.objects['Canopy gap'].data.energy=125
    graph(D.materials['water'])
    m=D.materials['water'];g=m.node_tree
    # Glossy rays see local occluders and the sky. No camera-only emissive probe.
    bs=g.nodes.get('Principled BSDF');bs.inputs['Specular IOR Level'].default_value=.7
    g.nodes.get('Normal Map').inputs['Strength'].default_value=.36
    tex=connect(g,'TexCoord',-2710,203);vector=connect(g,'Mapping',-2450,214);g.links.new(tex.outputs['UV'],vector.inputs[0])
    for f,x,y in [(1,0,0),(241,.147,.05)]:
        vector.inputs['Location'].default_value=(x,y,0);vector.inputs['Location'].keyframe_insert('default_value',frame=f)
    scale=next(n for n in g.nodes if n.type=='VECT_MATH' and n.operation=='SCALE');g.links.new(vector.outputs[0],scale.inputs[0])
    s.cycles.glossy_bounces=2;s.cycles.max_bounces=4
    s.cycles.sample_clamp_indirect=2.75;s.cycles.sample_clamp_direct=3.7
    s.view_settings.exposure=.12
def upgrade(s,folder):
    sky_image=install(folder)
    ground();lighting(s,sky_image)
    for k,tint,power in [
      ('bark',(.79,.84,.83),.9),('pack',(.55,.41,.253),.64),('mud',(.71,.698,.64),.8),
      ('moss',(.34,.485,.32),.925),('river stones',(.65,.705,.64),.88),
      ('oilskin',(.89,.84,.81),.81),('needles',(.94,1.14,1.04),.64),('crowns',(.86,.95,.77),.6)]:
        paint(k,tint,power)
    s['trail_revision']='10.5'
    b.data.orphans_purge(do_recursive=True)
def reflection(s):
    # A restricted wet-film lobe traces the actual scene even when glossy rays miss the sun.
    g=D.materials['water'].node_tree;bs=g.nodes.get('Principled BSDF');link=g.links.new
    glossy=connect(g,'BsdfAnisotropic',185,-720)
    glossy.inputs['Color'].default_value=(.81,.91,.96,1)
    glossy.inputs['Roughness'].default_value=.032
    link(g.nodes.get('Normal Map').outputs[0],glossy.inputs['Normal'])
    fres=connect(g,'Fresnel',132,-451);fres.inputs[0].default_value=1.333
    mul=connect(g,'Math',420,-440);mul.operation='MULTIPLY_ADD';mul.inputs[1].default_value=.62;mul.inputs[2].default_value=.265
    link(fres.outputs[0],mul.inputs[0])
    mix=connect(g,'MixShader',701,-128);link(mul.outputs[0],mix.inputs[0]);link(bs.outputs[0],mix.inputs[1]);link(glossy.outputs[0],mix.inputs[2])
    link(mix.outputs[0],next(n for n in g.nodes if n.type=='GROUP').inputs[0])
    s.cycles.sample_clamp_direct=2.3;s.cycles.sample_clamp_indirect=1.38
    s.cycles.blur_glossy=.24
    s.cycles.adaptive_threshold=.044;s.cycles.adaptive_min_samples=9
    s.cycles.samples=82
    # Match the mask in the distance. Keep all distant silhouettes visible in fog.
    for o in s.objects:
        if o.name.startswith('Fir ') and 'LOD 1' in o.name and o.type=='MESH':
            o.visible_glossy=True
def finish(s):
    # Recreate old weakly-linked images from packed bytes. The external source library is unnecessary.
    for im in list(D.images):
        if not im.library_weak_reference:continue
        if not im.packed_file:raise ValueError(im.name)
        name=im.name;copy=im.copy()
        if not copy.packed_file:raise ValueError(name)
        im.user_remap(copy);D.images.remove(im);copy.name=name
    for im in D.images:
        if im.packed_file and im.filepath:
            im.filepath_raw='//surfaces/'+Path(im.filepath).name
    # Reject isolated high-energy outliers before the original, restrained bilateral pass.
    t=s.node_tree
    raw=next(n for n in t.nodes if n.type=='R_LAYERS')
    links=[a.to_socket for a in raw.outputs[0].links]
    den=t.nodes.new('CompositorNodeDespeckle');den.location=(128,-114)
    den.threshold=.085;den.threshold_neighbor=.59
    t.links.new(raw.outputs[0],den.inputs['Image'])
    for a in links:t.links.new(den.outputs[0],a)
    s.render.resolution_x=1600;s.render.resolution_y=1000
    s.cycles.samples=68;s.cycles.adaptive_threshold=.044
    s.frame_set(1)
def horizon(s):
    """Match camera rays that pass between distant tree bases to the same bank of mist."""
    t=s.world.node_tree
    def add(k,x,y):return connect(t,k,x,y)
    def wire(value,socket):
        if isinstance(value,b.types.NodeSocket):t.links.new(value,socket)
        else:socket.default_value=value
    def op(name,a,b,x,y):
        node=add('Math',x,y);node.operation=name;wire(a,node.inputs[0]);wire(b,node.inputs[1]);return node.outputs[0]
    v=next(a for a in t.nodes if a.type=='TEX_COORD').outputs['Generated']
    sep=add('SeparateXYZ',-880,1060);wire(v,sep.inputs[0])
    ab=op('ABSOLUTE',sep.outputs[2],0,-710,870)
    weight=add('MapRange',-530,845);wire(ab,weight.inputs[0])
    for i,k in enumerate([.033,.22,1.,0.],1):wire(k,weight.inputs[i])
    dot=add('VectorMath',-883,615);dot.operation='DOT_PRODUCT'
    wire(v,dot.inputs[0]);wire((-.32,.944,.074),dot.inputs[1])
    val=op('POWER',op('MAXIMUM',dot.outputs['Value'],0,-634,566),24,-415,543)
    color=add('MixRGB',-190,669);wire(val,color.inputs[0])
    wire((.265,.385,.46,1),color.inputs[1]);wire((1.28,1.08,.82,1),color.inputs[2])
    bg=add('Background',65,706);wire(color.outputs[0],bg.inputs[0])
    lp=next(n for n in t.nodes if n.type=='LIGHT_PATH')
    amount=op('MULTIPLY',lp.outputs[0],weight.outputs[0],178,900)
    target=next(n for n in t.nodes if n.type=='OUTPUT_WORLD')
    mix=add('MixShader',486,490);wire(amount,mix.inputs[0])
    wire(target.inputs[0].links[0].from_socket,mix.inputs[1]);wire(bg.outputs[0],mix.inputs[2])
    wire(mix.outputs[0],target.inputs[0]);target.location=(740,500)
    t=D.materials['Rain'].node_tree
    out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL')
    cam=add('CameraData',-121,564)
    weight=add('MapRange',108,540);wire(cam.outputs['View Distance'],weight.inputs[0])
    for i,k in enumerate([.55,1.85,.055,1.],1):wire(k,weight.inputs[i])
    mix=add('MixShader',418,333);wire(weight.outputs[0],mix.inputs[0])
    wire(add('BsdfTransparent',147,834).outputs[0],mix.inputs[1]);wire(out.inputs[0].links[0].from_socket,mix.inputs[2])
    wire(mix.outputs[0],out.inputs[0]);out.location=(710,320)
