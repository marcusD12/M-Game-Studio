"""Pack a generated export as local, compressed geometry and texture buffers for WebGL2."""
import numpy as np,sys,json,base64,gzip,io,shutil,struct,hashlib
from pathlib import Path
src,dest=map(Path,sys.argv[1:]);dest.mkdir(exist_ok=True,parents=True)
here=Path(__file__).parent
inp=src.open('rb')
def read(t,n):
    if not 0<=n<=16000000:raise ValueError(n)
    a=np.fromfile(inp,t,n)
    if len(a)!=n:raise EOFError()
    return a
def n():return int(read('<i4',1)[0])
out=io.BytesIO()
def write(a,kind='<f4'):
    out.write(np.asarray(a,kind).tobytes())
def segment(a,kind):
    idx=out.tell()
    write(a,kind)
    while out.tell()%4:out.write(b'\0')
    return idx
assert n()==105 and n()==18
mats=[];colors=[];details=[]
for i in range(17):
    mat=read('f',4);mats.append(mat.tolist())
    maps=[]
    for j in range(3):
        size=n();step=size//512
        x=read('u1',size*size*3).reshape(size,size,3)
        if step>1:x=x.reshape(512,step,512,step,3).mean(axis=(1,3)).astype('u1')
        if step<1:x=x.repeat(512//size,axis=0).repeat(512//size,axis=1)
        maps.append(x)
    colors.append(np.concatenate([maps[0],maps[1][:,:,0:1]],axis=2))
    details.append(maps[2][:,:,:2])
color=segment(colors,'u1');normal=segment(details,'u1')
x,y=n(),n()
sky=read('f',x*y*3).reshape(y,x,3)[::2,::2]
sky=segment((np.sqrt(sky/6).clip(0,1)*255),'u1')
models=[]
for i in range(n()):
    nv,nf,k=n(),n(),n();v=read('f',8*nv).reshape(nv,8);tri=read('i',nf*4).reshape(nf,4)
    if k==2:inp.seek(nv*24,1)
    # Rest-mesh attributes stay resident. Animated limbs receive their own short position/normal stream.
    idx=tri[:,:3].ravel()
    materials=np.zeros(nv,'u1');materials[idx]=np.repeat(tri[:,3],3)
    records=np.empty(nv,[('p','<f4',3),('a','i1',4),('uv','<f2',2)])
    records['p']=v[:,:3];records['a'][:,:3]=np.rint(v[:,3:6]*127).clip(-127,127).astype('i1')
    records['a'][:,3]=materials;records['uv']=v[:,6:8]
    height=float(max(v[:,2]))
    if k==2:
        # Fit the leader direction to the exported deformation basis.
        offset=inp.tell()
        inp.seek(-nv*24,1)
        bend=read('f',3*nv).reshape(nv,3)
        peak=bend[np.argmax(v[:,2])]
        phase=float(np.arctan2(peak[1],peak[0]))
        inp.seek(offset)
    else:phase=0.
    start=segment(records.view('u1'),'u1');indices=segment(idx,'<u4' if nv>65535 else '<u2')
    models.append(dict(height=height,phase=phase,nv=nv,nf=nf,k=k,verts=start,indices=indices,inst=[],anim=[],fern=nv==1610))
fixed=n();anim=n();moving=[]
for i in range(fixed+anim):
    m=n();tag=n();mat=read('f',16)
    x,y=mat[3],mat[7]
    if i>=fixed:
        models[m]['tag']=tag;moving.append(m);continue
    if y<-7 or y>48 or abs(x)>28:continue
    if models[m]['nv']==42 and (abs(x)>10 or y>25):continue
    models[m]['inst'].append(mat[:12])
for m in models:
    m['count']=len(m['inst'])
    m['inst']=segment(m['inst'],'<f4')
    if m['k']==1:m['motion']=[]
    if m['k']==2:m['breeze']=[]
cams=[]
for f in range(240):
    cams.append(read('f',16).tolist())
    for i in moving:models[i]['anim'].append(read('f',16)[:12].tolist())
    for m in models:
        if m['k']==2:m['breeze'].extend(read('f',2).tolist())
    for m in models:
        if m['k']!=1:continue
        pos=read('f',m['nv']*6).reshape(-1,6)
        pos[:,:3]*=2048;pos[:,3:]*=32767
        if abs(pos).max()>32768:raise ValueError('skin range')
        m['motion'].append(segment(np.rint(pos),'<i2'))
if inp.read(1):raise ValueError('unexpected tail')
meta=dict(materials=mats,color=color,normal=normal,env=sky,meshes=models,view=cams)
raw=out.getvalue();meta['bytes']=len(raw)
print('payload',len(raw),flush=True)
with (dest/'shot.js').open('wb') as f:
    f.write(b'const SHOT='+json.dumps(meta,separators=(',',':'),allow_nan=False).encode()+b';\nconst DATA=[')
    for i in range(0,len(raw),2**20):
        enc=base64.b64encode(gzip.compress(raw[i:i+2**20],compresslevel=3,mtime=0))
        f.write(b'"'+enc+b'",\n')
    f.write(b'];\n')
for name in ['index.html','walk.js','README.md']:
    if (here/name).exists():shutil.copyfile(here/name,dest/name)
print('OK')
