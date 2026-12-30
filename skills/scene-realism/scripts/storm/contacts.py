"""Measure sole anchor clearance over actual trail triangles. Requires numpy and the local export."""
import math,sys,struct,json
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
frames=json.loads((root/'frames.json').read_text())
with open(root/'walk.bin','rb') as binary:
    def number(limit=10000000):
        value=struct.unpack('<i',binary.read(4))[0]
        if not 0<=value<=limit:raise ValueError('invalid count')
        return value
    def get(n,dtype='<f4'):
        if n>100000000:raise ValueError('oversized mesh')
        return np.fromfile(binary,dtype=dtype,count=n)
    if number()!=18:raise ValueError('expected forest channels')
    for _ in range(18):
        binary.seek(20,1)
        for c in range(3):binary.seek(number(1024)**2*3,1)
    binary.seek(number(4096)*number(4096)*12,1)
    trail=None
    for i in range(number(4096)):
        nv,nf=number(),number()
        v=get(nv*8).reshape(-1,8)
        f=get(nf*4,'<i4').reshape(-1,4)
        if (f[:,3]==5).any():
            trail=v[f[f[:,3]==5,:3],:3].astype(float)
            trail_id=i
    static=number();moving=number()
    for _ in range(static):
        idx=number();layer=number()
        matrix=get(16).reshape(4,4)
        if idx==trail_id:trail=trail@matrix[:3,:3].T+matrix[:3,3]
assert trail is not None
lo,hi=trail.min(axis=1),trail.max(axis=1)
def surface(x,y):
    mask=(lo[:,0]<=x)&(hi[:,0]>=x)&(lo[:,1]<=y)&(hi[:,1]>=y)
    for tri in trail[mask]:
        weights=np.linalg.solve(np.vstack((tri[:,:2].T,np.ones(3))),[x,y,1])
        if weights.min()>=-1.e-6:return float(weights@tri[:,2])
    raise ValueError('contact off trail')
gap=[];drift=[];anchors={}
for record in frames:
    for side,foot in record['feet'].items():
        if not foot['down']:anchors.pop(side,None);continue
        point=foot['point'];gap.append(point[2]-surface(*point[:2]))
        drift.append(math.dist(anchors.setdefault(side,point),point))
report=dict(planted_samples=len(gap),max_anchor_drift_mm=max(drift)*1000,
            gap_mm=[min(gap)*1000,max(gap)*1000],median_abs_mm=float(np.median(np.abs(gap))*1000),
            scope='Single sole anchor on source trail triangles, sampled at 30 Hz. Positive gap means above surface.')
print(json.dumps(report,indent=2))
