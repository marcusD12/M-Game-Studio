"""Measure a supplied set of sole vertices in Blender against static world-Z ground."""
import argparse,sys,json,math
from pathlib import Path
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def run(s,actor,floor,spec):
    if actor.type!='MESH' or floor.type!='MESH' or actor==floor:
        raise ValueError('Need a separate mesh floor and actor')
    first,last=spec['first'],spec['last']
    if not all(type(v)==int for v in (first,last)) or not s.frame_start<=first<=last<=s.frame_end:raise ValueError('frame range')
    groups=spec['patches']
    if not isinstance(groups,dict) or not groups:raise ValueError('Sole patches required')
    for key,ids in groups.items():
        if not key or not isinstance(ids,list) or not ids or not all(type(i)==int and 0<=i<len(actor.data.vertices) for i in ids) or len(set(ids))!=len(ids):
            raise ValueError('Invalid geometry index list')
    scale=s.unit_settings.scale_length
    if scale<=0:raise ValueError('scene units')
    old,sub=s.frame_current,s.frame_subframe
    rows=[]
    try:
        for i in range(first,last+1):
            s.frame_set(i)
            dg=bpy.context.evaluated_depsgraph_get()
            m=actor.evaluated_get(dg);g=floor.evaluated_get(dg)
            if len(m.data.vertices)!=len(actor.data.vertices):raise ValueError('mesh vertex count changed')
            g.data.calc_loop_triangles()
            bvh=BVHTree.FromPolygons([g.matrix_world@v.co for v in g.data.vertices],[t.vertices[:] for t in g.data.loop_triangles],all_triangles=True)
            for label,indices in groups.items():
                samples=[]
                for idx in indices:
                    pos=m.matrix_world@m.data.vertices[idx].co
                    ground=bvh.ray_cast(pos+Vector((0,0,1/scale)),Vector((0,0,-1)),2/scale)[0]
                    if ground is None:raise ValueError(f'No ground under {label} at {i}, vertex {idx}')
                    gap=(pos.z-ground.z)*1000*scale
                    if not math.isfinite(gap):raise ValueError('Invalid gap')
                    samples.append((gap,idx))
                lo,vertex=min(samples)
                rows.append(dict(frame=i,patch=label,vertex=vertex,min_gap_mm=lo,vertices=len(samples),below=sum(x<0 for x,_ in samples)))
    finally:s.frame_set(old,subframe=sub)
    return dict(schema=1,actor=actor.name,floor=floor.name,samples=rows)
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('actor');a.add_argument('floor');a.add_argument('spec',type=Path);a.add_argument('out',type=Path)
    p=a.parse_args(sys.argv[sys.argv.index('--')+1:])
    if p.out.exists():raise FileExistsError(p.out)
    result=run(bpy.context.scene,bpy.data.objects[p.actor],bpy.data.objects[p.floor],json.loads(p.spec.read_text()))
    with p.out.open('x') as out:json.dump(result,out,allow_nan=False)
