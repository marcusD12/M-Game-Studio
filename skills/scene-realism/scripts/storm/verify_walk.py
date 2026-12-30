"""Audit synchronized pass outputs and exercise the director on this real shot."""
import os,sys,json,math,hashlib
from pathlib import Path
from statistics import median
from PIL import Image,ImageChops,ImageStat
scripts=Path(sys.argv[1]).resolve();sys.path.insert(0,str(scripts))
from director import summarize
from forest import STAGES
base=Path(sys.argv[2]).resolve()
frames=json.loads((base/'frames.json').read_text())
d=dict(count=240,fps=30,first=1,slip_limit_m=.005,wipes=[[i,i+21] for i in range(14,190,33)],runs={},pixels=[],band_px=12)
assert len(frames)==240
for i,k in enumerate(STAGES):
    run=[]
    for frame in frames:
        f=frame['frame']
        src=base/f'{f}_{i}.ppm'
        if src.stat().st_size!=1728015:raise ValueError(src)
        row=dict(frame,layers=STAGES[1:i+1])
        if i<4:row['splashes']=[]
        run.append(row)
    d['runs'][k]=run
for i,(a,z) in enumerate(d['wipes']):
    rows=[]
    for f in range(a,z+1):
        old=f'{f}_{i}.ppm';new=f'{f}_{i+1}.ppm';out=f'wipe-{f}.ppm'
        rows.append(dict(frame=f,before=old,after=new,output=out))
        if f in (a,z):
            if (base/out).read_bytes()!=(base/(old if f==a else new)).read_bytes():raise ValueError('wipe endpoint')
    d['pixels'].append(rows)
status,metrics=summarize('forest_replay',d,base.joinpath)
metrics['source']='One shared evaluated Blender transform buffer. Layer order derived from renderer schedule. No independent tracking of rendered poses.'
metrics['total_seconds']=8
metrics['status']=status
for i in [1,6]:
    paths=[str(base/f'{f}_{i}.ppm') for f in range(1,241)]
    _,record=summarize('sequence',dict(frames=paths),Path)
    metrics[STAGES[i]]=record
print(json.dumps(metrics,indent=2))
if status!='measured':raise ValueError('unresolved wipe or motion failures')
