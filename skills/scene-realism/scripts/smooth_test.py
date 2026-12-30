import numpy as np
from smooth_skin import smooth_skin
w=np.eye(5);e=np.array([[0,1],[1,2],[3,4]]);m=np.array([0,1,1,0,0],bool)
x=smooth_skin(w,e,m,limit=2)
assert (x[~m]==w[~m]).all() and (x[:3,3:]==0).all() and np.allclose(x.sum(1),1)
assert (np.count_nonzero(x,axis=1)<=2).all() and (w==np.eye(5)).all()
assert np.allclose(x,smooth_skin(w,np.vstack([e,e[:,::-1]]),m,limit=2))
for a,b,c in [(w*0,e,m),(w,e.astype(float),m),(w,e,m.astype(int)),(w,[[1,1]],m),(w,[[-1,0]],m),(w,[[1,2]],~m)]:
    try:smooth_skin(a,b,c)
    except ValueError:continue
    raise AssertionError('unsafe edit')
print('Skin edit controls passed')
