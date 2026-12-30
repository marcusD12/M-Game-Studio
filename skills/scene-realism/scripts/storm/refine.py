"""Upgrade a v10.3 Forest-103.blend copy. Read field notes before use."""
import os,sys,math,random,bpy as b
from pathlib import Path
from mathutils import Vector as V
from math import *
sys.path.insert(0,str(Path(__file__).parent))
from surfaces import create_maps,unwrap,graph,mist,light,palette,puddle_sky
D=b.data;S=b.context.scene;R=S.render;C=S.cycles
def path(y):return 2.3*sin(y*.137)-.315*y*exp(-abs(y)/12)
def build(cache=None,manifest=None):
    if 'Fit dummy' not in D.objects or 'Valley mist' in D.node_groups:raise ValueError('Load the original Forest-103.blend')
    if cache:
        with D.libraries.load(str(cache)) as (src,dst):dst.images=src.images
    else:create_maps()
    if manifest:
        from material_set import install
        install(manifest,palette)
    for k in palette:
        if k not in D.materials:D.materials.new(k)
    mist();light(S)
    D.materials['Rain'].cycles.emission_sampling='NONE'
    for key in palette:D.materials[key].cycles.emission_sampling='NONE'
    for k in palette:graph(D.materials[k])
    puddle_sky()
    trail=D.objects['Trail'].data
    a=trail.attributes.new('trail_offset','FLOAT','POINT')
    a.data.foreach_set('value',[abs(v.co.x-path(v.co.y)) for v in trail.vertices])
    if (Path(__file__).parent/'ranger.py').exists():
        from ranger import dress
        dress(S)
    if (Path(__file__).parent/'habitat.py').exists():
        from habitat import woodland
        woodland(S)
    for m in D.meshes:
        if m.users:unwrap(m)
    S['require_pbr_maps']=True;R.fps=30;S.frame_start=1;S.frame_end=240;S.frame_set(1)
    C.use_adaptive_sampling=True;C.adaptive_threshold=.055;C.adaptive_min_samples=6;C.samples=80
    C.max_bounces=3;C.diffuse_bounces=1;C.glossy_bounces=1;C.sample_clamp_direct=2.3;C.sample_clamp_indirect=1.2
    R.resolution_x=1440;R.resolution_y=900;R.resolution_percentage=100
    S.use_nodes=True
    t=S.node_tree;t.nodes.clear()
    render=t.nodes.new('CompositorNodeRLayers')
    den=t.nodes.new('CompositorNodeBilateralblur');den.location=(320,30)
    den.sigma_color=.115;den.sigma_space=2.2;den.iterations=1
    for socket in den.inputs:t.links.new(render.outputs[0],socket)
    mix=t.nodes.new('CompositorNodeMixRGB');mix.location=(560,32);mix.inputs[0].default_value=.72
    t.links.new(render.outputs[0],mix.inputs[1]);t.links.new(den.outputs[0],mix.inputs[2])
    out=t.nodes.new('CompositorNodeComposite');out.location=(790,60);t.links.new(mix.outputs[0],out.inputs[0])
    S.view_settings.exposure=.21;R.use_persistent_data=True
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    out=Path(args[0]).resolve();out.mkdir(parents=True,exist_ok=False)
    build(Path(args[1]).resolve() if len(args)>1 and args[1]!='-' else None,Path(args[2]).resolve() if len(args)>2 else None)
    if 'TEST' in os.environ:
        C.samples=20;R.resolution_percentage=50
    else:b.ops.wm.save_as_mainfile(filepath=str(out/'Forest-104.blend'),compress=True)
    R.filepath=str(out/'view.png');b.ops.render.render(write_still=True)
