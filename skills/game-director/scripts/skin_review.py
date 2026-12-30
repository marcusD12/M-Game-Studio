"""Summarize one skin_probe export. Geometry review remains independent of art approval."""
import math
def check(d):
    def require(ok,label):
        if not ok:raise ValueError(label)
    def integer(v):return type(v)==int
    require(type(d)==dict and integer(d.get('schema')) and d['schema']==1,'skin schema')
    require(type(d['mesh'])==str and d['mesh'].strip(),'mesh name')
    for k in ('vertices','edges','max_influences','unweighted','invalid_sums','first','last'):
        require(integer(d[k]),k)
    require(d['vertices']>1 and d['edges']>0 and 0<=d['unweighted']<=d['invalid_sums']<=d['vertices'],'invalid totals')
    require(d['max_influences']>=0 and ((d['max_influences']==0)==(d['unweighted']==d['vertices'])),'inconsistent influences')
    samples=d['samples']
    require(type(samples)==list and len(samples)==d['last']-d['first']+1 and len(samples)>1,'incomplete frame range')
    for i,r in enumerate(samples,d['first']):
        require(integer(r['frame']) and r['frame']==i,'missing or reordered frame')
        require(integer(r['edge']) and 0<=r['edge']<d['edges'],'bad edge')
        for k in ('extension_mm','compression_mm'):
            require(type(r[k]) in (float,int) and math.isfinite(r[k]) and r[k]>=0,k)
        require(integer(r['over20']) and 0<=r['over20']<=d['edges'] and (r['extension_mm']>20)==(r['over20']>0),'bad extension count')
    peak=max(samples,key=lambda r:r['extension_mm'])
    result={k:d[k] for k in ('mesh','vertices','edges','first','last','max_influences','unweighted','invalid_sums')}
    result.update(frames=len(samples),peak_frame=peak['frame'],peak_edge=peak['edge'],peak_extension_mm=peak['extension_mm'],peak_compression_mm=max(r['compression_mm'] for r in samples),over20_events=sum(r['over20'] for r in samples),scope='Absolute edge length change on the evaluated mesh. Inspect pose, materials and contacts separately.')
    notes=[]
    if result['over20_events']:notes.append('Review large edge extensions at shot scale')
    if d['max_influences']>4:notes.append('Check influence count against runtime support')
    result['art_review']=notes
    return ('fail' if d['invalid_sums'] else 'measured'),result
