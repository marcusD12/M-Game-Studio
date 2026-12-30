"""Read-only Blender 4.3 sampler for fixed-topology armature deformations."""
import bpy,sys,json,argparse
from pathlib import Path
import numpy as np
def array(items,key,n,typ='f'):
    a=np.empty(n*len(items),typ);items.foreach_get(key,a)
    return a.reshape(-1,n)
def inspect(scene,obj,first,last):
    if obj.type!='MESH' or obj.hide_render or not scene.frame_start<=first<last<=scene.frame_end:
        raise ValueError('Require a rendered mesh and consecutive animation range inside the scene')
    mods=[m for m in obj.modifiers if m.show_render or m.show_viewport]
    if len(mods)!=1 or mods[0].type!='ARMATURE' or not mods[0].object or not(mods[0].show_render and mods[0].show_viewport and mods[0].use_vertex_groups):
        raise ValueError('Use a fixed topology mesh with one active armature modifier and vertex groups')
    rig=mods[0].object
    bones={b.name for b in rig.data.bones if b.use_deform}
    groups={g.index for g in obj.vertex_groups if g.name in bones}
    me=obj.data
    counts=[];bad=0
    for v in me.vertices:
        w=[e.weight for e in v.groups if e.group in groups and e.weight>0]
        counts.append(len(w))
        if not np.isfinite(sum(w)) or abs(sum(w)-1)>.001:bad+=1
    base=array(me.vertices,'co',3)
    edges=array(me.edges,'vertices',2,'i')
    if not len(edges):raise ValueError('Missing edges')
    units=1000.*scene.unit_settings.scale_length
    def lengths(p):
        q=p[edges[:,0]]-p[edges[:,1]]
        return np.sqrt(np.einsum('ij,ij->i',q,q))*units
    old=scene.frame_current;sub=scene.frame_subframe
    rows=[]
    try:
        for i in range(first,last+1):
            scene.frame_set(i)
            ev=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
            m=ev.data
            if len(m.vertices)!=len(base) or not np.array_equal(array(m.edges,'vertices',2,'i'),edges):
                raise ValueError('Topology or index order changed')
            p=array(m.vertices,'co',3)
            scale=np.asarray(ev.matrix_world.to_3x3(),dtype='f')
            if not np.isfinite(p).all() or abs(np.linalg.det(scale))<1e-10:raise ValueError('Invalid transform or positions')
            delta=lengths(p@scale.T)-lengths(base@scale.T)
            peak=int(delta.argmax())
            rows.append(dict(frame=i,edge=peak,extension_mm=max(0.,float(delta[peak])),compression_mm=max(0.,float(-delta.min())),over20=int(np.sum(delta>20))))
    finally:scene.frame_set(old,subframe=sub)
    return dict(schema=1,mesh=obj.name,vertices=len(base),edges=len(edges),max_influences=max(counts),unweighted=counts.count(0),invalid_sums=bad,first=first,last=last,samples=rows)
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('mesh');a.add_argument('first',type=int);a.add_argument('last',type=int);a.add_argument('output',type=Path)
    p=a.parse_args(sys.argv[sys.argv.index('--')+1:])
    if p.output.exists():raise FileExistsError(p.output)
    data=inspect(bpy.context.scene,bpy.data.objects[p.mesh],p.first,p.last)
    with p.output.open('x') as out:json.dump(data,out,allow_nan=False,indent=2)
