import sys,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
a=np.asarray(Image.open(sys.argv[1]).convert('RGB'),int);b=np.asarray(Image.open(sys.argv[2]).convert('RGB'),int)
if a.shape!=b.shape: print('SHAPE',a.shape,b.shape);sys.exit()
m=(np.abs(a-b).max(2)>8);print('diff px',m.sum())
H=[int(x) for x in open('/tmp/hs.txt').read().split(',')];C=[0,470,940,1410,1880,2350,2820];t=0;rm=0
for i,h in enumerate(H):
    if i%7==0 and i: t+=rm+80;rm=0
    rm=max(rm,h);s=m[t:t+h,C[i%7]:C[i%7]+390]
    if s.sum(): y,x=np.nonzero(s);print(i+1,s.sum(),'bbox',x.min(),y.min(),x.max(),y.max())
