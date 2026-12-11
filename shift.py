import sys,glob,numpy as np
from diff import *
n=int(sys.argv[1]);band=int(sys.argv[2]) if len(sys.argv)>2 else 150
ref=np.asarray(Image.open(glob.glob(f'refs/{n:02d}_*.png')[0]).convert('L'),dtype=float)
m=np.asarray(mine(n-1).convert('L'),dtype=float)
h=min(len(ref),len(m))
for y in range(0,h-band+1,band):
    a=ref[y:y+band];best=(1e9,0)
    for s in range(-30,31):
        y2=y+s
        if y2<0 or y2+band>h: continue
        e=np.abs(a-m[y2:y2+band]).mean()
        if e<best[0]: best=(e,s)
    e0=np.abs(a-m[y:y+band]).mean()
    print(f"y={y:5d} shift={best[1]:+3d} err0={e0:5.1f} errbest={best[0]:5.1f}")
