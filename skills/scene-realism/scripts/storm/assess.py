"""Reopen the shot. Measure actual bone endpoints, deformed sleeve and leg rings, tread contact and tree motion."""
from pathlib import Path
import math,sys,json
import bpy as b
from mathutils import Vector as V
sys.path.insert(0,str(Path(__file__).parent))
from fitting import report,trail_height,D
def measure(s):
    h=trail_height();rig=D.objects.get('Walking rig')
    result=report(s,h)
    if rig is None:
        result['model']='10.4 rigid parts tested at the 10.5 pivot coordinates'
        return result
    drift=[];knee=[];skin=[];crown=[];root=[];mesh=D.objects['Fir 0 LOD 0']
    if mesh.instance_collection:mesh=mesh.instance_collection.objects[0]
    boneangles=[];relief=[];sam=[]
    for f in range(1,241):
        s.frame_set(f)
        deps=b.context.evaluated_depsgraph_get()
        for side in (-1,1):
            for name in ['Thigh ','Sleeve ']:
                pref=name+str(side)
                a,c=(rig.pose.bones[pref+str(i)] for i in [0,1])
                drift.append((a.tail-c.head).length*1000)
                if name.startswith('Thigh'):
                    foot=D.objects['Boot '+str(side)].location
                    drift.append((foot-c.tail).length*1000)
                    knee.append((c.head.y-(a.head.y+foot.y)/2)*1000)
                    if (f-1+(15 if side<0 else 0))%30 in (8,9,10):boneangles.append(math.degrees(a.vector.angle(c.vector)))
                ob=D.objects[pref];me=ob.evaluated_get(deps).data
                # Check center of the cloth ring nearest the hinge, including actual deformed vertices.
                ring=round(59*(.304+.047)/.612) if name.startswith('Sleeve') else round(59*(.436+.041)/.849)
                mid=sum((me.vertices[ring*32+i].co for i in range(32)),V())/32
                skin.append((mid-c.head).length*1000)
        if f%6==1:
            ev=mesh.evaluated_get(deps).data
            crown.append(ev.vertices[35*24].co.copy())
            root.append(ev.vertices[0].co.copy())
            sam.append([f,*crown[-1]])
    result.update(max_joint_separation_mm=max(drift),min_forward_knee_mm=min(knee),midstance_flexion_deg=[min(boneangles),max(boneangles)],
                  max_skin_ring_offset_mm=max(skin),root_excursion_mm=max((a-root[0]).length for a in root)*1000,
                  upper_tree_excursion_mm=max((a-crown[0]).length for a in crown)*1000,wind_samples=len(sam),
                  packed_images=sum(bool(im.packed_file) for im in D.images),missing=[str(p) for p in b.utils.blend_paths(absolute=True,packed=False) if p and not Path(p).exists()],
                  mesh_objects=sum(o.type=='MESH' for o in s.objects),animated_trees=sum(o.name.startswith('Fir ') and o.instance_collection is not None for o in s.objects))
    s.frame_set(1)
    return result
if __name__=='__main__':
    out=Path(sys.argv[sys.argv.index('--')+1]);res=measure(b.context.scene)
    out.write_text(json.dumps(res,indent=2));print(res)
