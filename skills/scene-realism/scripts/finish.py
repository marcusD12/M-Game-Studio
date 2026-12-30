"""Spatial cleanup for rendered 3D captures only. No generated frames."""
import numpy as np
from scipy.ndimage import gaussian_filter,median_filter
from PIL import Image
import sys
from pathlib import Path
def clean(p,out):
 x=np.array(Image.open(p).convert('RGB'),dtype=np.float32)/255
 def blur(a,s):return gaussian_filter(a,(s,s,0))
 x=np.pad(x,((4,4),(4,4),(0,0)),mode="reflect")
 # reject isolated high-energy paths, retain bright strips
 med=median_filter(x,size=(3,3,1))
 smooth=blur(x,.85)
 t=np.clip((np.max(abs(x-med),axis=2,keepdims=True)-.16)*3,0,.9)
 base=x*(1-t)+med*t
 guide=blur(base,.74)
 guide=np.ascontiguousarray(guide.transpose(2,0,1))
 data=np.ascontiguousarray(base.transpose(2,0,1))
 h,w0=data.shape[1:]
 pg=np.pad(guide,((0,0),(2,2),(2,2)),mode='wrap')
 pb=np.pad(data,((0,0),(2,2),(2,2)),mode='wrap')
 accum=0;ws=0
 for i in range(-2,3):
  for j in range(-2,3):
   sl=(slice(None),slice(2-i,2-i+h),slice(2-j,2-j+w0))
   q=pg[sl]
   w=np.exp(-np.sum((guide-q)**2,axis=0,keepdims=True)/.032-(i*i+j*j)*.16)
   accum+=w*pb[sl];ws+=w
 color=(accum/ws).transpose(1,2,0)
 color+=.26*(color-blur(color,1.3))
 color+=.13*blur(np.maximum(smooth-.56,0),5)
 color=np.maximum(color,0)**.85
 color=.9*color+.1*np.mean(color,axis=2,keepdims=True)
 Image.fromarray(np.uint8(np.clip(color[4:-4,4:-4],0,1)*255+.5)).save(out)
if __name__=='__main__':
 source,dest=map(Path,sys.argv[1:3]);files=sorted(source.glob("*.png"))
 if not files:raise ValueError("No PNG renders found")
 dest.mkdir(exist_ok=False)
 for p in files:clean(p,dest/p.name)
