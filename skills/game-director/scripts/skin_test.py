from skin_review import check
from copy import deepcopy
from director import summarize
data=dict(schema=1,mesh='Sleeve',edges=10,vertices=8,max_influences=4,unweighted=0,invalid_sums=0,first=2,last=3,samples=[dict(frame=f,edge=f,extension_mm=f+1,compression_mm=0,over20=0) for f in (2,3)])
assert summarize('character_skin',data,None)[1]['peak_frame']==3
assert check(dict(data,unweighted=1,invalid_sums=1))[0]=='fail'
assert check(dict(data,max_influences=5))[1]['art_review']
r=deepcopy(data);r['samples'][0].update(extension_mm=25,over20=1)
assert check(r)[1]['over20_events']==1
n=4
for k,v in [('frame',3),('edge',10),('edge',-1),('extension_mm',float('nan')),('compression_mm',-1),('extension_mm',True),('over20',1),('over20',-1),('compression_mm',float('inf'))]:
    r=deepcopy(data);r['samples'][0][k]=v
    try:check(r)
    except ValueError:n+=1
    else:raise AssertionError(k)
for k,v in [('schema',True),('mesh',' '),('last',4),('first',3),('vertices',0),('max_influences',0),('invalid_sums',9),('unweighted',1),('edges',-1)]:
    try:check(dict(data,**{k:v}))
    except ValueError:n+=1
    else:raise AssertionError(k)
print(n,'character checks passed')
