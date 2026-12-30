"""Optional NumPy kernel for local skin editing. Inputs and locked rows remain untouched."""
import numpy as np

def smooth_skin(weights,edges,editable,*,iterations=4,step=.5,limit=4):
    """Average neighbors over mesh edges, then retain top influences on edited vertices."""
    w=np.array(weights,dtype=float,copy=True)
    ed=np.asarray(edges)
    use=np.asarray(editable)
    if w.ndim!=2 or min(w.shape)<1 or not np.isfinite(w).all() or w.min()<0 or not np.allclose(w.sum(1),1,atol=1.e-5):
        raise ValueError('Provide finite normalized rows')
    if use.shape!=(len(w),) or use.dtype!=bool:raise ValueError('Need one Boolean per vertex')
    if ed.ndim!=2 or ed.shape[1]!=2 or not ed.size or ed.dtype.kind not in 'iu' or ed.min()<0 or ed.max()>=len(w):
        raise ValueError('Invalid edge indices')
    if type(limit)!=int or limit<1 or type(iterations)!=int or iterations<1 or type(step) not in (int,float) or not 0<step<=1:
        raise ValueError('Invalid limits')
    e=np.unique(np.sort(ed.astype(np.int64),axis=1),axis=0)
    if (e[:,0]==e[:,1]).any():raise ValueError('Self edge')
    src,dst=np.vstack((e,e[:,::-1])).T
    degree=np.bincount(src,minlength=len(w))
    if (degree[use]==0).any():raise ValueError('Isolated editable vertex')
    pick=use[src];src=src[pick];dst=dst[pick]
    for _ in range(iterations):
        temp=np.zeros_like(w)
        for k in range(w.shape[1]):
            temp[:,k]=np.bincount(src,weights=w[dst,k],minlength=len(w))
        w[use]=(1-step)*w[use]+step*temp[use]/degree[use,None]
    patch=w[use]
    if limit<w.shape[1]:
        np.put_along_axis(patch,np.argsort(-patch,axis=1,kind='stable')[:,limit:],0,axis=1)
    w[use]=patch/patch.sum(1,keepdims=True)
    return w
