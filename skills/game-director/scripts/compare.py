"""Paired SDR captures. Difference locates change and does not rank beauty."""
from PIL import Image,ImageChops,ImageStat
import math
def compare(d,path):
    pairs=d['pairs']
    if not isinstance(pairs,list) or not pairs:raise ValueError('missing pairs')
    rows=[];ids=set();timed=[];used=set()
    for p in pairs:
        k=p['frame']
        if type(k)!=int or k in ids:raise ValueError('unique integer frame IDs required')
        ids.add(k)
        old_path,new_path=path(p['before']),path(p['after'])
        if old_path==new_path:raise ValueError('same file')
        if 'count' in d and (old_path in used or new_path in used):
            raise ValueError('reused capture in declared frame range')
        used.update((old_path,new_path))
        with Image.open(old_path) as a,Image.open(new_path) as b:
            if a.size!=b.size or any(x.mode not in ['RGB','RGBA'] for x in (a,b)):raise ValueError('match SDR RGB output size')
            x,y,r,t=d.get('region',[0,0,*a.size])
            if not all(type(j)==int for j in (x,y,r,t)) or not 0<=x<r<=a.width or not 0<=y<t<=a.height:raise ValueError('bad region')
            a,b=[im.convert('RGB').crop((x,y,r,t)) for im in (a,b)]
            dif=ImageChops.difference(a,b)
            row=dict(frame=k,mae=sum(ImageStat.Stat(dif).mean)/3,brightness_change=ImageStat.Stat(b.convert('L')).mean[0]-ImageStat.Stat(a.convert('L')).mean[0])
            if 'gpu_ms' in p:
                old,new=p['gpu_ms']
                if any(type(j) not in [int,float] or not math.isfinite(j) or j<=0 for j in (old,new)):raise ValueError('bad GPU ms')
                row['gpu_delta_ms']=new-old;timed.append(new-old)
            rows.append(row)
    if timed and len(timed)!=len(rows):raise ValueError('partial timing data')
    if 'first' in d or 'count' in d:
        first=d['first'];count=d['count']
        if type(first)!=int or type(count)!=int or count!=len(rows) or any(row['frame']!=first+j for j,row in enumerate(rows)):
            raise ValueError('incomplete or unordered pair range')
    peak=max(rows,key=lambda a:a['mae'])
    v=dict(peak_mae=peak['mae'],peak_frame=peak['frame'],pairs=rows,scope='SDR pixel changes only. Check alignment, alpha, artistic intent and timing separately.')
    v['coverage']='declared range' if 'count' in d else 'selected samples only'
    if timed:v['max_gpu_delta_ms']=max(timed)
    return v
