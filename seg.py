import sys,glob,numpy as np
from diff import *
n=int(sys.argv[1]);x=int(sys.argv[2]) if len(sys.argv)>2 else 20
ref=np.asarray(Image.open(glob.glob(f'refs/{n:02d}_*.png')[0]).convert('RGB'),dtype=int)
m=np.asarray(mine(n-1),dtype=int)
def segs(a):
    col=a[:,x];sat=(col.max(1)-col.min(1))>60
    out=[];s=None
    for y,v in enumerate(sat):
        if v and s is None:s=y
        if not v and s is not None:
            if y-s>=20: out.append((s,y))
            s=None
    return out
r,mm=segs(ref),segs(m)
for i in range(max(len(r),len(mm))): print(i,r[i] if i<len(r) else None,mm[i] if i<len(mm) else None)
