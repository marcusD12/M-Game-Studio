"""Measured forest replay checks. Metadata cannot establish visual quality."""
from math import dist,isfinite
STAGES=['plain','forest','textures','sky','rain','fog','grade']
def require(ok,msg):
    if not ok:raise ValueError(msg)
def vector(v,n):
    require(isinstance(v,list) and len(v)==n and all(type(x) in (float,int) and isfinite(x) for x in v),'invalid vector')
    return v
def check(d):
    count=d['count'];first=d['first'];fps=d['fps']
    require(type(count)==int and type(first)==int and count>1,'frame range required')
    require(type(fps)==int and fps>0 and fps*7%10==0,'use an exact 0.7 second interval rate')
    runs=d['runs'];require(set(runs)==set(STAGES),'seven named runs required')
    for stage in STAGES:
        require(isinstance(runs[stage],list) and len(runs[stage])==count,stage+' incomplete frame count')
    wipes=d['wipes'];end=first
    require(len(wipes)==6,'six wipe ranges required')
    for a,b in wipes:
        require(type(a)==type(b)==int and end<=a<b<first+count and b-a==fps*7//10,'wipe range or duration')
        end=b
    max_slip=0;plants={};contacts=0;errors=[];wet=0;seen=set()
    limit=d['slip_limit_m']
    require(type(limit) in (float,int) and isfinite(limit) and limit>=0,'slip tolerance')
    for j in range(count):
        ref=runs['plain'][j];f=first+j
        for i,k in enumerate(STAGES):
            r=runs[k][j];at=f'{k} frame {f}'
            require(type(r['frame'])==int and r['frame']==f,at+' out of order')
            require(r['layers']==STAGES[1:i+1],at+' incorrect layers')
            vector(r['camera'],16);vector(r['root'],3)
            require(type(r['vfov']) in (int,float) and 0<r['vfov']<180,at+' lens')
            require(isinstance(r['pose'],str) and r['pose'].strip(),at+' missing pose signature')
            for key in ('camera','root','pose','vfov','feet'):
                if r[key]!=ref[key]:errors.append(at+' changed '+key)
            require(type(r['splashes'])==list and all(x in ('L','R') for x in r['splashes']),at+' invalid splash list')
        feet=ref['feet'];require(set(feet)=={'L','R'},'two feet required')
        splash=[]
        for side,foot in feet.items():
            pos=vector(foot['point'],3)
            require(type(foot['down'])==type(foot['wet'])==bool,'contact flags')
            if not foot['down']:plants.pop(side,None)
            elif side not in plants:
                plants[side]=pos
                if j:
                    contacts+=1;seen.add(side)
                    if foot['wet']:splash.append(side);wet+=1
            else:
                drift=dist(pos,plants[side]);max_slip=max(max_slip,drift)
                if drift>limit:errors.append(f'{side} slip frame {f}')
        for i,k in enumerate(STAGES):
            if sorted(runs[k][j]['splashes'])!=(sorted(splash) if i>=4 else []):
                errors.append(f'{k} splash frame {f}')
    require(len(seen)==2 and wet,'record both landings and at least one wet contact')
    return dict(frames=count,records=count*7,contacts=contacts,wet_landings=wet,max_slip_m=max_slip,
                violations=len(errors),examples=errors[:12],scope='Recorded transforms, layers, wipe timings and foot events only. Inspect rendered pixels separately.')

def pixels(d,path):
    """Check lossless opaque SDR frames outside the line's glow band."""
    from PIL import Image,ImageChops
    rows=d['pixels'];band=d['band_px'];size=None;bad=[];total=0
    require(type(band)==int and band>=0,'invalid glow band')
    require(len(rows)==6,'six pixel comparisons required')
    for idx,((a,b),group) in enumerate(zip(d['wipes'],rows)):
        require(len(group)==b-a+1,'missing wipe images')
        for frame,row in enumerate(group,a):
            require(row['frame']==frame,'unordered wipe images')
            files=[path(row[k]) for k in ('before','after','output')]
            require(len(set(files))==3,'duplicate wipe file')
            with Image.open(files[0]) as old,Image.open(files[1]) as new,Image.open(files[2]) as output:
                size=size or output.size
                w,h=size
                require(all(im.mode=='RGB' and im.size==size for im in (old,new,output)),'matched RGB frames required')
                require(band*10<w,'glow band too wide')
                cut=round(w*(frame-a)/(b-a))
                for start,stop,src in [(0,cut-band,new),(cut+band,w,old)]:
                    if stop<=start:continue
                    box=(start,0,stop,h)
                    if ImageChops.difference(src.crop(box),output.crop(box)).getbbox():
                        bad.append([idx+1,frame,start,stop])
                total+=1
    return dict(pixel_frames=total,pixel_errors=len(bad),pixel_examples=bad[:8])
