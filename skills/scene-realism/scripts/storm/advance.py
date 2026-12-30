"""Write a new 10.5 scene. Blender 4.3.2 input is a copy of the specific 10.4 forest."""
import bpy as b, sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from fitting import track
from boughs import forest,share_wind
from scan_set import upgrade,reflection,finish,horizon
from assess import measure

def build(source_data,out):
    d=b.data;s=b.context.scene
    if s.get('trail_revision') or not all(k in d.objects for k in ['Trail','Ruts','01 | Ochre shell','Thigh -1','Boot 1','Calf 1','Fir 5 LOD 0','Rain cell']) or s.frame_end!=240 or s.render.fps!=30:
        raise ValueError('Load the original Forest-104.blend. Keep any unrelated asset or custom rig separate.')
    if out.exists():raise FileExistsError('Use a new folder for the shot')
    out.mkdir(parents=True)
    s.frame_set(1);track(s);forest(s);s.frame_set(1);share_wind(s)
    upgrade(s,source_data);reflection(s);finish(s);horizon(s)
    result=measure(s);(out/'contacts.json').write_text(json.dumps(result,indent=2))
    if result['missing'] or result['min_forward_knee_mm']<=0 or result['max_joint_separation_mm']>1 or result['max_skin_ring_offset_mm']>15:
        raise RuntimeError('Review connection and contact report before rendering.')
    b.ops.wm.save_as_mainfile(filepath=str(out/'Forest-105.blend'),compress=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    if len(args)!=2:raise ValueError('Provide the map directory and a new export directory')
    build(*[Path(a).resolve() for a in args])
